#include <cstdio>

// The scanf/puts version used less memory than iostream in the recorded run.
int main() {
    int size;
    if (scanf("%d", &size) != 1)
        return 0;
    int total = size * (size + 1) / 2;
    puts(total % 2 == 0 ? "black" : "grimy");
}
