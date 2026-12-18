package main

import "syscall"

const maxSegments = 99
const coordinateOffset = 999
const endpointBits = 11
const endpointMask = (1 << endpointBits) - 1
const inputCapacity = 256
const outputCapacity = 1024
const decimalBase = 10
const digitCapacity = 4

var segments [maxSegments]uint32
var input [inputCapacity]byte
var inputAt, inputSize int
var output [outputCapacity]byte
var outputSize int

func readByte() int {
	for inputAt == inputSize {
		count, err := syscall.Read(syscall.Stdin, input[:])
		if count > 0 {
			inputAt, inputSize = 0, count
		} else if err == syscall.EINTR {
			continue
		} else {
			return -1
		}
	}
	value := input[inputAt]
	inputAt++
	return int(value)
}

func number() int {
	c := readByte()
	for c >= 0 && c <= ' ' {
		c = readByte()
	}
	negative := c == '-'
	if negative || c == '+' {
		c = readByte()
	}
	value := 0
	for c >= '0' && c <= '9' {
		value = value*decimalBase + c - '0'
		c = readByte()
	}
	if negative {
		return -value
	}
	return value
}

func sift(root, size int) {
	for {
		child := 2*root + 1
		if child >= size {
			return
		}
		if child+1 < size && segments[child] < segments[child+1] {
			child++
		}
		if segments[root] >= segments[child] {
			return
		}
		segments[root], segments[child] = segments[child], segments[root]
		root = child
	}
}

func writeNumber(value int) {
	if value < 0 {
		output[outputSize] = '-'
		outputSize++
		value = -value
	}
	var digits [digitCapacity]byte
	first := len(digits)
	for {
		first--
		digits[first] = '0' + byte(value%decimalBase)
		value /= decimalBase
		if value == 0 {
			break
		}
	}
	for _, digit := range digits[first:] {
		output[outputSize] = digit
		outputSize++
	}
}

func main() {
	n := number()
	for i := 0; i < n; i++ {
		left, right := number(), number()
		// Shifted endpoints are in 0..1998, so eleven bits preserve each value.
		// Integer order compares right endpoints first, then left endpoints.
		segments[i] = uint32(right+coordinateOffset)<<endpointBits | uint32(left+coordinateOffset)
	}
	// In-place heapsort keeps the O(n log n) bound without reflection or slices.
	for root := n / 2; root > 0; {
		root--
		sift(root, n)
	}
	for end := n - 1; end > 0; end-- {
		segments[0], segments[end] = segments[end], segments[0]
		sift(0, end)
	}
	chosen, last := 0, 0
	for i := 0; i < n; i++ {
		interval := segments[i]
		left := int(interval&endpointMask) - coordinateOffset
		// Earliest finishing leaves most room; touching endpoints are allowed.
		if chosen == 0 || left >= last {
			segments[chosen] = interval
			chosen++
			last = int(interval>>endpointBits) - coordinateOffset
		}
	}
	// At most 99 ten-byte interval lines and a three-byte count fit in 1024.
	writeNumber(chosen)
	output[outputSize] = '\n'
	outputSize++
	for i := 0; i < chosen; i++ {
		writeNumber(int(segments[i]&endpointMask) - coordinateOffset)
		output[outputSize] = ' '
		outputSize++
		writeNumber(int(segments[i]>>endpointBits) - coordinateOffset)
		output[outputSize] = '\n'
		outputSize++
	}
	for start := 0; start < outputSize; {
		count, err := syscall.Write(syscall.Stdout, output[start:outputSize])
		if err == syscall.EINTR && count <= 0 {
			continue
		}
		if err != nil || count <= 0 {
			syscall.Exit(1)
		}
		start += count
	}
}
