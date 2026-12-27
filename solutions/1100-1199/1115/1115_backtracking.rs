use std::io::{self, Read};

const RNG_MULTIPLIER: usize = 97;
const MAX_SHIP_LENGTH: usize = 100;
const MIN_DIVISOR: usize = 2;
// no row is longer than all the ships together: 99 * 100
const MAX_SUM: usize = 10000;
const SEARCH_LIMIT: usize = 256;
const ATTEMPTS: usize = 128;
const RNG_MOD: usize = 65536;
const BITS: usize = 64;
const WORDS: usize = (MAX_SUM + BITS - 1) / BITS;

type Sums = Vec<u64>;

fn has(s: &Sums, v: usize) -> bool {
    s[v / BITS] >> (v % BITS) & 1 == 1
}

// s | s << by
fn shift_or(s: &Sums, by: usize) -> Sums {
    let mut out = s.clone();
    let (w, b) = (by / BITS, by % BITS);
    for i in (w..WORDS).rev() {
        let mut v = s[i - w] << b;
        if b > 0 && i > w {
            v |= s[i - w - 1] >> (BITS - b);
        }
        out[i] |= v;
    }
    out
}

// Scaled remainders are subadditive. When totals tie, no split can afford a carry.
fn tight_scores(ships: &[usize], rows: &[usize]) -> Vec<usize> {
    let mut score = vec![0; rows.iter().max().unwrap() + 1];
    let mut seen = [false; MAX_SHIP_LENGTH + 1];
    for &d in ships {
        if seen[d] {
            continue;
        }
        seen[d] = true;
        for k in 1..d {
            let used: usize = ships.iter().map(|x| k * x % d).sum();
            let required: usize = rows.iter().map(|t| k * t % d).sum();
            if used != 0 && used == required {
                for (x, value) in score.iter_mut().enumerate() {
                    *value += k * x % d;
                }
            }
        }
    }
    score
}

// Each unfinished row needs at least its remainder in nondivisible ship length.
fn residue_bound(ships: &[usize], rows: &[usize]) -> (usize, Vec<usize>, usize) {
    let mut divisor = MIN_DIVISOR;
    let mut best_slack = i32::MAX;
    for d in MIN_DIVISOR..=MAX_SHIP_LENGTH {
        let available: usize = ships.iter().copied().filter(|length| length % d != 0).sum();
        // A common divisor cannot prune any feasible branch.
        if available == 0 {
            continue;
        }
        let required: usize = rows.iter().map(|target| target % d).sum();
        let slack = available as i32 - required as i32;
        if slack < best_slack {
            best_slack = slack;
            divisor = d;
        }
    }
    let contribution: Vec<usize> = (0..=MAX_SHIP_LENGTH)
        .map(|length| if length % divisor != 0 { length } else { 0 })
        .collect();
    let capacity = ships.iter().map(|&length| contribution[length]).sum();
    (divisor, contribution, capacity)
}

// Unlimited reuse of present nonzero residues relaxes every real row.
// Unit-edge BFS bounds the number of nondivisible ships it needs.
fn item_bound(ships: &[usize], rows: &[usize]) -> (usize, Vec<usize>, usize) {
    let unreachable = MAX_SHIP_LENGTH + 1;
    let mut best_slack = ships.len() + 1;
    let mut best = (MIN_DIVISOR, Vec::new(), 0);
    for d in MIN_DIVISOR..=MAX_SHIP_LENGTH {
        let mut residues = vec![false; d];
        let mut remaining = 0;
        for &length in ships {
            if length % d != 0 {
                residues[length % d] = true;
                remaining += 1;
            }
        }
        if remaining == 0 {
            continue;
        }
        let mut minimum = vec![unreachable; d];
        minimum[0] = 0;
        let mut queue = vec![0];
        let mut head = 0;
        while head < queue.len() {
            for step in 1..d {
                if residues[step] {
                    let next = (queue[head] + step) % d;
                    if minimum[next] == unreachable {
                        minimum[next] = minimum[queue[head]] + 1;
                        queue.push(next);
                    }
                }
            }
            head += 1;
        }
        let required: usize = rows.iter().map(|target| minimum[target % d]).sum();
        let slack = remaining - required;
        if slack < best_slack || (slack == best_slack && remaining > best.2) {
            best_slack = slack;
            best = (d, minimum, remaining);
        }
    }
    best
}

struct Fleet {
    score: Vec<usize>,
    ships: Vec<usize>,
    rows: Vec<usize>,
    order: Vec<usize>,
    owner: Vec<Option<usize>>,
    calls: usize,
    limited: bool,
    divisor: usize,
    item_divisor: usize,
    contribution: Vec<usize>,
    capacity: usize,
    suffix_residue: Vec<usize>,
    minimum_items: Vec<usize>,
    remaining_items: usize,
    suffix_items: Vec<usize>,
}

