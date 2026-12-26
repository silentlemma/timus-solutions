#include <cstdio>
#include <utility>
#include <vector>

// A fixed refill buffer avoids formatted extraction for every command.
class Input {
    char buffer[1 << 16];
    size_t position = 0, length = 0;

  public:
    int get() {
        if (position == length) {
            length = std::fread(buffer, 1, sizeof buffer, stdin);
            position = 0;
            if (length == 0)
                return EOF;
        }
        return buffer[position++];
    }

    int number() {
        int c;
        do {
            c = get();
        } while (c <= ' ' && c != EOF);
        int result = 0;
        while (c >= '0' && c <= '9') {
            result = result * 10 + (c - '0');
            c = get();
        }
        return result;
    }

    void command(char *word) {
        int c;
        do {
            c = get();
        } while (c <= ' ' && c != EOF);
        while (c > ' ') {
            *word++ = static_cast<char>(c);
            c = get();
        }
        *word = '\0';
    }
};

// Buffer the answers as well as the input to avoid per-number formatted output.
class Output {
    char buffer[1 << 16];
    size_t size = 0;

  public:
    void flush() {
        std::fwrite(buffer, 1, size, stdout);
        size = 0;
    }

    void put(char c) {
        if (size == sizeof buffer)
            flush();
        buffer[size++] = c;
    }

    void answer(int value) {
        if (value == 0) {
            for (const char *p = "basic"; *p; ++p)
                put(*p);
        } else {
            char digits[6];
            int count = 0;
            do {
                digits[count++] = static_cast<char>('0' + value % 10);
                value /= 10;
            } while (value);
            while (count)
                put(digits[--count]);
        }
        put('\n');
    }
};

int main() {
    Input input;
    Output output;
    const int count = input.number();
    input.number(); // The maximum program identifier is not needed by the arena.
    // Each command allocates at most one node or one entity.
    // Nodes grow from the front and entity heads grow from the back.
    const int end = count + 2;
    std::vector<std::pair<int, int>> arena(end);
    int used = 0, entities = 1;
    char command[9];
    for (int step = 0; step < count; ++step) {
        input.command(command);
        const int entity = input.number();
        auto &heads = arena[end - entity];
        const auto [learned, undone] = heads;
        if (command[0] == 'l') {
            const int program = input.number();
            arena[++used] = {program, learned};
            heads = {used, 0};
        } else if (command[0] == 'r' && command[1] == 'o') {
            const auto [program, previous] = arena[learned];
            arena[++used] = {program, undone};
            heads = {previous, used};
        } else if (command[0] == 'r') {
            const auto [program, previous] = arena[undone];
            arena[++used] = {program, learned};
            heads = {used, previous};
        } else if (command[0] == 'c' && command[1] == 'l') {
            arena[end - ++entities] = heads;
        } else {
            output.answer(arena[learned].first);
        }
    }
    output.flush();
}
