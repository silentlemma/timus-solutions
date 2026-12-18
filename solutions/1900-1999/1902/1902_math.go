package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
)

func number(in *bufio.Reader) int {
	var token string
	fmt.Fscan(in, &token)
	value, _ := strconv.Atoi(token)
	return value
}

func main() {
	in := bufio.NewReader(os.Stdin)
	out := bufio.NewWriter(os.Stdout)
	defer out.Flush()

	count := number(in)
	duration := number(in)
	start := number(in)
	for i := 0; i < count; i++ {
		other := number(in)
		doubledTime := start + duration + other
		fraction := "000000"
		if doubledTime%2 != 0 {
			fraction = "500000"
		}
		fmt.Fprintf(out, "%d.%s\n", doubledTime/2, fraction)
	}
}
