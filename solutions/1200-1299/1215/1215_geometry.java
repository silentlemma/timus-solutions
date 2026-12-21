import java.util.Locale;
import java.util.Scanner;

public class Main {
    static final long THOUSANDTHS = 1000;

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
        Scanner in = new Scanner(System.in);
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
        System.out.printf(Locale.US, "%d.%03d%n", answer / THOUSANDTHS, answer % THOUSANDTHS);
    }
}
