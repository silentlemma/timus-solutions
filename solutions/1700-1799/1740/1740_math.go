package main

import "fmt"

func main() {
	var l, k, h int
	fmt.Scan(&l, &k, &h)
	// Each complete k-km stretch takes h hours; for r = l mod k,
	// the remaining r km take between 0 and h hours (zero if r = 0).
	whole, slowest := l/k, l/k
	if l%k > 0 {
		slowest++
	}
	fmt.Printf("%.8f %.8f\n", float64(whole*h), float64(slowest*h))
}
