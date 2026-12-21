package main

import (
	"bufio"
	"fmt"
	"os"
)

func main() {
	var line string
	fmt.Fscan(bufio.NewReader(os.Stdin), &line)
	// With zero total balance, a shift stays nonnegative exactly when
	// it starts after a prefix of minimum balance.
	balance, lowest, count := 0, 0, 0
	for i, c := range line {
		if c == '(' {
			balance++
		} else {
			balance--
		}
		if i == 0 || balance < lowest {
			lowest, count = balance, 1
		} else if balance == lowest {
			count++
		}
	}
	if balance != 0 {
		count = 0
	}
	fmt.Println(count)
}
