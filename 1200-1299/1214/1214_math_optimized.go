package main

import "syscall"

const inputBufferSize = 64
const outputBufferSize = 16
const decimalBase = 10

var inputBuffer [inputBufferSize]byte
var inputPosition, inputLength int
var outputBuffer [outputBufferSize]byte

func readByte() byte {
	if inputPosition == inputLength {
		inputLength, _ = syscall.Read(syscall.Stdin, inputBuffer[:])
		inputPosition = 0
		if inputLength <= 0 {
			return 0
		}
	}
	value := inputBuffer[inputPosition]
	inputPosition++
	return value
}

// Standard syscall handles work on Windows and Unix without os.File polling wrappers.
// Refill a bounded byte block; a numeric token may cross its boundary.
func number() int {
	c := readByte()
	for c != 0 && c <= ' ' {
		c = readByte()
	}
	sign := 1
	if c == '-' {
		sign = -1
		c = readByte()
	} else if c == '+' {
		c = readByte()
	}
	value := 0
	for c >= '0' && c <= '9' {
		value = value*decimalBase + int(c-'0')
		c = readByte()
	}
	return value * sign
}

func appendNumber(output []byte, value int) []byte {
	if value < 0 {
		output = append(output, '-')
		value = -value
	}
	// Input magnitudes are at most 32000; five decimal digits suffice.
	var digits [5]byte
	length := len(digits)
	for {
		length--
		digits[length] = byte(value%decimalBase) + '0'
		value /= decimalBase
		if value == 0 {
			break
		}
	}
	return append(output, digits[length:]...)
}

func main() {
	x, y := number(), number()
	// Each turn swaps x and y. The sum survives, so an odd positive sum means one swap.
	if x > 0 && y > 0 && (x+y)%2 == 1 {
		x, y = y, x
	}
	output := appendNumber(outputBuffer[:0], x)
	output = append(output, ' ')
	output = appendNumber(output, y)
	output = append(output, '\n')
	_, _ = syscall.Write(syscall.Stdout, output)
}
