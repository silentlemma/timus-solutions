package main

import (
	"bytes"
	"io/ioutil"
	"os"
)

const (
	limbBase         uint64 = 1000000000
	limbDigits              = 9
	initialDigits           = 32
	minimumDigits           = 3
	taylorOddStart   uint64 = 3
	decimal                 = 10
	gravity                 = 10
	cents                   = 100
	piNumerator      uint64 = 31415926535 // the statement's pi, scaled by 10^10
	angleDenominator uint64 = 900000000000
)

// Nonnegative integers in little-endian base-10^9 limbs; zero has no limbs.
type nat []uint32

func trim(value nat) nat {
	for len(value) > 0 && value[len(value)-1] == 0 {
		value = value[:len(value)-1]
	}
	return value
}

func small(value uint64) nat {
	var result nat
	for value > 0 {
		result = append(result, uint32(value%limbBase))
		value /= limbBase
	}
	return result
}

func fromDecimal(text []byte) nat {
	result := make(nat, 0, (len(text)+limbDigits-1)/limbDigits)
	for end := len(text); end > 0; end -= limbDigits {
		start := end - limbDigits
		if start < 0 {
			start = 0
		}
		var value uint32
		for _, c := range text[start:end] {
			value = value*decimal + uint32(c-'0')
		}
		result = append(result, value)
	}
	return trim(result)
}

func powerOfTen(exponent int) nat {
	result := make(nat, exponent/limbDigits+1)
	value := uint32(1)
	for i := 0; i < exponent%limbDigits; i++ {
		value *= decimal
	}
	result[len(result)-1] = value
	return result
}

func (a nat) compare(b nat) int {
	if len(a) < len(b) {
		return -1
	}
	if len(a) > len(b) {
		return 1
	}
	for i := len(a) - 1; i >= 0; i-- {
		if a[i] < b[i] {
			return -1
		}
		if a[i] > b[i] {
			return 1
		}
	}
	return 0
}

func (a nat) add(b nat) nat {
	length := len(a)
	if len(b) > length {
		length = len(b)
	}
	result := make(nat, length+1)
	var carry uint64
	for i := 0; i < length; i++ {
		value := carry
		if i < len(a) {
			value += uint64(a[i])
		}
		if i < len(b) {
			value += uint64(b[i])
		}
		result[i] = uint32(value % limbBase)
		carry = value / limbBase
	}
	result[length] = uint32(carry)
	return trim(result)
}

func (a nat) subtract(b nat) nat {
	if a.compare(b) < 0 {
		panic("negative natural subtraction")
	}
	result := make(nat, len(a))
	var borrow int64
	for i, digit := range a {
		value := int64(digit) - borrow
		if i < len(b) {
			value -= int64(b[i])
		}
		borrow = 0
		if value < 0 {
			value += int64(limbBase)
			borrow = 1
		}
		result[i] = uint32(value)
	}
	return trim(result)
}

func (a nat) saturatingSubtract(b nat) nat {
	if a.compare(b) < 0 {
		return nil
	}
	return a.subtract(b)
}

func (a nat) timesDigit(digit uint32) nat {
	if digit == 0 || len(a) == 0 {
		return nil
	}
	result := make(nat, len(a)+1)
	var carry uint64
	for i, part := range a {
		value := uint64(part)*uint64(digit) + carry
		result[i] = uint32(value % limbBase)
		carry = value / limbBase
	}
	result[len(a)] = uint32(carry)
	return trim(result)
}

func (a nat) multiply(b nat) nat {
	if len(a) == 0 || len(b) == 0 {
		return nil
	}
	result := make(nat, len(a)+len(b))
	for i, x := range a {
		var carry uint64
		for j, y := range b {
			value := uint64(result[i+j]) + uint64(x)*uint64(y) + carry
			result[i+j] = uint32(value % limbBase)
			carry = value / limbBase
		}
		result[i+len(b)] = uint32(carry)
	}
	return trim(result)
}

func (a nat) divRem(divisor nat) (nat, nat) {
	if len(divisor) == 0 {
		panic("zero natural divisor")
	}
	if a.compare(divisor) < 0 {
		return nil, append(nat(nil), a...)
	}
	quotient := make(nat, len(a))
	if len(divisor) == 1 {
		var remainder uint64
		for i := len(a) - 1; i >= 0; i-- {
			value := remainder*limbBase + uint64(a[i])
			quotient[i] = uint32(value / uint64(divisor[0]))
			remainder = value % uint64(divisor[0])
		}
		return trim(quotient), small(remainder)
	}
	var remainder nat
	for i := len(a) - 1; i >= 0; i-- {
		remainder = append(remainder, 0)
		copy(remainder[1:], remainder[:len(remainder)-1])
		remainder[0] = a[i]
		remainder = trim(remainder)
		if remainder.compare(divisor) < 0 {
			continue
		}
		// The preceding remainder is below divisor, so one quotient limb suffices.
		low, high := uint32(0), uint32(limbBase-1)
		for low < high {
			middle := low + (high-low+1)/2
			if divisor.timesDigit(middle).compare(remainder) <= 0 {
				low = middle
			} else {
				high = middle - 1
			}
		}
		quotient[i] = low
		if low != 0 {
			remainder = remainder.subtract(divisor.timesDigit(low))
		}
	}
	return trim(quotient), remainder
}

func (a nat) divide(divisor nat) nat {
	quotient, _ := a.divRem(divisor)
	return quotient
}

func (a nat) ceilDivide(divisor nat) nat {
	quotient, remainder := a.divRem(divisor)
	if len(remainder) != 0 {
		quotient = quotient.add(small(1))
	}
	return quotient
}

