package main

import (
	"bufio"
	"fmt"
	"os"
)

func main() {
	in := bufio.NewReader(os.Stdin)
	var n int
	fmt.Fscan(in, &n)
	count := map[string]int{}
	largest := 0
	for i := 0; i < 1<<n; i++ {
		var name, prefecture string
		fmt.Fscan(in, &name, &prefecture)
		count[prefecture]++
		if count[prefecture] > largest {
			largest = count[prefecture]
		}
	}
	// Let k = ceil(log2 c) for the largest prefecture; at least k rounds are unsafe.
	// Deal prefecture-sorted wrestlers into 2^k equal bracket blocks.
	// Each block has distinct prefectures, so its first n-k rounds are safe.
	unsafe := 0
	for 1<<unsafe < largest {
		unsafe++
	}
	fmt.Println(n - unsafe)
}
