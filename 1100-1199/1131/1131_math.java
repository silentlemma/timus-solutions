import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        long n = in.nextLong(), k = in.nextLong();
        // Double the working count below min(n, k); it may overshoot n.
        // If computers remain, at most k receive a copy per later hour.
        long have = 1, hours = 0;
        while (have < n && have < k) {
            have *= 2;
            hours++;
        }
        if (have < n) {
            hours += (n - have + k - 1) / k;
        }
        System.out.println(hours);
    }
}
