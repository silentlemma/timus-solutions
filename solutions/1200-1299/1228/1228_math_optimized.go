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

func main() {
	n, previous := int(number()), number()
	output := make([]byte, 0, 128)
	// Each factor times its dimension size is the previous stride (the total first).
	// Only the adjacent pair is needed; no complete stride array is retained.
	for i := 0; i < n; i++ {
		current := number()
		if i > 0 {
			output = append(output, ' ')
		}
		output = strconv.AppendInt(output, previous/current-1, decimalBase)
		previous = current
	}
	output = append(output, '\n')
	_, _ = os.Stdout.Write(output)
}
