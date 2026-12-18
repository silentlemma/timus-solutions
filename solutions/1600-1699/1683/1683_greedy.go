package main

import (
	"fmt"
	"strconv"
	"strings"
)

func main() {
	var n int
	fmt.Scan(&n)
	// A fold at x leaves max(x, length - x), at least ceil(length / 2).
	// Folding floor(length / 2) attains this bound without overhang.
	var folds []string
	for n > 1 {
		folds = append(folds, strconv.Itoa(n/2))
		n -= n / 2
	}
	fmt.Println(len(folds))
	fmt.Println(strings.Join(folds, " "))
}
