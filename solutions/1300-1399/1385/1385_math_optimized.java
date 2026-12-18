public class Main {
    static final int DECIMAL_BASE = 10, PREFIX_PLACES = 3;
    static final int BUFFER_SIZE = 4096;
    static final byte[] buffer = new byte[BUFFER_SIZE];
    static int position, available;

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
        while (c <= ' ')
            c = read();
        int value = 0;
        while (c >= '0' && c <= '9') {
            value = value * 10 + c - '0';
            c = read();
        }
        return value;
    }

    public static void main(String[] args) throws Exception {
        int n = nextInt(), places = Math.min(n, PREFIX_PLACES), unit = 1;
        for (int i = 0; i < places; i++)
            unit *= DECIMAL_BASE;
        int count = 0;
        // Divisibility among k < 10 stabilizes once the exponent reaches 3.
        // Derive the short prefix rather than storing literal answer values.
        for (int k = 1; k < DECIMAL_BASE; k++)
            if (unit % k == 0)
                count += unit / k - unit / DECIMAL_BASE;
        // Input is exhausted. Reuse its buffer for the prefix and chunks of zeros.
        int used = places + 1;
        for (int i = used - 1; i >= 0; i--) {
            buffer[i] = (byte)('0' + count % DECIMAL_BASE);
            count /= DECIMAL_BASE;
        }
        for (int i = used; i < Math.min(n + 1, BUFFER_SIZE); i++)
            buffer[i] = '0';
        int remaining = n + 1;
        if (remaining > BUFFER_SIZE) {
            System.out.write(buffer, 0, BUFFER_SIZE);
            remaining -= BUFFER_SIZE;
            for (int i = 0; i < used; i++)
                buffer[i] = '0';
        }
        while (remaining > 0) {
            int chunk = Math.min(remaining, BUFFER_SIZE);
            System.out.write(buffer, 0, chunk);
            remaining -= chunk;
        }
        System.out.write('\n');
        System.out.flush();
    }
}
