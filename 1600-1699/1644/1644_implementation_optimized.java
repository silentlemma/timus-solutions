public class Main {

    static final int INPUT_SIZE = 256, OUTPUT_SIZE = 128, DIGITS = 20, DECIMAL = 10;
    static final byte[] input = new byte[INPUT_SIZE], output = new byte[OUTPUT_SIZE],
                        digits = new byte[DIGITS];
    static int position, available, used;
    static int read() throws java.io.IOException {
        if (position == available) {
            available = System.in.read(input);
            position = 0;
            if (available < 0)
                return -1;
        }
        return input[position++];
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
            value = value * DECIMAL + c - '0';
            c = read();
        }
        return negative ? -value : value;
    }
    static void write(int c) {
        if (used == output.length) {
            System.out.write(output, 0, used);
            used = 0;
        }
        output[used++] = (byte)c;
    }
    static void number(long value) {
        if (value < 0) {
            write('-');
            value = -value;
        }
        int length = 0;
        do {
            digits[length++] = (byte)('0' + value % DECIMAL);
            value /= DECIMAL;
        } while (value != 0);
        while (length > 0)
            write(digits[--length]);
    }
    static void finish() { System.out.write(output, 0, used); }

    static void text(String value) {
        for (int i = 0; i < value.length(); i++)
            write(value.charAt(i));
    }

    static final int KNOWN_HUNGRY = 2, KNOWN_FULL = 10;
    static boolean nextIsHungry() throws java.io.IOException {
        int c = read();
        while (c >= 0 && c <= ' ')
            c = read();
        boolean hungry = c == 'h';
        while (c > ' ')
            c = read();
        return hungry;
    }
    public static void main(String[] args) throws java.io.IOException {
        int n = nextInt(), hungry = KNOWN_HUNGRY, full = KNOWN_FULL;
        for (int i = 0; i < n; i++) {
            int count = nextInt();
            if (nextIsHungry())
                hungry = Math.max(hungry, count);
            else
                full = Math.min(full, count);
            // Hungry can only rise and full can only fall; no later record can repair this.
            if (hungry >= full) {
                text("Inconsistent\n");
                finish();
                return;
            }
        }
        number(full);
        write('\n');
        finish();
    }
}
