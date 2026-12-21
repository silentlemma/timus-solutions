#include <algorithm>
#include <cstdio>
#include <vector>

constexpr long long THOUSANDTHS = 1000;

// Floor the squared distance in half-thousandths of the diameter.
static long long scaledSquare(long long px, long long py, long long ax, long long ay, long long bx,
                              long long by) {
    constexpr long long scale = 16 * THOUSANDTHS * THOUSANDTHS;
    long long dx = bx - ax, dy = by - ay;
    long long t = (px - ax) * dx + (py - ay) * dy, length2 = dx * dx + dy * dy;
    if (t <= 0) {
        return scale * ((px - ax) * (px - ax) + (py - ay) * (py - ay));
    }
    if (t >= length2) {
        return scale * ((px - bx) * (px - bx) + (py - by) * (py - by));
    }
    long long cross = (px - ax) * dy - (py - ay) * dx;
    long long square = cross * cross;
    // Divide first to avoid overflowing the scaled numerator.
    return square / length2 * scale + square % length2 * scale / length2;
}

static long long roundedDiameter(long long square) {
    long long low = 0, high = 1LL << 25; // Larger than 4000 times the diagonal.
    while (high - low > 1) {
        long long mid = (low + high) / 2;
        if (mid * mid <= square) {
            low = mid;
        } else {
            high = mid;
        }
    }
    return (low + 1) / 2;
}

int main() {
    long long px, py;
    int n;
    scanf("%lld %lld %d", &px, &py, &n);
    std::vector<long long> x(n), y(n);
    for (int i = 0; i < n; i++) {
        scanf("%lld %lld", &x[i], &y[i]);
    }
    bool inside = true;
    long long best = 1LL << 50;
    for (int i = 0; i < n; i++) {
        int j = (i + 1) % n;
        // inside a counterclockwise polygon the point is left of every edge
        if ((x[j] - x[i]) * (py - y[i]) - (y[j] - y[i]) * (px - x[i]) < 0) {
            inside = false;
        }
        best = std::min(best, scaledSquare(px, py, x[i], y[i], x[j], y[j]));
    }
    long long answer = inside ? 0 : roundedDiameter(best);
    printf("%lld.%03lld\n", answer / THOUSANDTHS, answer % THOUSANDTHS);
}
