public class Main {
    static final int BUFFER_SIZE = 256, MAX_INTEGER_BYTES = 12, DECIMAL = 10;
    static final byte[] buffer = new byte[BUFFER_SIZE];
    static int position, available, used;

    static int read() throws java.io.IOException {
        if (position == available) {
            available = System.in.read(buffer);
            position = 0;
            if (available < 0)
                return -1;
        }
        return buffer[position++];
    }

    static int nextInt() throws java.io.IOException {
        int c = read();
        while (c >= 0 && c <= ' ')
            c = read();
        boolean negative = c == '-';
        if (negative)
            c = read();
        int value = 0;
        while (c >= '0' && c <= '9') {
            value = DECIMAL * value + c - '0';
            c = read();
        }
        return negative ? -value : value;
    }

    static void flush() {
        System.out.write(buffer, 0, used);
        used = 0;
    }

    static void write(int c) {
        if (used == buffer.length)
            flush();
        buffer[used++] = (byte)c;
    }

    static void number(int value) {
        // Reserve a sign and ten digits; reverse only the digits appended by this call.
        if (used + MAX_INTEGER_BYTES > buffer.length)
            flush();
        long magnitude = value;
        if (magnitude < 0) {
            buffer[used++] = '-';
            magnitude = -magnitude;
        }
        int first = used;
        do {
            buffer[used++] = (byte)('0' + magnitude % DECIMAL);
            magnitude /= DECIMAL;
        } while (magnitude != 0);
        for (int left = first, right = used - 1; left < right; left++, right--) {
            byte temporary = buffer[left];
            buffer[left] = buffer[right];
            buffer[right] = temporary;
        }
    }

    static void finish() { flush(); }

    private static final int PAIRS_PER_CAR = 4, SMALLEST = 600, LARGEST = 700;
    static void output(int value) {
        number(value);
        write('\n');
        finish();
    }

    public static void main(String[] args) throws java.io.IOException {
        int n = nextInt();
        // Completed groups are counted immediately; each bin retains only zero to three pairs.
        byte[] remainder = new byte[LARGEST - SMALLEST + 1];
        int cars = 0;
        for (int i = 0; i < n; i++) {
            int diameter = nextInt() - SMALLEST;
            if (++remainder[diameter] == PAIRS_PER_CAR) {
                remainder[diameter] = 0;
                cars++;
            }
        }
        // All required input is consumed, so output may safely reuse the input byte array.
        output(cars);
    }
}
