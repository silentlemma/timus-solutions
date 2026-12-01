#include <cstdio>
#include <iostream>

int main() {
    int l, k, h;
    std::cin >> l >> k >> h;
    // Each complete k-km stretch takes h hours; for r = l mod k,
    // the remaining r km take between 0 and h hours (zero if r = 0).
    int whole = l / k, rest = l % k;
    printf("%.8f %.8f\n", (double)whole * h, (double)(whole + (rest > 0)) * h);
}
