package main

import (
	"fmt"
	"math/big"
	"strings"
)

const (
	initialDigits    = 32
	minimumDigits    = 3
	taylorOddStart   = 3
	decimal          = 10
	gravity          = 10
	cents            = 100
	piNumerator      = 31415926535 // the statement's pi, scaled by 10^10
	angleDenominator = 900000000000
)

type interval struct {
	low, high *big.Int
}

func add(a, b *big.Int) *big.Int      { return new(big.Int).Add(a, b) }
func subtract(a, b *big.Int) *big.Int { return new(big.Int).Sub(a, b) }
func multiply(a, b *big.Int) *big.Int { return new(big.Int).Mul(a, b) }
func divide(a, b *big.Int) *big.Int   { return new(big.Int).Quo(a, b) }
func powerOfTen(exponent int) *big.Int {
	return new(big.Int).Exp(big.NewInt(decimal), big.NewInt(int64(exponent)), nil)
}

func ceilDivide(a, b *big.Int) *big.Int {
	remainder := new(big.Int)
	quotient := new(big.Int)
	quotient.QuoRem(a, b, remainder)
	if remainder.Sign() != 0 {
		quotient.Add(quotient, big.NewInt(1))
	}
	return quotient
}

func retentionBounds(token string, digits int, scale *big.Int) interval {
	token = strings.TrimPrefix(token, "+")
	coefficient := token
	exponent := 0
	if at := strings.IndexAny(token, "eE"); at >= 0 {
		coefficient = token[:at]
		text := token[at+1:]
		negative := strings.HasPrefix(text, "-")
		text = strings.TrimLeft(text, "+-")
		limit := len(token) + digits + decimal
		for _, c := range text {
			value := int(c - '0')
			if exponent > (limit-value)/decimal {
				exponent = limit
			} else {
				exponent = exponent*decimal + value
			}
		}
		if negative {
			exponent = -exponent
		}
	}
	integerDigits := len(coefficient)
	if point := strings.IndexByte(coefficient, '.'); point >= 0 {
		integerDigits = point
	}
	raw := strings.ReplaceAll(coefficient, ".", "")
	significant := strings.TrimLeft(raw, "0")
	power := integerDigits - (len(raw) - len(significant)) - 1 + exponent
	if power >= digits+2 {
		// K >= 100*scale puts the extra scale/(K-1) strictly below one.
		return interval{scale, add(scale, big.NewInt(1))}
	}
	numerator, ok := new(big.Int).SetString(significant, decimal)
	if !ok {
		panic("invalid decimal")
	}
	shift := power - len(significant) + 1
	denominator := big.NewInt(1)
	if shift >= 0 {
		numerator = multiply(numerator, powerOfTen(shift))
	} else {
		denominator = powerOfTen(-shift)
	}
	loss := subtract(numerator, denominator)
	if loss.Sign() <= 0 {
		panic("K must exceed one")
	}
	scaled := multiply(scale, numerator)
	return interval{divide(scaled, loss), ceilDivide(scaled, loss)}
}

func sineBounds(angle int64, scale *big.Int) interval {
	numerator := big.NewInt(angle * piNumerator)
	denominator := big.NewInt(angleDenominator)
	scaled := multiply(scale, numerator)
	termLow, termHigh := divide(scaled, denominator), ceilDivide(scaled, denominator)
	positiveLow, positiveHigh := big.NewInt(0), big.NewInt(0)
	negativeLow, negativeHigh := big.NewInt(0), big.NewInt(0)
	numerator = multiply(numerator, numerator)
	denominator = multiply(denominator, denominator)
	for index := int64(0); ; index++ {
		if index%2 == 0 {
			positiveLow, positiveHigh = add(positiveLow, termLow), add(positiveHigh, termHigh)
		} else {
			negativeLow, negativeHigh = add(negativeLow, termLow), add(negativeHigh, termHigh)
		}
		firstFactor := multiply(denominator, big.NewInt(2*index+2))
		divisor := multiply(firstFactor, big.NewInt(2*index+taylorOddStart))
		termLow = divide(multiply(termLow, numerator), divisor)
		termHigh = ceilDivide(multiply(termHigh, numerator), divisor)
		if index >= 1 && termHigh.Cmp(big.NewInt(1)) <= 0 {
			break
		}
	}
	// The loop stops with decreasing terms and the next upper term at most one unit.
	// The remaining alternating tail is therefore bounded by one scaled unit.
	low := subtract(subtract(positiveLow, negativeHigh), big.NewInt(1))
	if low.Sign() < 0 {
		low = big.NewInt(0)
	}
	high := add(subtract(positiveHigh, negativeLow), big.NewInt(1))
	return interval{low, high}
}

// One flight covers v^2 sin(2a) / g; every bounce keeps the angle and
// divides v^2 by K, so flights form a geometric series with ratio 1/K.
func distance(speed, angle int64, retention string) string {
	if speed == 0 || angle == 0 {
		return "0.00"
	}
	for digits := initialDigits; ; digits *= 2 {
		scale := powerOfTen(digits)
		sine := sineBounds(angle, scale)
		factor := retentionBounds(retention, digits, scale)
		denominator := multiply(scale, scale)
		multiplier := big.NewInt(speed * speed * (cents / gravity))
		lowProduct := multiply(multiply(sine.low, factor.low), multiplier)
		highProduct := multiply(multiply(sine.high, factor.high), multiplier)
		twiceDenominator := multiply(denominator, big.NewInt(2))
		round := func(product *big.Int) *big.Int {
			return divide(add(multiply(product, big.NewInt(2)), denominator), twiceDenominator)
		}
		low, high := round(lowProduct), round(highProduct)
		if low.Cmp(high) == 0 {
			text := low.String()
			if len(text) < minimumDigits {
				text = strings.Repeat("0", minimumDigits-len(text)) + text
			}
			return text[:len(text)-2] + "." + text[len(text)-2:]
		}
	}
}

func main() {
	var speed, angle int64
	var retention string
	if _, err := fmt.Scan(&speed, &angle, &retention); err != nil {
		return
	}
	fmt.Println(distance(speed, angle, retention))
}
