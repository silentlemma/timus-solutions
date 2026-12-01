length, k, h = map(int, input().split())
# Each complete k-km stretch takes h hours; for r = l mod k,
# the remaining r km take between 0 and h hours (zero if r = 0).
whole, rest = divmod(length, k)
print("%.8f %.8f" % (whole * h, (whole + (rest > 0)) * h))
