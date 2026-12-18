public class Main {
    static final int BUFFER_SIZE = 16384;
    static final byte[] input = new byte[BUFFER_SIZE];
    static int position, available;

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
        while (c <= ' ')
            c = read();
        int value = 0;
        while (c >= '0' && c <= '9') {
            value = value * 10 + c - '0';
            c = read();
        }
        return value;
    }

    static final byte[] output = new byte[BUFFER_SIZE];
    static int used;

    static final int MAX_FIELD = 11;

    static void writeInt(int value, int separator) throws java.io.IOException {
        // Reserve room once for all digits and the separator.
        if (used + MAX_FIELD > BUFFER_SIZE) {
            System.out.write(output, 0, used);
            used = 0;
        }
        int start = used;
        do {
            output[used++] = (byte)('0' + value % 10);
            value /= 10;
        } while (value != 0);
        for (int l = start, r = used - 1; l < r; ++l, --r) {
            byte tmp = output[l];
            output[l] = output[r];
            output[r] = tmp;
        }
        output[used++] = (byte)separator;
    }

    public static void main(String[] args) throws Exception {
        int n = nextInt();
        // Absolute deltas and totals are at most (n + 1) * 10000 and fit in signed 32 bits.
        int[] diff = new int[n + 2];
        for (int i = 0; i <= n; i++) {
            int a = nextInt(), b = nextInt(), amount = nextInt();
            diff[a] += amount;
            diff[b + 1] -= amount;
        }
        int total = 0;
        for (int i = 1; i <= n; i++) {
            total += diff[i];
            writeInt(total, i < n ? ' ' : '\n');
        }
        System.out.write(output, 0, used);
    }
}
