import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        long n = new Scanner(System.in).nextLong();
        // Value v appears once on each of the n non-double tiles v-w (w != v),
        // and twice on v-v, so the total is (n + 2) * (0 + ... + n).
        System.out.println((n + 2) * n * (n + 1) / 2);
    }
}
