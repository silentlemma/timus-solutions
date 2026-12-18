package main

import (
	"bufio"
	"fmt"
	"math"
	"math/big"
	"os"
	"strconv"
)

const maxObjects = 500
const floatBits = 64

// Underflow must not make a rejection error allowance vanish.
const underflowMargin = 1e-280
const dimensions = 3
const fieldsPerObject = 2 * dimensions

type object struct {
	x, y, z float64
	u, v, w float64
}

// Recompute surviving quadratics from input decimals for exact signs and time ordering.
func exactQuadratic(first, second [fieldsPerObject]string, distance string) *root {
	var speed, projection, gap big.Rat
	var delta [fieldsPerObject]big.Rat
	for i := range delta {
		var x, y big.Rat
		x.SetString(first[i])
		y.SetString(second[i])
		delta[i].Sub(&y, &x)
	}
	var term big.Rat
	for i := 0; i < dimensions; i++ {
		x, v := &delta[i], &delta[i+dimensions]
		gap.Add(&gap, term.Mul(x, x))
		speed.Add(&speed, term.Mul(v, v))
		projection.Add(&projection, term.Mul(x, v))
	}
	if projection.Sign() >= 0 {
		return nil
	}
	var threshold, discriminant big.Rat
	threshold.SetString(distance)
	gap.Sub(&gap, term.Mul(&threshold, &threshold))
	discriminant.Mul(&projection, &projection)
	discriminant.Sub(&discriminant, term.Mul(&speed, &gap))
	if discriminant.Sign() < 0 {
		return nil
	}
	var scale, divisor big.Int
	scale.SetInt64(1)
	for _, value := range []*big.Rat{&speed, &projection, &gap} {
		divisor.GCD(nil, nil, &scale, value.Denom())
		scale.Quo(&scale, &divisor).Mul(&scale, value.Denom())
	}
	values := [3]big.Int{}
	for i, value := range []*big.Rat{&speed, &projection, &gap} {
		values[i].Quo(&scale, value.Denom()).Mul(&values[i], value.Num())
	}
	return newRoot(&values[0], &values[1], &values[2])
}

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

func readToken(input *bufio.Reader) string {
	var token []byte
	for {
		ch, err := input.ReadByte()
		if err != nil || ch <= ' ' {
			if len(token) > 0 || err != nil {
				return string(token)
			}
		} else {
			token = append(token, ch)
		}
	}
}

func main() {
	input := bufio.NewReader(os.Stdin)
	countText := readToken(input)
	if countText == "" {
		return
	}
	n, err := strconv.Atoi(countText)
	if err != nil || n < 0 || n > maxObjects {
		return
	}
	distanceText := readToken(input)
	distance, _ := strconv.ParseFloat(distanceText, floatBits)
	threshold := distance * distance
	var objects [maxObjects]object
	var decimals [maxObjects][fieldsPerObject]string
	for i := 0; i < n; i++ {
		var values [fieldsPerObject]float64
		for field := range values {
			decimals[i][field] = readToken(input)
			values[field], _ = strconv.ParseFloat(decimals[i][field], floatBits)
		}
		position, velocity := values[:dimensions], values[dimensions:]
		objects[i] = object{position[0], position[1], position[2], velocity[0], velocity[1], velocity[2]}
	}
	var best *root
	first, second := -1, -1
	for i := 0; i < n; i++ {
		p := &objects[i]
		for j := i + 1; j < n; j++ {
			q := &objects[j]
			x, y, z := q.x-p.x, q.y-p.y, q.z-p.z
			u, v, w := q.u-p.u, q.v-p.v, q.w-p.w
			projection := x*u + y*v + z*w
			positionScale := math.Abs(p.x) + math.Abs(p.y) + math.Abs(p.z) +
				math.Abs(q.x) + math.Abs(q.y) + math.Abs(q.z)
			velocityScale := math.Abs(p.u) + math.Abs(p.v) + math.Abs(p.w) +
				math.Abs(q.u) + math.Abs(q.v) + math.Abs(q.w)
			const roundoff = 1e-12
			dotError := roundoff*positionScale*velocityScale + underflowMargin
			if projection > dotError {
				continue
			}
			length := x*x + y*y + z*z
			offset := length - threshold
			speed := u*u + v*v + w*w
			if speed == 0 && decimals[i][3] == decimals[j][3] &&
				decimals[i][4] == decimals[j][4] && decimals[i][5] == decimals[j][5] {
				continue
			}
			discriminant := projection*projection - speed*offset
			discError := roundoff*(positionScale*positionScale*velocityScale*velocityScale+
				speed*(positionScale*positionScale+threshold)) + underflowMargin
			if projection < -dotError && offset > roundoff*(length+threshold)+underflowMargin &&
				discriminant < -discError {
				continue
			}
			candidate := exactQuadratic(decimals[i], decimals[j], distanceText)
			if candidate != nil && (best == nil || compareRoots(candidate, best) < 0) {
				best, first, second = candidate, i+1, j+1
			}
		}
	}
	if first < 0 {
		fmt.Println("OK")
	} else {
		fmt.Printf("ALARM!\n%s %d %d\n", timeText(best), first, second)
	}
}
