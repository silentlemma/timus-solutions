package main

import "fmt"

func main() {
	var n, k int
	fmt.Scan(&n, &k)
	if n < k {
		fmt.Println(0)
		return
	}
	// For K <= N, leave an s x s hole with r = N mod K and s = min(r, K - r).
	r := n % k
	s := r
	if k-r < s {
		s = k - r
	}
	fmt.Println((n*n - s*s) / k)
}
