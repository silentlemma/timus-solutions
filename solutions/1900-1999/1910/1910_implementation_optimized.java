public class Main {
    // Reused byte buffers avoid Scanner token objects and formatted output overhead.
    static final int INPUT_SIZE = 4096, OUTPUT_SIZE = 16, DECIMAL = 10;
    static final byte[] input = new byte[INPUT_SIZE], output = new byte[OUTPUT_SIZE];
    static int position, available, used;

    static int nextInt() throws java.io.IOException {
        // Keep the cursor local through each digit run, rather than calling a
        // byte-reader and updating shared fields for every character.
        int cursor = position, size = available, c;
        do {
            if (cursor == size) {
                size = System.in.read(input);
                cursor = 0;
                if (size <= 0) {
                    position = available = 0;
                    return -1;
                }
            }
            c = input[cursor++];
        } while (c <= ' ');
        int value = c - '0';
        while (true) {
            if (cursor == size) {
                size = System.in.read(input);
                cursor = 0;
                if (size <= 0) {
                    size = 0;
                    break;
                }
            }
            c = input[cursor++];
            if (c < '0' || c > '9')
                break;
            value = value * DECIMAL + (c - '0');
        }
        position = cursor;
        available = size;
        return value;
    }

    static void number(int value) {
        // The positive answer uses at most seven digits, and its middle index
        // at most three: both fit together with separators in this fixed buffer.
        int start = used;
        do {
            output[used++] = (byte)('0' + value % DECIMAL);
            value /= DECIMAL;
        } while (value != 0);
        for (int left = start, right = used - 1; left < right; left++, right--) {
            byte digit = output[left];
            output[left] = output[right];
            output[right] = digit;
        }
    }

    public static void main(String[] args) throws java.io.IOException {
        int n = nextInt();
        // the sections are not stored: only the two before the current one are kept
        int previous = nextInt();
        int last = nextInt();
        int best = 0;
        int position = 2;
        for (int middle = 2; middle < n; middle++) {
            int value = nextInt();
            int sum = previous + last + value;
            if (sum > best) {
                best = sum;
                position = middle;
            }
            previous = last;
            last = value;
        }
        number(best);
        output[used++] = ' ';
        number(position);
        output[used++] = '\n';
        System.out.write(output, 0, used);
        System.out.flush();
    }
}
