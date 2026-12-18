public class Main {
    static final int BUFFER_SIZE = 256;
    static final int SIDE = 4, HALF = SIDE / 2;

    static int cost(int a, int b, int c, int d) {
        // Opposite targets cost 4 - a + d and 4 - d + a. Take the larger
        // absolute difference across the two diagonals to minimize the cost.
        return SIDE - Math.max(Math.abs(a - d), Math.abs(b - c));
    }

    public static void main(String[] args) throws java.io.IOException {
        byte[] buffer = new byte[BUFFER_SIZE];
        int[] counts = new int[SIDE];
        int cell = 0;
        // Every valid label has one nonzero digit, even with leading zeroes.
        while (cell < SIDE * SIDE) {
            int length = System.in.read(buffer);
            if (length < 0)
                return;
            for (int i = 0; i < length; i++) {
                int digit = buffer[i];
                if (digit < '1' || digit > '4')
                    continue;
                if (digit == '1') {
                    int row = cell / SIDE;
                    int column = cell % SIDE;
                    counts[(row / HALF) * HALF + column / HALF]++;
                }
                cell++;
            }
        }
        // The minimum is between zero and four, so one digit suffices.
        buffer[0] = (byte)('0' + cost(counts[0], counts[1], counts[2], counts[3]));
        buffer[1] = '\n';
        System.out.write(buffer, 0, 2);
    }
}
