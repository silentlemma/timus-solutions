#include <cstdio>

int main() {
    long long n, k;
    if (scanf("%lld %lld", &n, &k) != 2)
        return 0;
    // Double the working count below min(n, k); it may overshoot n.
    // If computers remain, at most k receive a copy per later hour.
    long long have = 1, hours = 0;
    while (have < n && have < k) {
        have *= 2;
        hours++;
    }
    if (have < n)
        hours += (n - have + k - 1) / k;
    printf("%lld\n", hours);
}
