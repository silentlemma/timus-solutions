import java.util.Locale;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        double h = in.nextInt();
        double t = in.nextInt();
        double v = in.nextInt();
        double x = in.nextInt();
        // For the minimum, use speed x or less and cover any deficit at v.
        // If h > t*x, speed h/t counts for all t seconds. Otherwise h/x is
        // only a supremum, approached as the speed tends to x from above.
        double least = Math.max(0, h - t * x) / (v - x);
        double most = Math.min(t, h / x);
        System.out.println(String.format(Locale.US, "%.6f %.6f", least, most));
    }
}
