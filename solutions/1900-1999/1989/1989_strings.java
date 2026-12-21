public class Main {
    static final int BUFFER = 1 << 16; // bytes read from the input at a time
    private static final int MODULUS = 1000000007;
    private static final int BASE = 131;
    private static final class Reader {
        private final byte[] buffer = new byte[BUFFER];
        private int position;
        private int length;

        private int next() throws Exception {
            if (position == length) {
                length = System.in.read(buffer);
                position = 0;
                if (length < 0)
                    return -1;
            }
            return buffer[position++];
        }

        String token() throws Exception {
            StringBuilder result = new StringBuilder();
            int value;
            do {
                value = next();
            } while (value >= 0 && value <= 32);
            while (value > 32) {
                result.append((char)value);
                value = next();
            }
            return result.toString();
        }

        int first() throws Exception {
            int value;
            do {
                value = next();
            } while (value >= 0 && value <= 32);
            int result = value;
            while (value > 32)
                value = next();
            return result;
        }

        int number() throws Exception {
            int value;
            do {
                value = next();
            } while (value >= 0 && value <= 32);
            int result = 0;
            while (value > 32) {
                result = 10 * result + value - '0';
                value = next();
            }
            return result;
        }
    }

    private static final class Field {
        final int modulus;
        final int[] powers, forward, backward;
        Field(byte[] word, int prime, int base) {
            modulus = prime;
            int size = word.length;
            powers = new int[size];
            forward = new int[size + 1];
            backward = new int[size + 1];
            powers[0] = 1;
            for (int i = 1; i < size; ++i)
                powers[i] = (int)((long)powers[i - 1] * base % prime);
            for (int i = 1; i <= size; ++i) {
                forward[i] = (int)((long)word[i - 1] * powers[i - 1] % prime);
                backward[i] = (int)((long)word[i - 1] * powers[size - i] % prime);
            }
            for (int i = 1; i <= size; ++i) {
                int parent = i + (i & -i);
                if (parent <= size) {
                    forward[parent] = add(forward[parent], forward[i]);
                    backward[parent] = add(backward[parent], backward[i]);
                }
            }
        }
        int add(int a, int b) {
            int sum = a + b;
            return sum >= modulus ? sum - modulus : sum;
        }
        void change(int position, int delta) {
            int first = (int)((long)delta * powers[position] % modulus);
            int second = (int)((long)delta * powers[powers.length - 1 - position] % modulus);
            if (first < 0)
                first += modulus;
            if (second < 0)
                second += modulus;
            for (int i = position + 1; i < forward.length; i += i & -i) {
                forward[i] = add(forward[i], first);
                backward[i] = add(backward[i], second);
            }
        }
        long prefix(int[] tree, int end) {
            long sum = 0;
            for (int i = end; i > 0; i -= i & -i)
                sum += tree[i];
            return sum;
        }
        boolean matches(int left, int end) {
            long first = (prefix(forward, end) - prefix(forward, left)) % modulus;
            long second = (prefix(backward, end) - prefix(backward, left)) % modulus;
            if (first < 0)
                first += modulus;
            if (second < 0)
                second += modulus;
            return first * powers[powers.length - end] % modulus == second * powers[left] % modulus;
        }
    }
    public static void main(String[] args) throws Exception {
        Reader input = new Reader();
        byte[] word = input.token().getBytes("US-ASCII");
        Field field = new Field(word, MODULUS, BASE);
        int[] counts = new int[256];
        int kinds = 0;
        for (byte value : word)
            if (counts[value]++ == 0)
                ++kinds;
        int from = 0, to = 0, mismatches = 0;
        StringBuilder answer = new StringBuilder();
        int operations = input.number();
        for (int step = 0; step < operations; ++step) {
            int operation = input.first();
            int left = input.number() - 1;
            if (operation == 'c') {
                byte value = (byte)input.first();
                byte old = word[left];
                if (old == value)
                    continue;
                // One edit affects at most one mirrored pair in the saved interval.
                if (from <= left && left < to) {
                    int mirror = from + to - 1 - left;
                    if (mirror != left) {
                        if (word[mirror] != old)
                            --mismatches;
                        if (word[mirror] != value)
                            ++mismatches;
                    }
                }
                if (--counts[old] == 0)
                    --kinds;
                if (counts[value]++ == 0)
                    ++kinds;
                word[left] = value;
                field.change(left, value - old);
            } else {
                int end = input.number();
                boolean equal;
                if (kinds == 1 || (mismatches == 0 && left >= from && left + end == from + to)) {
                    // Removing matching outer pairs preserves a palindrome.
                    equal = true;
                } else if (left == from && end == to) {
                    equal = false;
                } else {
                    // The Fenwick sums only reject. Confirm each remaining pair directly.
                    equal = word[left] == word[end - 1] && field.matches(left, end);
                    for (int i = left + 1, j = end - 2; equal && i < j; ++i, --j)
                        equal = word[i] == word[j];
                    if (equal) {
                        from = left;
                        to = end;
                        mismatches = 0;
                    }
                }
                answer.append(equal ? "Yes\n" : "No\n");
            }
        }
        System.out.print(answer);
    }
}
