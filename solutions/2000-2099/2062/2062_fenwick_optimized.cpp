#include <charconv>
#include <cstdint>
#include <cstdio>
#include <vector>

constexpr int BUFFER_SIZE = 32768;
constexpr int DECIMAL = 10;
static unsigned char input[BUFFER_SIZE];
static int position, available;

int next_byte() {
    if (position == available) {
        available = static_cast<int>(std::fread(input, 1, sizeof input, stdin));
        position = 0;
        if (available == 0)
            return EOF;
    }
    return input[position++];
}

int next_int() {
    int ch = next_byte();
    while (ch != EOF && ch <= ' ')
        ch = next_byte();
    int value = 0;
    while (ch >= '0' && ch <= '9') {
        value = value * DECIMAL + ch - '0';
        ch = next_byte();
    }
    return value;
}

std::int64_t point(const std::vector<std::int64_t> &tree, int at) {
    std::int64_t total = 0;
    for (; at != 0; at &= at - 1)
        total += tree[at];
    return total;
}

void add(std::vector<std::int64_t> &tree, int at, std::int64_t value) {
    const int end = static_cast<int>(tree.size());
    for (; at < end; at += at & -at)
        tree[at] += value;
}

int main() {
    const int size = next_int();
    std::vector<std::uint32_t> initial(size + 1);
    for (int i = 1; i <= size; ++i)
        initial[i] = next_int();
    // A composite has a prime factor at most sqrt(size). Zero denotes a prime above 1.
    std::vector<std::uint16_t> factor(size + 1);
    for (int p = 2; p * p <= size; ++p) {
        if (factor[p] != 0)
            continue;
        for (int x = p * p; x <= size; x += p)
            if (factor[x] == 0)
                factor[x] = static_cast<std::uint16_t>(p);
    }
    std::vector<std::int64_t> tree(size + 1);
    std::vector<int> divisors;
    // Divisors depend only on the last index. A nonzero update invalidates
    // the cached charge but leaves the divisor list available for reuse.
    int previous = 0;
    std::int64_t total = 0;
    bool valid = false;
    static char output[BUFFER_SIZE];
    char *end = output;
    for (int count = next_int(); count > 0; --count) {
        if (next_int() == 1) {
            const int particle = next_int();
            if (particle != previous) {
                divisors.assign(1, 1);
                int x = particle;
                while (x > 1) {
                    const int p = factor[x] == 0 ? x : factor[x];
                    const int base = static_cast<int>(divisors.size());
                    int power = 1;
                    // Extend only the divisors formed before processing this prime.
                    do {
                        power *= p;
                        x /= p;
                        for (int i = 0; i < base; ++i)
                            divisors.push_back(divisors[i] * power);
                    } while (x % p == 0);
                }
                previous = particle;
                valid = false;
            }
            if (!valid) {
                total = initial[particle];
                for (int d : divisors)
                    total += point(tree, d);
                valid = true;
            }
            // Even the largest signed 64-bit decimal and its newline fit in 21 bytes.
            if (output + BUFFER_SIZE - end < 21) {
                std::fwrite(output, 1, end - output, stdout);
                end = output;
            }
            end = std::to_chars(end, output + BUFFER_SIZE, total).ptr;
            *end++ = '\n';
        } else {
            const int left = next_int();
            const int right = next_int();
            const std::int64_t power = next_int();
            if (power != 0) {
                add(tree, left, power);
                add(tree, right + 1, -power);
                valid = false;
            }
        }
    }
    std::fwrite(output, 1, end - output, stdout);
}
