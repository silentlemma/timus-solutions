package main

import (
	"bufio"
	"fmt"
	"math/big"
	"os"
)

const (
	dimensions = 3
	components = 2 * dimensions
)

type object [components]big.Int

const milliseconds = 1000

type root struct {
	a, b, c big.Int
}

func newRoot(a, b, c *big.Int) *root {
	value := new(root)
	value.a.Set(a)
	value.b.Set(b)
	value.c.Set(c)
	return value
}

func compareRational(value *root, numerator, denominator *big.Int) int {
	if numerator.Sign() < 0 {
		return 1
	}
	vertex := new(big.Int).Add(
		new(big.Int).Mul(&value.a, numerator),
		new(big.Int).Mul(&value.b, denominator),
	)
	if vertex.Sign() >= 0 {
		disc := new(big.Int).Sub(
			new(big.Int).Mul(&value.b, &value.b), new(big.Int).Mul(&value.a, &value.c),
		)
		if vertex.Sign() == 0 && disc.Sign() == 0 {
			return 0
		}
		return -1
	}
	linear := new(big.Int).Add(
		new(big.Int).Mul(&value.a, numerator),
		new(big.Int).Mul(new(big.Int).Lsh(&value.b, 1), denominator),
	)
	linear.Mul(linear, numerator)
	square := new(big.Int).Mul(denominator, denominator)
	return linear.Add(linear, new(big.Int).Mul(&value.c, square)).Sign()
}

func compareRoots(left, right *root) int {
	if compareRational(right, new(big.Int).Neg(&left.b), &left.a) > 0 {
		return -1
	}
	slope := new(big.Int).Sub(
		new(big.Int).Mul(&left.b, &right.a), new(big.Int).Mul(&left.a, &right.b),
	)
	slope.Lsh(slope, 1)
	intercept := new(big.Int).Sub(
		new(big.Int).Mul(&left.c, &right.a), new(big.Int).Mul(&left.a, &right.c),
	)
	if slope.Sign() == 0 {
		return intercept.Sign()
	}
	if slope.Sign() > 0 {
		return compareRational(right, intercept.Neg(intercept), slope)
	}
	return -compareRational(right, intercept, slope.Neg(slope))
}

func timeText(value *root) string {
	scale := big.NewInt(2 * milliseconds)
	disc := new(big.Int).Sub(
		new(big.Int).Mul(&value.b, &value.b), new(big.Int).Mul(&value.a, &value.c),
	)
	radical := new(big.Int).Sqrt(disc.Mul(disc, new(big.Int).Mul(scale, scale)))
	ticks := new(big.Int).Sub(
		new(big.Int).Mul(new(big.Int).Neg(&value.b), scale), radical,
	)
	ticks.Quo(ticks, &value.a)
	if compareRational(value, ticks, scale) < 0 {
		ticks.Sub(ticks, big.NewInt(1))
	}
	// Integer half-up rounding preserves decimals even for an enormous time.
	ticks.Add(ticks, big.NewInt(1)).Rsh(ticks, 1)
	var remainder big.Int
	ticks.QuoRem(ticks, big.NewInt(milliseconds), &remainder)
	return fmt.Sprintf("%s.%03d", ticks.String(), remainder.Int64())
}

func main() {
	input := bufio.NewReader(os.Stdin)
	var count int
	if _, err := fmt.Fscan(input, &count); err != nil {
		return
	}

	values := make([]big.Rat, 1+count*components)
	var scale, divisor, tokenDenominator big.Int
	scale.SetInt64(1)
	for i := range values {
		var token string
		if _, err := fmt.Fscan(input, &token); err != nil {
			return
		}
		if _, ok := values[i].SetString(token); !ok {
			return
		}
		tokenDenominator.Set(values[i].Denom())
		divisor.GCD(nil, nil, &scale, &tokenDenominator)
		scale.Quo(&scale, &divisor).Mul(&scale, &tokenDenominator)
	}
	scaled := func(dst *big.Int, value *big.Rat) {
		dst.Quo(&scale, value.Denom()).Mul(dst, value.Num())
	}
	var limit big.Int
	scaled(&limit, &values[0])
	limit.Mul(&limit, &limit)
	objects := make([]object, count)
	for i := range objects {
		for j := range objects[i] {
			scaled(&objects[i][j], &values[1+i*components+j])
		}
	}

	var best *root
	first, second := 0, 0
	var position, velocity, term, projection, speed, gap, projectionSquared, discriminant big.Int
	for i := range objects {
		for j := i + 1; j < count; j++ {
			projection.SetInt64(0)
			speed.SetInt64(0)
			gap.Neg(&limit)
			for axis := 0; axis < dimensions; axis++ {
				position.Sub(&objects[j][axis], &objects[i][axis])
				velocity.Sub(&objects[j][axis+dimensions], &objects[i][axis+dimensions])
				projection.Add(&projection, term.Mul(&position, &velocity))
				speed.Add(&speed, term.Mul(&velocity, &velocity))
				gap.Add(&gap, term.Mul(&position, &position))
			}
			if projection.Sign() >= 0 {
				continue
			}
			projectionSquared.Mul(&projection, &projection)
			discriminant.Sub(&projectionSquared, term.Mul(&speed, &gap))
			if discriminant.Sign() < 0 {
				continue
			}
			// Keep the normalized smaller-root calculation exact through output rounding.
			candidate := newRoot(&speed, &projection, &gap)
			if best == nil || compareRoots(candidate, best) < 0 {
				best, first, second = candidate, i+1, j+1
			}
		}
	}
	if first == 0 {
		fmt.Println("OK")
	} else {
		fmt.Printf("ALARM!\n%s %d %d\n", timeText(best), first, second)
	}
}
