package main

import (
	"bufio"
	"fmt"
	"os"
)

// the exponents p of the first 38 Mersenne primes 2^p - 1 (OEIS A000043)
var exponents = []int{
	2, 3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127, 521, 607, 1279, 2203, 2281, 3217, 4253,
	4423, 9689, 9941, 11213, 19937, 21701, 23209, 44497, 86243, 110503, 132049, 216091,
	756839, 859433, 1257787, 1398269, 2976221, 3021377, 6972593,
}

func main() {
	in := bufio.NewReader(os.Stdin)
	out := bufio.NewWriter(os.Stdout)
	defer out.Flush()
	// The count has no stated bound; valid input supplies exactly that many queries.
	var count string
	fmt.Fscan(in, &count)
	for {
		var n int
		if _, err := fmt.Fscan(in, &n); err != nil {
			break
		}
		fmt.Fprintln(out, exponents[n-1])
	}
}
