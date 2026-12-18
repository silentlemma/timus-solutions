#include <cctype>
#include <iostream>
#include <set>
#include <sstream>
#include <string>

int main() {
    std::string line;
    std::getline(std::cin, line);
    int year, n;
    size_t q;
    std::istringstream(line) >> year >> n >> q;
    std::set<std::string> taken;
    for (int i = 0; i < n && std::getline(std::cin, line); i++) {
        if (!line.empty() && line.back() == '\r')
            line.pop_back();
        const std::string &team = line;
        // the university is everything before " #k"; names differing only
        // in letter case are the same university
        size_t separator = team.rfind(" #");
        std::string university = team.substr(0, separator);
        for (char &c : university) {
            c = std::tolower(static_cast<unsigned char>(c));
        }
        if (taken.count(university)) {
            continue;
        }
        if (taken.size() == q) {
            std::cout << team << "\n";
            return 0;
        }
        taken.insert(university);
    }
}
