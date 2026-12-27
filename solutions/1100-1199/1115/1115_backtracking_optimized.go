package main

import (
	"os"
)

const rngMultiplier = 97
const maxShipLength = 100
const itemTextCapacity = 4
const integerBufferBytes = 24

const (
	searchLimit = 256
	attempts    = 128
	rngMod      = 65536
	maxSum      = 10000 // no row is longer than all the ships together: 99 * 100
	bits        = 64
)

type sums []uint64

func (s sums) has(v int) bool { return s[v/bits]>>(uint(v)%bits)&1 == 1 }

// shiftOr returns s | s << by
func (s sums) shiftOr(by int, out sums) sums {
	copy(out, s)
	w, b := by/bits, uint(by)%bits
	for i := len(s) - 1; i >= w; i-- {
		v := s[i-w] << b
		if b > 0 && i-w-1 >= 0 {
			v |= s[i-w-1] >> (bits - b)
		}
		out[i] |= v
	}
	return out
}

var (
	n, m               int
	ships, rows, order []int
	owner              []int
	calls              int
	limited            bool
)

const minDivisor = 2

var divisor, itemDivisor, capacity, remainingItems int
var contribution [maxShipLength + 1]int
var suffixResidue, minimumItems, suffixItems []int

// Scaled remainders are subadditive. When totals tie, no split can afford a carry.
var score []int

func prepareTightScores() {
	largest := 0
	for _, t := range rows {
		if t > largest {
			largest = t
		}
	}
	score = make([]int, largest+1)
	var seen [maxShipLength + 1]bool
	for _, d := range ships {
		if seen[d] {
			continue
		}
		seen[d] = true
		for k := 1; k < d; k++ {
			used, required := 0, 0
			for _, x := range ships {
				used += k * x % d
			}
			for _, t := range rows {
				required += k * t % d
			}
			if used != 0 && used == required {
				for x := range score {
					score[x] += k * x % d
				}
			}
		}
	}
}

// Each unfinished row needs at least its remainder in nondivisible ship length.
func prepareResidueBound() {
	bestLengthSlack, bestItemSlack := n*maxShipLength+1, n+1
	remainingItems = 0
	minimumItems = make([]int, maxShipLength+1)
	for d := minDivisor; d <= maxShipLength; d++ {
		nondivisibleLength, pool := 0, 0
		var residues [maxShipLength + 1]bool
		for _, length := range ships {
			if length%d != 0 {
				nondivisibleLength += length
				pool++
				residues[length%d] = true
			}
		}
		if pool == 0 {
			continue
		}
		lengthSlack := nondivisibleLength
		for _, target := range rows {
			lengthSlack -= target % d
		}
		if lengthSlack < bestLengthSlack {
			bestLengthSlack, divisor = lengthSlack, d
		}
		// Unlimited reuse of present nonzero residues relaxes every real row.
		// Unit-edge BFS bounds the number of nondivisible ships it needs.
		unreachable := maxShipLength + 1
		var minimum, queue [maxShipLength + 1]int
		for i := 0; i < d; i++ {
			minimum[i] = unreachable
		}
		minimum[0] = 0
		tail := 1
		for head := 0; head < tail; head++ {
			for step := 1; step < d; step++ {
				if residues[step] {
					next := (queue[head] + step) % d
					if minimum[next] == unreachable {
						minimum[next] = minimum[queue[head]] + 1
						queue[tail] = next
						tail++
					}
				}
			}
		}
		itemSlack := pool
		for _, target := range rows {
			itemSlack -= minimum[target%d]
		}
		// Count and length choose their moduli independently.
		if itemSlack < bestItemSlack || (itemSlack == bestItemSlack && pool > remainingItems) {
			bestItemSlack, itemDivisor, remainingItems = itemSlack, d, pool
			copy(minimumItems, minimum[:d])
		}
	}
	for length := range contribution {
		contribution[length] = 0
		if length%divisor != 0 {
			contribution[length] = length
		}
	}
	capacity = 0
	for _, length := range ships {
		capacity += contribution[length]
	}
	suffixResidue, suffixItems = make([]int, m+1), make([]int, m+1)
}

