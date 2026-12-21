package main

import (
	"fmt"
	"math"
)

func main() {
	var rim, book, shelf float64
	if _, err := fmt.Scan(&rim, &book, &shelf); err != nil {
		return
	}
	// With the foot x from the rim, let r = hypot(x, rim). The midpoint shifts left
	// by x * (book / (2*r) - 1), maximal at r^3 = book * rim^2 / 2 if book > 2 * rim.
	// Otherwise the maximum shift is zero at x = 0.
	r := math.Cbrt(book * rim * rim / 2)
	shift := 0.0
	if r > rim {
		x := math.Sqrt(r*r - rim*rim)
		shift = x * (book/(2*r) - 1)
	}
	fmt.Printf("%.6f\n", shift)
}
