package main

import "os"

const inputBufferSize = 4096
const maximumNameLength = 30
const maximumSubmissions = 100
const outputBufferSize = maximumSubmissions * (maximumNameLength + 1)
const decimalBase = 10

var inputBuffer [inputBufferSize]byte
var inputPosition, inputLength int
var outputBuffer [outputBufferSize]byte

type teamName struct {
	text   [maximumNameLength]byte
	length uint8
}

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

func number() int {
	c := readByte()
	for c != 0 && c <= ' ' {
		c = readByte()
	}
	value := 0
	for c >= '0' && c <= '9' {
		value = value*decimalBase + int(c-'0')
		c = readByte()
	}
	return value
}

func word() teamName {
	c := readByte()
	for c != 0 && c <= ' ' {
		c = readByte()
	}
	// A fixed-width value key avoids a temporary byte slice and string per name.
	var name teamName
	for c > ' ' {
		name.text[name.length] = c
		name.length++
		c = readByte()
	}
	return name
}

func main() {
	n := number()
	count := make(map[teamName]uint8, n)
	output := outputBuffer[:0]
	// A team submitting more than once is a spammer. Output order is unrestricted:
	// report its second submission once, without a separate first-seen order list.
	for i := 0; i < n; i++ {
		team := word()
		switch count[team] {
		case 0:
			count[team] = 1
		case 1:
			count[team] = 2
			output = append(output, team.text[:team.length]...)
			output = append(output, '\n')
		}
	}
	_, _ = os.Stdout.Write(output)
}
