package main

import (
	"fmt"
	"math"
)

func main() {
	var h, t, v, x float64
	fmt.Scan(&h, &t, &v, &x)
	// For the minimum, use speed x or less and cover any deficit at v.
	// If h > t*x, speed h/t counts for all t seconds. Otherwise h/x is
	// only a supremum, approached as the speed tends to x from above.
	least := math.Max(0, h-t*x) / (v - x)
	most := math.Min(t, h/x)
	fmt.Printf("%.6f %.6f\n", least, most)
}
