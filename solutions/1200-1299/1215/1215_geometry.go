package main

import "fmt"

const thousandths int64 = 1000
const scale = 16 * thousandths * thousandths

// Floor the squared distance in half-thousandths of the diameter.
func scaledSquare(px, py, ax, ay, bx, by int64) int64 {
	dx, dy := bx-ax, by-ay
	t, length2 := (px-ax)*dx+(py-ay)*dy, dx*dx+dy*dy
	if t <= 0 {
		return scale * ((px-ax)*(px-ax) + (py-ay)*(py-ay))
	}
	if t >= length2 {
		return scale * ((px-bx)*(px-bx) + (py-by)*(py-by))
	}
	cross := (px-ax)*dy - (py-ay)*dx
	square := cross * cross
	// Divide first to avoid overflowing the scaled numerator.
	return square/length2*scale + square%length2*scale/length2
}

func roundedDiameter(square int64) int64 {
	low, high := int64(0), int64(1<<25) // 4000 times the diagonal is below 2^25.
	for high-low > 1 {
		mid := (low + high) / 2
		if mid*mid <= square {
			low = mid
		} else {
			high = mid
		}
	}
	return (low + 1) / 2
}

func main() {
	var px, py int64
	var n int
	fmt.Scan(&px, &py, &n)
	x, y := make([]int64, n), make([]int64, n)
	for i := 0; i < n; i++ {
		fmt.Scan(&x[i], &y[i])
	}
	inside, best := true, int64(1<<50)
	for i := 0; i < n; i++ {
		j := (i + 1) % n
		// inside a counterclockwise polygon the point is left of every edge
		if (x[j]-x[i])*(py-y[i])-(y[j]-y[i])*(px-x[i]) < 0 {
			inside = false
		}
		d := scaledSquare(px, py, x[i], y[i], x[j], y[j])
		if d < best {
			best = d
		}
	}
	if inside {
		best = 0
	}
	answer := roundedDiameter(best)
	fmt.Printf("%d.%03d\n", answer/thousandths, answer%thousandths)
}
