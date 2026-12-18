import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
        StreamTokenizer st = new StreamTokenizer(in);
        st.nextToken();
        int n = (int)st.nval, largest = 0;
        Map<String, Integer> count = new HashMap<>();
        for (int i = 0; i < 1 << n; i++) {
            st.nextToken(); // the name
            st.nextToken();
            int c = count.merge(st.sval, 1, Integer::sum);
            largest = Math.max(largest, c);
        }
        // Let k = ceil(log2 c) for the largest prefecture; at least k rounds are unsafe.
        // Deal prefecture-sorted wrestlers into 2^k equal bracket blocks.
        // Each block has distinct prefectures, so its first n-k rounds are safe.
        int unsafe = 0;
        while (1 << unsafe < largest)
            unsafe++;
        System.out.println(n - unsafe);
    }
}
