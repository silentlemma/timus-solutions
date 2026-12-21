import sys

n, k = map(int, sys.stdin.buffer.read().split())
# For K <= N, leave an s x s hole with r = N mod K and s = min(r, K - r).
r = n % k
s = min(r, k - r)
print((n * n - s * s) // k if n >= k else 0)
