package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
)

type reading struct {
	displayed int
	entered   int
}

func requiredInput(current int, history []reading) int {
	answer := current - 2
	for _, entry := range history {
		answer += entry.displayed - entry.entered - 2
	}
	return answer
}

func number(input *bufio.Reader) int {
	var token string
	fmt.Fscan(input, &token)
	value, _ := strconv.Atoi(token)
	return value
}

func main() {
	input := bufio.NewReader(os.Stdin)
	count, current := number(input), number(input)
	history := make([]reading, count)
	for index := range history {
		history[index].displayed = number(input)
		history[index].entered = number(input)
	}
	answer := requiredInput(current, history)
	if answer >= 0 {
		fmt.Println(answer)
	} else {
		fmt.Println("Big Bang!")
	}
}
