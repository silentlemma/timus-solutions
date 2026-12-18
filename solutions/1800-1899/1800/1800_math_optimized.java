public class Main {
    static final int INPUT_CAPACITY = 64, DECIMAL = 10;
    static final byte[] buffer = new byte[INPUT_CAPACITY];
    static int position, available;
    static int read() throws java.io.IOException {
        if (position == available) {
            do {
                available = System.in.read(buffer);
            } while (available == 0);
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
        if (negative || c == '+')
            c = read();
        int value = 0;
        while (c >= '0' && c <= '9') {
            value = value * DECIMAL + c - '0';
            c = read();
        }
        return negative ? -value : value;
    }
    // At odd vertical endpoint j, 200*r^2 times the continued lower-tip height is
    // (2*h-l)*r^2 - 981*15^2*j^2. The scale below is 981*15^2.
    static final long SCALE = 220725;
    // 220725*97^2 > 2*1000^3 bounds the first nonpositive vertical endpoint.
    static final int LAST_PAIR = 48;

    static boolean solve(int length, int height, int turns) {
        long threshold = (2L * height - length) * turns * turns;
        int low = 0, high = LAST_PAIR;
        while (low < high) {
            int middle = (low + high) / 2;
            long vertical = 2L * middle + 1;
            if (SCALE * vertical * vertical >= threshold)
                high = middle;
            else
                low = middle + 1;
        }
        // Any contact makes the next vertical endpoint negative on the continued curve.
        // Contact is in this same-face half turn; successive verticals alternate faces.
        return (low & 1) == 0;
    }

    // The reflected entry-point exception type is already bootstrapped by the VM.
    public static void main(String[] args) throws Exception {
        boolean butter = solve(nextInt(), nextInt(), nextInt());
        System.out.write(butter ? new byte[] {'b', 'u', 't', 't', 'e', 'r', '\n'}
                                : new byte[] {'b', 'r', 'e', 'a', 'd', '\n'});
        // Flush the complete answer before returning normally from main.
        System.out.flush();
    }
}