impl Fleet {
    fn fill(&mut self, pos: usize) -> bool {
        let free: Vec<usize> = (0..self.ships.len())
            .filter(|&i| self.owner[i].is_none())
            .collect();
        let row = self.order[pos];
        if pos == self.rows.len() - 1 {
            // the last row takes every ship that is left
            if free.iter().map(|&i| self.ships[i]).sum::<usize>() != self.rows[row] {
                return false;
            }
            for &i in &free {
                self.owner[i] = Some(row);
            }
            return true;
        }
        // reach[k]: the sums that the free ships from k on can make
        let mut reach = vec![vec![0u64; WORDS]; free.len() + 1];
        reach[free.len()][0] = 1;
        for k in (0..free.len()).rev() {
            reach[k] = shift_or(&reach[k + 1], self.ships[free[k]]);
        }
        for q in pos..self.rows.len() {
            if !has(&reach[0], self.rows[self.order[q]]) {
                return false;
            }
        }
        self.pick(pos, &free, &reach, 0, self.rows[row])
    }

    fn pick(&mut self, pos: usize, free: &[usize], reach: &[Sums], k: usize, need: usize) -> bool {
        if self.limited {
            self.calls += 1;
            if self.calls > SEARCH_LIMIT {
                return false;
            }
        }
        if self.minimum_items[need % self.item_divisor] + self.suffix_items[pos + 1]
            > self.remaining_items
        {
            return false;
        }
        if need % self.divisor + self.suffix_residue[pos + 1] > self.capacity {
            return false;
        }
        if need == 0 {
            return self.fill(pos + 1);
        }
        if !has(&reach[k], need) {
            return false;
        }
        let mut last = None;
        for j in k..free.len() {
            let length = self.ships[free[j]];
            // equal ships are interchangeable: try each length once per place
            if last == Some(length) || length > need || !has(&reach[j + 1], need - length) {
                continue;
            }
            last = Some(length);
            if !self.score.is_empty()
                && self.score[length] + self.score[need - length] != self.score[need]
            {
                continue;
            }
            self.owner[free[j]] = Some(self.order[pos]);
            self.capacity -= self.contribution[length];
            if length % self.item_divisor != 0 {
                self.remaining_items -= 1;
            }
            if self.pick(pos, free, reach, j + 1, need - length) {
                return true;
            }
            self.owner[free[j]] = None;
            self.capacity += self.contribution[length];
            if length % self.item_divisor != 0 {
                self.remaining_items += 1;
            }
            if self.limited && self.calls > SEARCH_LIMIT {
                return false;
            }
        }
        false
    }
}

fn main() {
    let mut input = String::new();
    io::stdin().read_to_string(&mut input).unwrap();
    let mut tok = input
        .split_ascii_whitespace()
        .map(|t| t.parse::<usize>().unwrap());
    let (n, m) = (tok.next().unwrap(), tok.next().unwrap());
    let mut ships: Vec<usize> = tok.by_ref().take(n).collect();
    ships.sort_unstable_by(|a, b| b.cmp(a));
    let rows: Vec<usize> = tok.take(m).collect();
    // try the shortest rows first as a heuristic
    let mut order: Vec<usize> = (0..m).collect();
    order.sort_by_key(|&r| (rows[r], r));
    let (divisor, contribution, capacity) = residue_bound(&ships, &rows);
    let (item_divisor, minimum_items, remaining_items) = item_bound(&ships, &rows);
    let mut fleet = Fleet {
        score: Vec::new(),
        ships,
        rows,
        order,
        owner: vec![None; n],
        calls: 0,
        limited: true,
        divisor,
        item_divisor,
        contribution,
        capacity,
        suffix_residue: vec![0; m + 1],
        minimum_items,
        remaining_items,
        suffix_items: vec![0; m + 1],
    };
    let mut state = 1;
    // restart costly searches in a reproducible order; the final search is complete
    for attempt in 0..=ATTEMPTS {
        if attempt == 1 {
            fleet.score = tight_scores(&fleet.ships, &fleet.rows);
        }
        for q in (0..m).rev() {
            fleet.suffix_residue[q] =
                fleet.suffix_residue[q + 1] + fleet.rows[fleet.order[q]] % fleet.divisor;
        }
        for q in (0..m).rev() {
            fleet.suffix_items[q] = fleet.suffix_items[q + 1]
                + fleet.minimum_items[fleet.rows[fleet.order[q]] % fleet.item_divisor];
        }
        fleet.calls = 0;
        fleet.limited = attempt < ATTEMPTS;
        if fleet.fill(0) {
            break;
        }
        for i in (1..m).rev() {
            state = (state * RNG_MULTIPLIER + 1) % RNG_MOD;
            fleet.order.swap(i, state % (i + 1));
        }
        let mut rank: Vec<usize> = (0..=MAX_SHIP_LENGTH).collect();
        for i in (2..=MAX_SHIP_LENGTH).rev() {
            state = (state * RNG_MULTIPLIER + 1) % RNG_MOD;
            rank.swap(i, 1 + state % i);
        }
        fleet.ships.sort_by_key(|&length| rank[length]);
    }
    let mut out = String::new();
    for r in 0..m {
        let row: Vec<String> = (0..n)
            .filter(|&i| fleet.owner[i] == Some(r))
            .map(|i| fleet.ships[i].to_string())
            .collect();
        out.push_str(&format!("{}\n{}\n", row.len(), row.join(" ")));
    }
    print!("{}", out);
}
