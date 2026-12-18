package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
)

func main() {
	input := bufio.NewReader(os.Stdin)
	var token string
	fmt.Fscan(input, &token)
	size, _ := strconv.Atoi(token)
	total := size * (size + 1) / 2
	if total%2 == 0 {
		fmt.Println("black")
	} else {
		fmt.Println("grimy")
	}
}
