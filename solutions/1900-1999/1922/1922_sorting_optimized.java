public class Main {
    private static final class FastInput {
        private static final int BUFFER_SIZE = 1024;
        private final java.io.InputStream input;
        private final byte[] buffer = new byte[BUFFER_SIZE];
        private int position, length;

        FastInput(java.io.InputStream input) { this.input = input; }

        private int read() {
            if (position == length) {
                try {
                    do {
                        length = input.read(buffer);
                    } while (length == 0);
                } catch (java.io.IOException failure) {
                    throw new IllegalStateException(failure);
                }
                position = 0;
                if (length < 0) {
                    length = 0;
                    return -1;
                }
            }
            return buffer[position++] & 255;
        }

        long nextLong() {
            int character = read();
            while (character >= 0 && character <= ' ') {
                character = read();
            }
            if (character < 0) {
                throw new java.util.NoSuchElementException();
            }
            boolean negative = character == '-';
            if (negative || character == '+') {
                character = read();
            }
            long value = 0;
            while (character >= '0' && character <= '9') {
                // Negative accumulation also represents Long.MIN_VALUE exactly.
                value = value * 10 - (character - '0');
                character = read();
            }
            return negative ? value : -value;
        }
    }

    private static final int FOUR_DIGIT_MIN = 1000;
    private static final int PREFIX = 4;
    private static final int BYTES_PER_MEMBER = 5;

    private static int prepend(byte[] line, int end, long value) {
        // Keep the magnitude negative so Long.MIN_VALUE is representable.
        long remaining = value > 0 ? -value : value;
        do {
            line[--end] = (byte)('0' - remaining % 10);
            remaining /= 10;
        } while (remaining != 0);
        return end;
    }

    public static void main(String[] args) throws java.io.IOException {
        FastInput input = new FastInput(System.in);
        int n = (int)input.nextLong();
        int[] head = new int[n + 2], next = new int[n + 1];
        for (int i = 1; i <= n; ++i) {
            int need = (int)input.nextLong();
            if (need <= n) {
                next[i] = head[need];
                head[need] = i;
            }
        }

        // Retain only the qualifying prefix lengths, not every copied member list.
        int[] sizes = new int[n];
        int eligible = 0, teams = 0;
        for (int size = 1; size <= n; ++size) {
            for (int i = head[size]; i != 0; i = next[i])
                ++eligible;
            if (eligible == size && head[size + 1] == 0)
                sizes[teams++] = size;
        }

        // Reserve four leading digits. Each team extends the previous member list.
        byte[] line = new byte[PREFIX + BYTES_PER_MEMBER * n + 1];
        int start = prepend(line, PREFIX, teams);
        line[PREFIX] = '\n';
        System.out.write(line, start, PREFIX + 1 - start);
        int end = PREFIX, threshold = 1;
        for (int t = 0; t < teams; ++t) {
            int size = sizes[t];
            while (threshold <= size) {
                for (int i = head[threshold]; i != 0; i = next[i]) {
                    line[end++] = ' ';
                    int digits = i < 10 ? 1 : i < 100 ? 2 : i < FOUR_DIGIT_MIN ? 3 : 4;
                    end += digits;
                    prepend(line, end, i);
                }
                ++threshold;
            }
            start = prepend(line, PREFIX, size);
            line[end] = '\n';
            System.out.write(line, start, end + 1 - start);
        }
        System.out.flush();
    }
}
