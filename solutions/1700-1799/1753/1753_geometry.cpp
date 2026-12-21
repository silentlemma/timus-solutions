#include <cmath>
#include <cstdio>

int main() {
    double rim, book, shelf;
    if (scanf("%lf %lf %lf", &rim, &book, &shelf) < 1)
        return 0;
    // With the foot x from the rim, let r = hypot(x, rim). The midpoint shifts left
    // by x * (book / (2*r) - 1), maximal at r^3 = book * rim^2 / 2 if book > 2 * rim.
    // Otherwise the maximum shift is zero at x = 0.
    double r = std::cbrt(book * rim * rim / 2);
    double shift = 0;
    if (r > rim) {
        double x = std::sqrt(r * r - rim * rim);
        shift = x * (book / (2 * r) - 1);
    }
    printf("%.6f\n", shift);
    return 0;
}
