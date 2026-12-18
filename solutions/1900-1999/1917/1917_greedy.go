package main

import (
	"bufio"
	"fmt"
	"os"
	"sort"
	"strconv"
)

func safeRemovals(values []int, budget int64) (int, int) {
	sort.Ints(values)
	removed, spells, active := 0, 0, 0
	for start := 0; start < len(values); {
		end := start + 1
		for end < len(values) && values[end] == values[start] {
			end++
		}
		count, threshold := end-start, int64(values[start])
		if int64(count)*threshold > budget {
			break
		}
		if int64(active+count)*threshold > budget {
			spells++
			active = 0
		}
		active += count
		removed += count
		start = end
	}
	if active > 0 {
		spells++
	}
	return removed, spells
}

func number(in *bufio.Reader) int {
	var token string
	fmt.Fscan(in, &token)
	value, _ := strconv.Atoi(token)
	return value
}

func main() {
	in := bufio.NewReader(os.Stdin)
	count := number(in)
	budget := int64(number(in))
	values := make([]int, count)
	for index := range values {
		values[index] = number(in)
	}
	removed, spells := safeRemovals(values, budget)
	fmt.Println(removed, spells)
}
