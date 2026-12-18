package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
)

const factorLimit = 100
const lowFPS = 10
const highFPS = 60

type factor struct{ prime, exponent int }

func factorTable() ([]int, [factorLimit + 1][]factor) {
	primes := []int{}
	var factors [factorLimit + 1][]factor
	for value := 2; value <= factorLimit; value++ {
		remaining := value
		for _, prime := range primes {
			exponent := 0
			for remaining%prime == 0 {
				remaining /= prime
				exponent++
			}
			if exponent != 0 {
				factors[value] = append(factors[value], factor{prime, exponent})
			}
		}
		if remaining > 1 {
			factors[value] = append(factors[value], factor{remaining, 1})
			if remaining == value {
				primes = append(primes, value)
			}
		}
	}
	return primes, factors
}

func classify(width, height, power int, counts *[factorLimit + 1]int, primes []int) string {
	area := width * height
	limit := power / (lowFPS * area)
	if limit == 0 {
		return "Slideshow"
	}
	product := 1
	for _, prime := range primes {
		for step := 0; step < counts[prime]; step++ {
			if product > limit/prime {
				return "Slideshow"
			}
			product *= prime
		}
	}
	if product <= power/(highFPS*area) {
		return "Perfect"
	}
	return "So-so"
}

// Convert text tokens explicitly in decimal instead of inferring octal from a leading zero.
func nextInt(input *bufio.Reader) int {
	var token string
	fmt.Fscan(input, &token)
	value, _ := strconv.Atoi(token)
	return value
}

func main() {
	in := bufio.NewReader(os.Stdin)
	out := bufio.NewWriter(os.Stdout)
	defer out.Flush()
	primes, factors := factorTable()
	var counts [factorLimit + 1]int
	n := nextInt(in)
	options := make(map[string]int, n)
	for i := 0; i < n; i++ {
		var name string
		fmt.Fscan(in, &name)
		value := nextInt(in)
		options[name] = value
		for _, part := range factors[value] {
			counts[part.prime] += part.exponent
		}
	}
	width, height := nextInt(in), nextInt(in)
	power, changes := nextInt(in), nextInt(in)
	fmt.Fprintln(out, classify(width, height, power, &counts, primes))
	for i := 0; i < changes; i++ {
		var command string
		fmt.Fscan(in, &command)
		if command == "Resolution" {
			width, height = nextInt(in), nextInt(in)
		} else {
			var name string
			fmt.Fscan(in, &name)
			change := -1
			if command == "On" {
				change = 1
			}
			for _, part := range factors[options[name]] {
				counts[part.prime] += change * part.exponent
			}
		}
		fmt.Fprintln(out, classify(width, height, power, &counts, primes))
	}
}
