import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        double rim = in.nextInt(), book = in.nextInt();
        // With the foot x from the rim, let r = hypot(x, rim). The midpoint shifts left
        // by x * (book / (2*r) - 1), maximal at r^3 = book * rim^2 / 2 if book > 2 * rim.
        // Otherwise the maximum shift is zero at x = 0.
        double r = Math.cbrt(book * rim * rim / 2);
        double shift = 0;
        if (r > rim) {
            double x = Math.sqrt(r * r - rim * rim);
            shift = x * (book / (2 * r) - 1);
        }
        System.out.printf(java.util.Locale.US, "%.6f%n", shift);
    }
}
