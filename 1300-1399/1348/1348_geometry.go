package main

import (
	"fmt"
	"strconv"
)

const floatBits = 64

const (
	radiusBound = 30000
	scale       = 40000
	hundred     = 100
)

// Count the half-cent thresholds reached. Divide before scaling to avoid overflow.
func cents(num, den int64) int64 {
	scaled := num/den*scale + num%den*scale/den
	low, high := int64(0), int64(radiusBound*hundred)
	for low+1 < high {
		mid := (low + high) / 2
		edge := 2*mid - 1
		if edge*edge <= scaled {
			low = mid
		} else {
			high = mid
		}
	}
	return low
}

func main() {
	var ax, ay, bx, by, cx, cy int64
	var token string
	fmt.Scan(&ax, &ay, &bx, &by, &cx, &cy, &token)
	// parsefloat returns infinity for an unbounded rope, giving zero extensions.
	value, _ := strconv.ParseFloat(token, floatBits)
	rope := int64(radiusBound)
	if value < radiusBound {
		rope = int64(value)
	}

	dx, dy := bx-ax, by-ay
	u, v := cx-ax, cy-ay
	length, dot := dx*dx+dy*dy, dx*u+dy*v
	a, b := u*u+v*v, (cx-bx)*(cx-bx)+(cy-by)*(cy-by)
	if a > b {
		a, b = b, a
	}
	// The nearest point is C projected onto AB, clamped to the segment.
	nearest := cents(a, 1)
	if 0 < dot && dot < length {
		cross := dx*v - dy*u
		nearest = cents(cross*cross, length)
	}
	for _, amount := range []int64{nearest, cents(b, 1)} {
		extra := amount - hundred*rope
		if extra < 0 {
			extra = 0
		}
		fmt.Printf("%d.%02d\n", extra/hundred, extra%hundred)
	}
}
