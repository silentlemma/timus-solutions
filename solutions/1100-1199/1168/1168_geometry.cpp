#include <algorithm>
#include <cmath>
#include <cstdio>
#include <iostream>
#include <string>
#include <vector>

// R is a real number; all other lengths are integers, so a squared distance
// is an integer and only the integer part of R*R matters
// above every altitude a station allows: 32000 plus 100000
const long long SKY = 1000000;

long long isqrt(long long v) {
    long long s = std::sqrt((double)v);
    while (s * s > v) {
        s--;
    }
    while ((s + 1) * (s + 1) <= v) {
        s++;
    }
    return s;
}

// Square decimal digits before discarding fractional places: no epsilon may enlarge a sphere.
long long squared_radius(std::string token) {
    int exponent = 0;
    auto e = token.find_first_of("eE");
    if (e != std::string::npos) {
        exponent = std::stoi(token.substr(e + 1));
        token.resize(e);
    }
    auto point = token.find('.');
    int scale = (point == std::string::npos ? 0 : int(token.size() - point - 1)) - exponent;
    std::string digits;
    for (char c : token) {
        if (c >= '0' && c <= '9')
            digits += c;
    }
    auto first = digits.find_first_not_of('0');
    if (first == std::string::npos)
        return 0;
    digits.erase(0, first);
    if (scale >= int(digits.size()))
        return 0;
    if (scale < 0) {
        digits.append(-scale, '0');
        scale = 0;
    }
    std::vector<int> product(2 * digits.size());
    for (int i = 0; i < int(digits.size()); ++i) {
        int carry = 0;
        for (int j = 0; j < int(digits.size()); ++j) {
            int value =
                product[i + j] +
                (digits[digits.size() - 1 - i] - '0') * (digits[digits.size() - 1 - j] - '0') +
                carry;
            product[i + j] = value % 10;
            carry = value / 10;
        }
        product[i + digits.size()] += carry;
    }
    long long result = 0;
    for (int i = int(product.size()) - 1; i >= 2 * scale; --i) {
        result = result * 10 + product[i];
    }
    return result;
}

int main() {
    int m, n, k;
    std::cin >> m >> n >> k;
    std::vector<long long> h(m * n);
    for (auto &x : h) {
        std::cin >> x;
    }
    std::vector<int> si(k), sj(k);
    std::vector<long long> z(k), reach(k);
    std::vector<bool> taken(m * n, false);
    for (int t = 0; t < k; t++) {
        std::string r;
        std::cin >> si[t] >> sj[t] >> r;
        si[t]--;
        sj[t]--;
        z[t] = h[si[t] * n + sj[t]];
        reach[t] = squared_radius(r);
        taken[si[t] * n + sj[t]] = true;
    }
    long long total = 0;
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < n; j++) {
            if (taken[i * n + j]) {
                continue;
            }
            // the receiver at altitude a hears a station at height z when
            // (a - z)^2 <= R^2 - (horizontal distance)^2
            long long low = h[i * n + j], high = SKY;
            for (int t = 0; t < k && low <= high; t++) {
                long long di = i - si[t], dj = j - sj[t];
                long long rest = reach[t] - di * di - dj * dj;
                if (rest < 0) {
                    high = -1;
                    break;
                }
                long long s = isqrt(rest);
                low = std::max(low, z[t] - s);
                high = std::min(high, z[t] + s);
            }
            if (low <= high) {
                total += high - low + 1;
            }
        }
    }
    printf("%lld\n", total);
}