func pick(pos int, free []int, reach []sums, k, need int) bool {
	if limited {
		calls++
		if calls > searchLimit {
			return false
		}
	}
	if minimumItems[need%itemDivisor]+suffixItems[pos+1] > remainingItems {
		return false
	}
	if need%divisor+suffixResidue[pos+1] > capacity {
		return false
	}
	if need == 0 {
		return fill(pos + 1)
	}
	if !reach[k].has(need) {
		return false
	}
	last := -1
	for j := k; j < len(free); j++ {
		length := ships[free[j]]
		// equal ships are interchangeable: try each length once per place
		if length == last || length > need || !reach[j+1].has(need-length) {
			continue
		}
		last = length
		if score != nil && score[length]+score[need-length] != score[need] {
			continue
		}
		owner[free[j]] = order[pos]
		capacity -= contribution[length]
		if length%itemDivisor != 0 {
			remainingItems--
		}
		if pick(pos, free, reach, j+1, need-length) {
			return true
		}
		owner[free[j]] = -1
		capacity += contribution[length]
		if length%itemDivisor != 0 {
			remainingItems++
		}
		if limited && calls > searchLimit {
			return false
		}
	}
	return false
}

func fill(pos int) bool {
	var free []int
	for i := 0; i < n; i++ {
		if owner[i] < 0 {
			free = append(free, i)
		}
	}
	if pos == m-1 {
		// the last row takes every ship that is left
		sum := 0
		for _, i := range free {
			sum += ships[i]
		}
		if sum != rows[order[pos]] {
			return false
		}
		for _, i := range free {
			owner[i] = order[pos]
		}
		return true
	}
	// reach[k]: the sums that the free ships from k on can make
	limit, largest := maxSum, 0
	for q := pos; q < m; q++ {
		if rows[order[q]] > largest {
			largest = rows[order[q]]
		}
	}
	if largest < limit {
		limit = largest
	}
	width := limit/bits + 1
	storage := make([]uint64, (len(free)+1)*width)
	reach := make([]sums, len(free)+1)
	for i := range reach {
		reach[i] = storage[i*width : (i+1)*width]
	}
	reach[len(free)][0] = 1
	for k := len(free) - 1; k >= 0; k-- {
		reach[k] = reach[k+1].shiftOr(ships[free[k]], reach[k])
	}
	for q := pos; q < m; q++ {
		if !reach[0].has(rows[order[q]]) {
			return false
		}
	}
	return pick(pos, free, reach, 0, rows[order[pos]])
}

