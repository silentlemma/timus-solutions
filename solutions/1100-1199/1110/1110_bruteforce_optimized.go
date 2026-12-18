package main

import (
	"os"
	"strconv"
)

const inputBufferSize = 4096
const decimalBase = 10

var inputBuffer [inputBufferSize]byte
var inputPosition, inputLength int

func readByte() byte {
	if inputPosition == inputLength {
		inputLength, _ = os.Stdin.Read(inputBuffer[:])
		inputPosition = 0
		if inputLength == 0 {
			return 0
		}
	}
	value := inputBuffer[inputPosition]
	inputPosition++
	return value
}

// Refill a bounded byte block; a numeric token may cross its boundary.
func number() int64 {
	c := readByte()
	for c != 0 && c <= ' ' {
		c = readByte()
	}
	sign := int64(1)
	if c == '-' {
		sign = -1
		c = readByte()
	} else if c == '+' {
		c = readByte()
	}
	value := int64(0)
	for c >= '0' && c <= '9' {
		value = value*decimalBase + int64(c-'0')
		c = readByte()
	}
	return value * sign
}

// Power computes x^n mod m by repeated squaring.
func power(x, n, m int64) int64 {
	result := int64(1) % m
	for x %= m; n > 0; n >>= 1 {
		if n&1 == 1 {
			result = result * x % m
		}
		x = x * x % m
	}
	return result
}

func main() {
	n, m, y := number(), number(), number()
	output := make([]byte, 0, 128)
	// Only m candidates; y >= m is never a remainder.
	for x := int64(0); x < m; x++ {
		if power(x, n, m) == y {
			if len(output) > 0 {
				output = append(output, ' ')
			}
			output = strconv.AppendInt(output, x, decimalBase)
		}
	}
	if len(output) == 0 {
		output = append(output, '-', '1')
	}
	output = append(output, '\n')
	_, _ = os.Stdout.Write(output)
}
