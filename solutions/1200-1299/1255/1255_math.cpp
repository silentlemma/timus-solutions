#include <algorithm>
#include <cstdio>

int main() {
    long long n, k;
    scanf("%lld %lld", &n, &k);
    // For K <= N, leave an s x s hole with r = N mod K and s = min(r, K - r).
    long long r = n % k, s = std::min(r, k - r);
    printf("%lld\n", n < k ? 0 : (n * n - s * s) / k);
}
