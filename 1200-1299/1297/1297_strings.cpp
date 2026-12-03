#include <iostream>
#include <string>

int main() {
    std::string s;
    std::getline(std::cin, s);
    while (!s.empty() && (s.back() == '\r' || s.back() == ' '))
        s.pop_back();
    int n = s.size(), bestStart = 0, bestLen = 0;
    // Each letter and internal gap is a centre: max(0, 2*n - 1) in all.
    // Expand each centre fully; equal lengths keep the leftmost start.
    for (int centre = 0; centre < 2 * n - 1; centre++) {
        int lo = centre / 2, hi = (centre + 1) / 2;
        while (lo >= 0 && hi < n && s[lo] == s[hi]) {
            lo--;
            hi++;
        }
        int length = hi - lo - 1, start = lo + 1;
        if (length > bestLen || (length == bestLen && start < bestStart)) {
            bestStart = start;
            bestLen = length;
        }
    }
    std::cout << s.substr(bestStart, bestLen) << "\n";
    return 0;
}
