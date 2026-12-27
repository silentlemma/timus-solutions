import sys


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
    # Masking implements the same nonnegative wrap modulo 2**16.
    RNG_MASK = 0xFFFF
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, m = data[:2]
    ships = sorted(data[2 : n + 2], reverse=True)
    rows = sorted((t, i) for i, t in enumerate(data[n + 2 :]))
    del data
    score = None
    owner = [-1] * n

    def search(pos, need=-1, start=0, free=None, reach=None):
        nonlocal calls
        if need < 0:
            if pos == m - 1:
                # Equal totals and exact completed rows determine the last.
                for i in range(n):
                    if owner[i] < 0:
                        owner[i] = rows[pos][1]
                return True
            free = [i for i in range(n) if owner[i] < 0]
            reach = [1] * (len(free) + 1)
            for j in range(len(free) - 1, -1, -1):
                reach[j] = reach[j + 1] | reach[j + 1] << ships[free[j]]
            for target, _ in rows[pos:]:
                if not reach[0] >> target & 1:
                    return False
            need = rows[pos][0]
        calls += 1
        if calls > budget:
            return False
        if not need:
            return search(pos + 1)
        last = 0
        for j in range(start, len(free)):
            length = ships[free[j]]
            if length == last or length > need or not reach[j + 1] >> (need - length) & 1:
                continue
            last = length
            rest = need - length
            if score and score[length] + score[rest] != score[need]:
                continue
            owner[free[j]] = rows[pos][1]
            if search(pos, rest, j + 1, free, reach):
                return True
            owner[free[j]] = -1
            if calls > budget:
                return False
        return False

    # Bounded trials unwind fully; the final infinite budget is complete.
    state = 1
    for attempt in range(-1, 129):
        if attempt == 0:
            score = tight_scores(ships, [t for t, _ in rows])
        calls, budget = 0, 256 if attempt < 128 else float("inf")
        if search(0):
            break
        if attempt < 0:
            continue
        rows.append(rows.pop(0))
        # Equal lengths have equal keys and stay adjacent after sorting.
        state = (state * 97 + 1) & RNG_MASK
        ships.sort(key=lambda length: ((length ^ state) * 97) & RNG_MASK)
    for r in range(m):
        row = [ships[i] for i in range(n) if owner[i] == r]
        print(len(row))
        print(*row)


main()
