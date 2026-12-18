import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int l = in.nextInt(), k = in.nextInt(), h = in.nextInt();
        // Each complete k-km stretch takes h hours; for r = l mod k,
        // the remaining r km take between 0 and h hours (zero if r = 0).
        int whole = l / k, slowest = whole + (l % k > 0 ? 1 : 0);
        System.out.printf("%.8f %.8f%n", (double)whole * h, (double)slowest * h);
    }
}
