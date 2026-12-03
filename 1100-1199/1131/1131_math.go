package main

import "fmt"

func main() {
	var n, k int64
	fmt.Scan(&n, &k)
	// Double the working count below min(n, k); it may overshoot n.
	// If computers remain, at most k receive a copy per later hour.
	have, hours := int64(1), int64(0)
	for have < n && have < k {
		have *= 2
		hours++
	}
	if have < n {
		hours += (n - have + k - 1) / k
	}
	fmt.Println(hours)
}
