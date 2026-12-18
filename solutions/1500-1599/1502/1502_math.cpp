#include <cstdio>

int main() {
    long long n;
    scanf("%lld", &n);
    // Value v appears once on each of the n non-double tiles v-w (w != v),
    // and twice on v-v, so the total is (n + 2) * (0 + ... + n).
    printf("%lld\n", (n + 2) * n * (n + 1) / 2);
}
