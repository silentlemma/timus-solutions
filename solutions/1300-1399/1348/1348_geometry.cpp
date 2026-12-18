#include <cstdio>
#include <cstdlib>
#include <initializer_list>
#include <iostream>
#include <string>

constexpr long long RADIUS_BOUND = 30000;
constexpr long long SQUARED_SCALE = 40000;

// Count the half-cent thresholds reached by sqrt(num / den).
// Divide first so scaling the squared cross product cannot overflow.
long long cents(long long num, long long den) {
    long long scaled = num / den * SQUARED_SCALE + num % den * SQUARED_SCALE / den;
    long long low = 0, high = RADIUS_BOUND * 100;
    while (low + 1 < high) {
        long long mid = (low + high) / 2;
        long long edge = 2 * mid - 1;
        if (edge * edge <= scaled)
            low = mid;
        else
            high = mid;
    }
    return low;
}

int main() {
    long long ax = 0, ay = 0, bx = 0, by = 0, cx = 0, cy = 0;
    std::string token;
    if (!(std::cin >> ax >> ay >> bx >> by >> cx >> cy >> token))
        return 0;
    // an unbounded rope may become infinity; then both extensions are zero.
    double value = std::strtod(token.c_str(), nullptr);
    long long rope = value >= RADIUS_BOUND ? RADIUS_BOUND : static_cast<long long>(value);

    long long dx = bx - ax, dy = by - ay, length = dx * dx + dy * dy;
    long long u = cx - ax, v = cy - ay, dot = u * dx + v * dy;
    long long a = u * u + v * v, b = (cx - bx) * (cx - bx) + (cy - by) * (cy - by);
    // The nearest point is C projected onto AB, clamped to the segment.
    long long nearest;
    if (0 < dot && dot < length) {
        long long cross = dx * v - dy * u;
        nearest = cents(cross * cross, length);
    } else {
        nearest = cents(a < b ? a : b, 1);
    }
    long long farthest = cents(a > b ? a : b, 1);

    for (long long valueInCents : {nearest, farthest}) {
        long long extra = valueInCents > 100 * rope ? valueInCents - 100 * rope : 0;
        printf("%lld.%02lld\n", extra / 100, extra % 100);
    }
    return 0;
}
