public class Main {
    static final long THOUSANDTHS = 1000;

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

        int nextInt() { return (int)nextLong(); }
    }

    // Floor the squared distance in half-thousandths of the diameter.
    static long scaledSquare(long px, long py, long ax, long ay, long bx, long by) {
        final long scale = 16 * THOUSANDTHS * THOUSANDTHS;
        long dx = bx - ax, dy = by - ay;
        long t = (px - ax) * dx + (py - ay) * dy, length2 = dx * dx + dy * dy;
        if (t <= 0) {
            return scale * ((px - ax) * (px - ax) + (py - ay) * (py - ay));
        }
        if (t >= length2) {
            return scale * ((px - bx) * (px - bx) + (py - by) * (py - by));
        }
        long cross = (px - ax) * dy - (py - ay) * dx;
        long square = cross * cross;
        // Divide first to avoid overflowing the scaled numerator.
        return square / length2 * scale + square % length2 * scale / length2;
    }

    static long roundedDiameter(long square) {
        long low = 0, high = 1L << 25; // Larger than 4000 times the diagonal.
        while (high - low > 1) {
            long mid = (low + high) / 2;
            if (mid * mid <= square) {
                low = mid;
            } else {
                high = mid;
            }
        }
        return (low + 1) / 2;
    }

    public static void main(String[] args) {
        FastInput in = new FastInput(System.in);
        long px = in.nextLong(), py = in.nextLong();
        int n = in.nextInt();
        long[] x = new long[n], y = new long[n];
        for (int i = 0; i < n; i++) {
            x[i] = in.nextLong();
            y[i] = in.nextLong();
        }
        boolean inside = true;
        long best = Long.MAX_VALUE;
        for (int i = 0; i < n; i++) {
            int j = (i + 1) % n;
            // inside a counterclockwise polygon the point is left of every edge
            if ((x[j] - x[i]) * (py - y[i]) - (y[j] - y[i]) * (px - x[i]) < 0) {
                inside = false;
            }
            best = Math.min(best, scaledSquare(px, py, x[i], y[i], x[j], y[j]));
        }
        long answer = inside ? 0 : roundedDiameter(best);
        // The extra leading 1 lets us emit three digits without a locale formatter.
        String digits = Long.toString(THOUSANDTHS + answer % THOUSANDTHS);
        System.out.println(answer / THOUSANDTHS + "." + digits.substring(1));
    }
}