func main() {
	n, m = integer(), integer()
	ships = make([]int, n)
	rows = make([]int, m)
	for i := range ships {
		ships[i] = integer()
	}
	for i := range rows {
		rows[i] = integer()
	}
	for i := 1; i < len(ships); i++ {
		value, j := ships[i], i
		for j > 0 && ships[j-1] < value {
			ships[j] = ships[j-1]
			j--
		}
		ships[j] = value
	}
	// try the shortest rows first as a heuristic
	order = make([]int, m)
	for r := range order {
		order[r] = r
	}
	for i := 1; i < len(order); i++ {
		value, j := order[i], i
		for j > 0 && (rows[order[j-1]] > rows[value] ||
			rows[order[j-1]] == rows[value] && order[j-1] > value) {
			order[j] = order[j-1]
			j--
		}
		order[j] = value
	}
	owner = make([]int, n)
	for i := range owner {
		owner[i] = -1
	}
	prepareResidueBound()
	state := 1
	// restart costly searches in a reproducible order; the final search is complete
	for attempt := 0; attempt <= attempts; attempt++ {
		if attempt == 1 {
			prepareTightScores()
		}
		for q := m - 1; q >= 0; q-- {
			suffixResidue[q] = suffixResidue[q+1] + rows[order[q]]%divisor
		}
		for q := m - 1; q >= 0; q-- {
			suffixItems[q] = suffixItems[q+1] + minimumItems[rows[order[q]]%itemDivisor]
		}
		calls = 0
		limited = attempt < attempts
		if fill(0) {
			break
		}
		for i := m - 1; i > 0; i-- {
			state = (state*rngMultiplier + 1) % rngMod
			j := state % (i + 1)
			order[i], order[j] = order[j], order[i]
		}
		rank := make([]int, (maxShipLength + 1))
		for i := range rank {
			rank[i] = i
		}
		for i := maxShipLength; i > 1; i-- {
			state = (state*rngMultiplier + 1) % rngMod
			j := 1 + state%i
			rank[i], rank[j] = rank[j], rank[i]
		}
		for i := 1; i < len(ships); i++ {
			value, j := ships[i], i
			for j > 0 && rank[ships[j-1]] > rank[value] {
				ships[j] = ships[j-1]
				j--
			}
			ships[j] = value
		}
	}
	out := make([]byte, 0, itemTextCapacity*n+1)
	for r := 0; r < m; r++ {
		count := 0
		for _, row := range owner {
			if row == r {
				count++
			}
		}
		writeInteger(count)
		out = out[:0]
		first := true
		for i, row := range owner {
			if row == r {
				if !first {
					out = append(out, ' ')
				}
				first = false
				out = appendInteger(out, int64(ships[i]))
			}
		}
		out = append(out, '\n')
		writeBytes(out)
	}
}

const inputBufferBytes = 256

var inputBuffer [inputBufferBytes]byte
var inputPosition, inputLength int

// Keep only a bounded refill buffer and the current token; Read may return partial data.
// Refill a fixed byte buffer; EOF is separate from every possible input byte.
func nextByte() int {
	if inputPosition == inputLength {
		inputLength, _ = os.Stdin.Read(inputBuffer[:])
		inputPosition = 0
		if inputLength == 0 {
			return -1
		}
	}
	ch := inputBuffer[inputPosition]
	inputPosition++
	return int(ch)
}

// Read the single input stream once and convert tokens without fmt reflection.
// Parse decimal input directly to avoid fmt's reflection and token allocations.
func integer() int {
	position, length := inputPosition, inputLength
	read := func() int {
		if position == length {
			inputPosition = position
			ch := nextByte()
			position, length = inputPosition, inputLength
			return ch
		}
		ch := int(inputBuffer[position])
		position++
		return ch
	}
	ch := read()
	for ch >= 0 && ch <= ' ' {
		ch = read()
	}
	negative := ch == '-'
	if negative || ch == '+' {
		ch = read()
	}
	value := 0
	for ch >= '0' && ch <= '9' {
		if negative {
			value = value*10 - (ch - '0')
		} else {
			value = value*10 + ch - '0'
		}
		ch = read()
	}
	if ch >= 0 {
		position--
	}
	inputPosition = position
	return value
}

// Reuse one output buffer; io.Writer cannot retain it after Write returns.
func writeBytes(data []byte) {
	for len(data) > 0 {
		count, err := os.Stdout.Write(data)
		if count > 0 {
			data = data[count:]
		}
		if err != nil || count == 0 {
			return
		}
	}
}
func appendInteger(out []byte, value int64) []byte {
	var buffer [integerBufferBytes]byte
	at := len(buffer)
	negative := value < 0
	var magnitude uint64
	if negative {
		magnitude = uint64(-(value + 1)) + 1
	} else {
		magnitude = uint64(value)
	}
	for {
		at--
		buffer[at] = byte('0' + magnitude%10)
		magnitude /= 10
		if magnitude == 0 {
			break
		}
	}
	if negative {
		at--
		buffer[at] = '-'
	}
	return append(out, buffer[at:]...)
}
func writeInteger(value int) {
	var bytes [integerBufferBytes]byte
	out := appendInteger(bytes[:0], int64(value))
	out = append(out, '\n')
	writeBytes(out)
}
