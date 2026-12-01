public class Main {
    public static void main(String[] args) throws java.io.IOException {
        // the number is parsed byte by byte from System.in, which needs much less
        // memory than Scanner
        int c;
        do {
            c = System.in.read();
        } while (c >= 0 && c <= ' ');
        long n = 0;
        while (c >= '0' && c <= '9') {
            n = n * 10 + c - '0';
            c = System.in.read();
        }
        // Value v appears once on each of the n non-double tiles v-w (w != v),
        // and twice on v-v, so the total is (n + 2) * (0 + ... + n).
        System.out.println((n + 2) * n * (n + 1) / 2);
    }
}
