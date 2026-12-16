#include <algorithm>
#include <cstdio>

int main() {
    double h, t, v, x;
    if (scanf("%lf %lf %lf %lf", &h, &t, &v, &x) == EOF)
        return 0;
    // For the minimum, use speed x or less and cover any deficit at v.
    // If h > t*x, speed h/t counts for all t seconds. Otherwise h/x is
    // only a supremum, approached as the speed tends to x from above.
    double least = std::max(0.0, h - t * x) / (v - x);
    double most = std::min(t, h / x);
    printf("%.6f %.6f\n", least, most);
    return 0;
}
