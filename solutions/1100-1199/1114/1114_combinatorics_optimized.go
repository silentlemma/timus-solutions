package main

import (
	"io/ioutil"
	"os"
	"strconv"
	"strings"
)

const (
	inputFields = 3
	integerBits = 64
)

func coefficient(boxes, balls uint64) uint64 {
	upper := boxes + balls
	if boxes < balls {
		balls = boxes
	}
	value := uint64(1)
	for count := uint64(1); count <= balls; count++ {
		value = value * (upper - balls + count) / count
	}
	return value
}

func main() {
	input, err := ioutil.ReadAll(os.Stdin)
	if err != nil {
		return
	}
	fields := strings.Fields(string(input))
	if len(fields) < inputFields {
		return
	}
	boxes, err := strconv.ParseUint(fields[0], 10, integerBits)
	if err != nil {
		return
	}
	red, err := strconv.ParseUint(fields[1], 10, integerBits)
	if err != nil {
		return
	}
	blue, err := strconv.ParseUint(fields[2], 10, integerBits)
	if err != nil {
		return
	}
	// Completed coefficients fit 32 bits; pre-division products need 64 bits.
	// The largest final product exceeds signed 64 bits but fits uint64 exactly.
	answer := coefficient(boxes, red) * coefficient(boxes, blue)
	const outputSize = 32
	var output [outputSize]byte
	text := strconv.AppendUint(output[:0], answer, 10)
	text = append(text, '\n')
	_, _ = os.Stdout.Write(text)
}
