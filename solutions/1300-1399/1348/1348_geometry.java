import java.util.Locale;
import java.util.Scanner;

public class Main {
    private static final long RADIUS_BOUND = 30000;
    private static final long SQUARED_SCALE = 40000;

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
        Scanner in = new Scanner(System.in);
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
            System.out.printf(Locale.US, "%d.%02d%n", extra / 100, extra % 100);
        }
    }
}
