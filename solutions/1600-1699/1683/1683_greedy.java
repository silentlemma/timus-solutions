import java.util.Scanner;
import java.util.StringJoiner;

public class Main {
    public static void main(String[] args) {
        long n = new Scanner(System.in).nextLong();
        // A fold at x leaves max(x, length - x), at least ceil(length / 2).
        // Folding floor(length / 2) attains this bound without overhang.
        StringJoiner folds = new StringJoiner(" ");
        int count = 0;
        while (n > 1) {
            folds.add(Long.toString(n / 2));
            n -= n / 2;
            count++;
        }
        System.out.println(count);
        System.out.println(folds);
    }
}
