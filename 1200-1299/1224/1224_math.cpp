#include <cstdio>

int main() {
    long long n, m;
    scanf("%lld %lld", &n, &m);
    // every full lap turns four times and peels two rows and two columns; the
    // rows or columns run out first, with the initial horizontal sweep setting the branch
    printf("%lld\n", n <= m ? 2 * (n - 1) : 2 * m - 1);
}
