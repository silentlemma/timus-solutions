package main

import "fmt"

func main() {
	var n int64
	fmt.Scan(&n)
	// Value v appears once on each of the n non-double tiles v-w (w != v),
	// and twice on v-v, so the total is (n + 2) * (0 + ... + n).
	fmt.Println((n + 2) * n * (n + 1) / 2)
}
