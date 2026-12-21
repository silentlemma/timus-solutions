import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        long n = in.nextLong(), k = in.nextLong();
        // For K <= N, leave an s x s hole with r = N mod K and s = min(r, K - r).
        long r = n % k, s = Math.min(r, k - r);
        System.out.println(n < k ? 0 : (n * n - s * s) / k);
    }
}