func (a nat) text() []byte {
	if len(a) == 0 {
		return []byte{'0'}
	}
	result := make([]byte, 0, len(a)*limbDigits)
	for i := len(a) - 1; i >= 0; i-- {
		var digits [limbDigits]byte
		value := a[i]
		for j := len(digits) - 1; j >= 0; j-- {
			digits[j] = '0' + byte(value%decimal)
			value /= decimal
		}
		start := 0
		if i == len(a)-1 {
			for start < len(digits)-1 && digits[start] == '0' {
				start++
			}
		}
		result = append(result, digits[start:]...)
	}
	return result
}

func retentionBounds(token []byte, digits int, scale nat) (nat, nat) {
	if len(token) > 0 && token[0] == '+' {
		token = token[1:]
	}
	coefficient := token
	exponent := 0
	for at, c := range token {
		if c != 'e' && c != 'E' {
			continue
		}
		coefficient = token[:at]
		text := token[at+1:]
		negative := len(text) > 0 && text[0] == '-'
		if len(text) > 0 && (text[0] == '+' || text[0] == '-') {
			text = text[1:]
		}
		limit := len(token) + digits + decimal
		for _, ch := range text {
			value := int(ch - '0')
			if exponent > (limit-value)/decimal {
				exponent = limit
			} else {
				exponent = exponent*decimal + value
			}
		}
		if negative {
			exponent = -exponent
		}
		break
	}
	integerDigits := len(coefficient)
	raw := make([]byte, 0, len(coefficient))
	for i, c := range coefficient {
		if c == '.' {
			integerDigits = i
		} else {
			raw = append(raw, c)
		}
	}
	first := 0
	for first < len(raw) && raw[first] == '0' {
		first++
	}
	significant := raw[first:]
	power := integerDigits - first - 1 + exponent
	if power >= digits+2 {
		// K >= 100*scale puts the extra scale/(K-1) strictly below one.
		return scale, scale.add(small(1))
	}
	numerator := fromDecimal(significant)
	shift := power - len(significant) + 1
	denominator := small(1)
	if shift >= 0 {
		numerator = numerator.multiply(powerOfTen(shift))
	} else {
		denominator = powerOfTen(-shift)
	}
	if numerator.compare(denominator) <= 0 {
		panic("K must exceed one")
	}
	loss := numerator.subtract(denominator)
	scaled := scale.multiply(numerator)
	return scaled.divide(loss), scaled.ceilDivide(loss)
}

func sineBounds(angle uint64, scale nat) (nat, nat) {
	numerator, denominator := small(angle*piNumerator), small(angleDenominator)
	scaled := scale.multiply(numerator)
	termLow, termHigh := scaled.divide(denominator), scaled.ceilDivide(denominator)
	var positiveLow, positiveHigh, negativeLow, negativeHigh nat
	numerator = numerator.multiply(numerator)
	denominator = denominator.multiply(denominator)
	for index := uint64(0); ; index++ {
		if index%2 == 0 {
			positiveLow, positiveHigh = positiveLow.add(termLow), positiveHigh.add(termHigh)
		} else {
			negativeLow, negativeHigh = negativeLow.add(termLow), negativeHigh.add(termHigh)
		}
		divisor := denominator.multiply(small(2*index + 2)).multiply(small(2*index + taylorOddStart))
		termLow = termLow.multiply(numerator).divide(divisor)
		termHigh = termHigh.multiply(numerator).ceilDivide(divisor)
		if index >= 1 && termHigh.compare(small(1)) <= 0 {
			break
		}
	}
	// The loop stops with decreasing terms and the next upper term at most one unit.
	// The remaining alternating tail is therefore bounded by one scaled unit.
	low := positiveLow.saturatingSubtract(negativeHigh).saturatingSubtract(small(1))
	high := positiveHigh.saturatingSubtract(negativeLow).add(small(1))
	return low, high
}

// One flight covers v^2 sin(2a) / g; every bounce keeps the angle and
// divides v^2 by K, so flights form a geometric series with ratio 1/K.
func distance(speed, angle uint64, retention []byte) []byte {
	if speed == 0 || angle == 0 {
		return []byte("0.00")
	}
	for digits := initialDigits; ; digits *= 2 {
		scale := powerOfTen(digits)
		sineLow, sineHigh := sineBounds(angle, scale)
		factorLow, factorHigh := retentionBounds(retention, digits, scale)
		denominator := scale.multiply(scale)
		multiplier := small(speed * speed * (cents / gravity))
		rounded := func(sine, factor nat) nat {
			product := sine.multiply(factor).multiply(multiplier)
			return product.timesDigit(2).add(denominator).divide(denominator.timesDigit(2))
		}
		low, high := rounded(sineLow, factorLow), rounded(sineHigh, factorHigh)
		if low.compare(high) == 0 {
			text := low.text()
			for len(text) < minimumDigits {
				text = append([]byte{'0'}, text...)
			}
			point := len(text) - 2
			result := make([]byte, 0, len(text)+1)
			result = append(result, text[:point]...)
			result = append(result, '.')
			return append(result, text[point:]...)
		}
		if digits > int(^uint(0)>>1)/2 {
			panic("precision exceeds address space")
		}
	}
}

func smallInteger(text []byte) uint64 {
	if len(text) > 0 && text[0] == '+' {
		text = text[1:]
	}
	var value uint64
	for _, c := range text {
		value = value*decimal + uint64(c-'0')
	}
	return value
}

func main() {
	data, err := ioutil.ReadAll(os.Stdin)
	if err != nil {
		return
	}
	fields := bytes.Fields(data)
	if len(fields) < 3 {
		return
	}
	speed, angle := smallInteger(fields[0]), smallInteger(fields[1])
	answer := distance(speed, angle, fields[2])
	os.Stdout.Write(append(answer, '\n'))
}
