#include <cstdio>
#include <vector>

int main() {
    long long n;
    scanf("%lld", &n);
    // A fold at x leaves max(x, length - x), at least ceil(length / 2).
    // Folding floor(length / 2) attains this bound without overhang.
    std::vector<long long> folds;
    while (n > 1) {
        folds.push_back(n / 2);
        n -= n / 2;
    }
    printf("%d\n", (int)folds.size());
    for (size_t i = 0; i < folds.size(); i++) {
        printf(i ? " %lld" : "%lld", folds[i]);
    }
    printf("\n");
}
