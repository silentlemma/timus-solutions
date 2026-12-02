#include <cmath>
#include <cstdio>

// whether v is a perfect square, with the floating root corrected exactly.
static bool square(long long v) {
    long long r = (long long)std::sqrt((double)v);
    while (r * r > v) {
        r--;
    }
    while ((r + 1) * (r + 1) <= v) {
        r++;
    }
    return r * r == v;
}

static const int INPUT_SIZE = 16384;
static const int OUTPUT_SIZE = 4096;
static unsigned char input[INPUT_SIZE];
static char output[OUTPUT_SIZE];
static size_t position = 0, available = 0, used = 0;

static int readByte() {
    if (position == available) {
        available = std::fread(input, 1, INPUT_SIZE, stdin);
        position = 0;
        if (available == 0)
            return EOF;
    }
    return input[position++];
}

// Positions are parsed by hand, but fread amortizes the C stream call over
// a block instead of using getchar for every digit. Tokens may span blocks.
static int readInt() {
    int c = readByte();
    while (c <= ' ' && c != EOF)
        c = readByte();
    int value = 0;
    while (c >= '0' && c <= '9') {
        value = value * 10 + (c - '0');
        c = readByte();
    }
    return value;
}

static void flush() {
    size_t written = 0;
    while (written < used) {
        size_t count = std::fwrite(output + written, 1, used - written, stdout);
        if (count == 0)
            break;
        written += count;
    }
    used = 0;
}

// Each answer is still a digit and a separator; only a bounded block is kept,
// not the whole output string. fwrite replaces the per-character putchar calls.
static void emit(char c) {
    output[used++] = c;
    if (used == OUTPUT_SIZE)
        flush();
}

int main() {
    const long long SQUARE = 8;
    int n = readInt();
    for (int i = 0; i < n; i++) {
        long long k = readInt();
        // the ones stand at 1 + m(m - 1) / 2, that is where 8(k - 1) + 1 is a
        // perfect square
        emit(square(SQUARE * (k - 1) + 1) ? '1' : '0');
        emit(i + 1 < n ? ' ' : '\n');
    }
    flush();
}
