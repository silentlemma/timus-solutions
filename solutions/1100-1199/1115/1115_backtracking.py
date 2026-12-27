import sys


RNG_MULTIPLIER = 97
MAX_SHIP_LENGTH = 100
MIN_DIVISOR = 2
SEARCH_LIMIT = 256
ATTEMPTS = 128
RNG_MOD = 65536


# Unlimited reuse of present nonzero residues relaxes every real row.
# Shortest unit-edge paths give a necessary number of special ships.
def item_bound(ships, rows):
    best_key = (len(ships) + 1, 0)
    for d in range(MIN_DIVISOR, MAX_SHIP_LENGTH + 1):
        residues = {length % d for length in ships if length % d}
        if not residues:
            continue
        remaining = sum(bool(length % d) for length in ships)
        minimum = [MAX_SHIP_LENGTH + 1] * d
        minimum[0] = 0
        queue = [0]
        for residue in queue:
            for step in residues:
                following = (residue + step) % d
                if minimum[following] == MAX_SHIP_LENGTH + 1:
                    minimum[following] = minimum[residue] + 1
                    queue.append(following)
        key = remaining - sum(minimum[target % d] for target in rows), -remaining
        if key < best_key:
            best_key = key
            best = d, minimum, remaining
    return best


def tight_scores(ships, targets):
    # Every scaled remainder is subadditive. When totals tie, no row can
    # afford a carry, even on an intermediate split into ship and rest.
    score = [0] * (max(targets) + 1)
    for d in set(ships):
        for k in range(1, d):
            used = sum(k * x % d for x in ships)
            if used and used == sum(k * t % d for t in targets):
                for x in range(len(score)):
                    score[x] += k * x % d
    return score


def main():
    tok = iter(map(int, sys.stdin.read().split()))
    n, m = next(tok), next(tok)
    ships = sorted((next(tok) for _ in range(n)), reverse=True)
    rows = [next(tok) for _ in range(m)]
    # try the shortest rows first as a heuristic
    order = sorted(range(m), key=lambda r: rows[r])
    owner = [-1] * n

    # For any modulus, each unfinished row needs at least its remainder
    # in length from ships not divisible by that modulus. Use the tightest
    # initial bound, and maintain its available length during backtracking.
    def length_slack(d):
        available = sum(length for length in ships if length % d)
        # A common divisor cannot prune any feasible branch.
        return available == 0, available - sum(target % d for target in rows)

    divisor = min(range(MIN_DIVISOR, MAX_SHIP_LENGTH + 1), key=length_slack)
    contribution = [length if length % divisor else 0 for length in range(MAX_SHIP_LENGTH + 1)]
    capacity = sum(contribution[length] for length in ships)
    suffix_residue = [0] * (m + 1)
    item_divisor, minimum_items, remaining_items = item_bound(ships, rows)
    suffix_items = [0] * (m + 1)

    def fill(pos):
        if pos == m - 1:
            # the last row takes every ship that is left
            rest = [i for i in range(n) if owner[i] < 0]
            if sum(ships[i] for i in rest) != rows[order[pos]]:
                return False
            for i in rest:
                owner[i] = order[pos]
            return True
        free = [i for i in range(n) if owner[i] < 0]
        # reach[k]: the sums that the free ships from k on can make, as bits
        reach = [1] * (len(free) + 1)
        for k in range(len(free) - 1, -1, -1):
            reach[k] = reach[k + 1] | reach[k + 1] << ships[free[k]]
        if any(not reach[0] >> rows[order[q]] & 1 for q in range(pos, m)):
            return False
        return pick(pos, free, reach, 0, rows[order[pos]])

    def pick(pos, free, reach, k, need):
        nonlocal calls, capacity, remaining_items
        if limited:
            calls += 1
            if calls > SEARCH_LIMIT:
                return False
        if minimum_items[need % item_divisor] + suffix_items[pos + 1] > remaining_items:
            return False
        if need % divisor + suffix_residue[pos + 1] > capacity:
            return False
        if need == 0:
            return fill(pos + 1)
        if not reach[k] >> need & 1:
            return False
        last = None
        for j in range(k, len(free)):
            length = ships[free[j]]
            # equal ships are interchangeable: try each length once per place
            if length == last or length > need:
                continue
            if not reach[j + 1] >> (need - length) & 1:
                continue
            last = length
            if score and score[length] + score[need - length] != score[need]:
                continue
            owner[free[j]] = order[pos]
            capacity -= contribution[length]
            remaining_items -= bool(length % item_divisor)
            if pick(pos, free, reach, j + 1, need - length):
                return True
            owner[free[j]] = -1
            capacity += contribution[length]
            remaining_items += bool(length % item_divisor)
            if limited and calls > SEARCH_LIMIT:
                return False
        return False

    score = None
    state = 1
    # restart costly searches in a reproducible order; the final search is complete
    for attempt in range(ATTEMPTS + 1):
        for q in range(m - 1, -1, -1):
            suffix_residue[q] = suffix_residue[q + 1] + rows[order[q]] % divisor
            suffix_items[q] = suffix_items[q + 1] + minimum_items[rows[order[q]] % item_divisor]
        calls = 0
        limited = attempt < ATTEMPTS
        if fill(0):
            break
        if attempt == 0:
            score = tight_scores(ships, rows)
        for i in range(m - 1, 0, -1):
            state = (state * RNG_MULTIPLIER + 1) % RNG_MOD
            j = state % (i + 1)
            order[i], order[j] = order[j], order[i]
        rank = list(range((MAX_SHIP_LENGTH + 1)))
        for i in range(MAX_SHIP_LENGTH, 1, -1):
            state = (state * RNG_MULTIPLIER + 1) % RNG_MOD
            j = 1 + state % i
            rank[i], rank[j] = rank[j], rank[i]
        ships.sort(key=lambda length: rank[length])
    out = []
    for r in range(m):
        row = [ships[i] for i in range(n) if owner[i] == r]
        out.append(str(len(row)))
        out.append(" ".join(map(str, row)))
    print("\n".join(out))


main()
