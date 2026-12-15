public class Main {
    private static final long RADIUS_BOUND = 30000;
    private static final long SQUARED_SCALE = 40000;

    private static final class FastInput {
        private static final int BUFFER_SIZE = 1024;
        private final java.io.InputStream input;
        private final byte[] buffer = new byte[BUFFER_SIZE];
        private int position, length;
        private String cached;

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

        private String token() {
            int character = read();
            while (character >= 0 && character <= ' ') {
                character = read();
            }
            if (character < 0) {
                return null;
            }
            byte[] bytes = new byte[32];
            int size = 0;
            while (character > ' ') {
                if (size == bytes.length) {
                    bytes = java.util.Arrays.copyOf(bytes, 2 * bytes.length);
                }
                bytes[size++] = (byte)character;
                character = read();
            }
            return new String(bytes, 0, size, java.nio.charset.StandardCharsets.UTF_8);
        }

        boolean hasNext() {
            if (cached == null) {
                cached = token();
            }
            return cached != null;
        }

        boolean hasNextLong() {
            if (!hasNext()) {
                return false;
            }
            try {
                Long.parseLong(cached);
                return true;
            } catch (NumberFormatException invalid) {
                return false;
            }
        }

        String next() {
            String value;
            if (cached == null) {
                value = token();
            } else {
                value = cached;
                cached = null;
            }
            if (value == null) {
                throw new java.util.NoSuchElementException();
            }
            return value;
        }

        long nextLong() {
            if (cached != null) {
                return Long.parseLong(next());
            }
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
        double nextDouble() { return Double.parseDouble(next()); }
        FastInput useLocale(java.util.Locale ignored) { return this; }
    }

    // Count the half-cent thresholds reached by sqrt(num / den).
    // Divide first so scaling the squared cross product cannot overflow.
    private static long cents(long num, long den) {
        long scaled = num / den * SQUARED_SCALE + num % den * SQUARED_SCALE / den;
        long low = 0, high = RADIUS_BOUND * 100;
        while (low + 1 < high) {
            long mid = (low + high) / 2;
            long edge = 2 * mid - 1;
            if (edge * edge <= scaled)
                low = mid;
            else
                high = mid;
        }
        return low;
    }

    public static void main(String[] args) {
        FastInput in = new FastInput(System.in);
        long ax = in.nextLong(), ay = in.nextLong(), bx = in.nextLong(), by = in.nextLong();
        long cx = in.nextLong(), cy = in.nextLong();
        String token = in.next();
        // an unbounded rope may become infinity; then both extensions are zero.
        long rope = (long)Math.min(RADIUS_BOUND, Double.parseDouble(token));

        long dx = bx - ax, dy = by - ay, length = dx * dx + dy * dy;
        long u = cx - ax, v = cy - ay, dot = u * dx + v * dy;
        long a = u * u + v * v, b = (cx - bx) * (cx - bx) + (cy - by) * (cy - by);
        // The nearest point is C projected onto AB, clamped to the segment.
        long nearest;
        if (0 < dot && dot < length) {
            long cross = dx * v - dy * u;
            nearest = cents(cross * cross, length);
        } else {
            nearest = cents(a < b ? a : b, 1);
        }
        long farthest = cents(a > b ? a : b, 1);

        for (long amount : new long[] {nearest, farthest}) {
            long extra = Math.max(0, amount - 100 * rope);
            // The input radius is integral. Write the two exact cents digits without a formatter.
            System.out.print(extra / 100);
            System.out.print('.');
            System.out.print(extra / 10 % 10);
            System.out.println(extra % 10);
        }
    }
}
