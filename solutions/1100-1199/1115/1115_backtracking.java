import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.List;
import java.util.Scanner;

public class Main {
    static final int RNG_MULTIPLIER = 97;
    static final int MAX_SHIP_LENGTH = 100;
    // no row is longer than all the ships together: 99 * 100
    static final int MAX_SUM = 10000, BITS = 64, WORDS = (MAX_SUM + BITS - 1) / BITS;

    static final int SEARCH_LIMIT = 256, ATTEMPTS = 128, RNG_MOD = 65536;

    static int n, m, calls;
    static boolean limited;
    static final int MIN_DIVISOR = 2;
    static int divisor, itemDivisor, capacity, remainingItems;
    static int[] contribution, suffixResidue, minimumItems, suffixItems;
    static int[] ships, rows, owner;
    static Integer[] order;

    static boolean has(long[] s, int v) { return (s[v / BITS] >>> (v % BITS) & 1) == 1; }

    // s | s << by
    static long[] shiftOr(long[] s, int by) {
        long[] out = s.clone();
        int w = by / BITS, b = by % BITS;
        for (int i = WORDS - 1; i >= w; i--) {
            long v = s[i - w] << b;
            if (b > 0 && i - w - 1 >= 0) {
                v |= s[i - w - 1] >>> (BITS - b);
            }
            out[i] |= v;
        }
        return out;
    }

    // Scaled remainders are subadditive. When totals tie, no split can afford a carry.
    static int[] score;

    static void prepareTightScores() {
        int largest = 0;
        for (int t : rows)
            largest = Math.max(largest, t);
        score = new int[largest + 1];
        boolean[] seen = new boolean[MAX_SHIP_LENGTH + 1];
        for (int d : ships) {
            if (seen[d])
                continue;
            seen[d] = true;
            for (int k = 1; k < d; ++k) {
                int used = 0, required = 0;
                for (int x : ships)
                    used += k * x % d;
                for (int t : rows)
                    required += k * t % d;
                if (used != 0 && used == required) {
                    for (int x = 0; x < score.length; ++x)
                        score[x] += k * x % d;
                }
            }
        }
    }

    // Each unfinished row needs at least its remainder in nondivisible ship length.
    static void prepareResidueBound() {
        int bestLengthSlack = n * MAX_SHIP_LENGTH + 1;
        int bestItemSlack = n + 1;
        remainingItems = 0;
        for (int d = MIN_DIVISOR; d <= MAX_SHIP_LENGTH; d++) {
            int nondivisibleLength = 0, pool = 0;
            boolean[] residues = new boolean[d];
            for (int length : ships)
                if (length % d != 0) {
                    nondivisibleLength += length;
                    pool++;
                    residues[length % d] = true;
                }
            if (pool == 0)
                continue;
            int lengthSlack = nondivisibleLength;
            for (int target : rows)
                lengthSlack -= target % d;
            if (lengthSlack < bestLengthSlack) {
                bestLengthSlack = lengthSlack;
                divisor = d;
            }
            // Unlimited reuse of present nonzero residues relaxes every real row.
            // Unit-edge BFS bounds the number of nondivisible ships it needs.
            int unreachable = MAX_SHIP_LENGTH + 1;
            int[] minimum = new int[d], queue = new int[d];
            for (int i = 0; i < d; i++)
                minimum[i] = unreachable;
            minimum[0] = 0;
            int tail = 1;
            for (int head = 0; head < tail; head++)
                for (int step = 1; step < d; step++)
                    if (residues[step]) {
                        int next = (queue[head] + step) % d;
                        if (minimum[next] == unreachable) {
                            minimum[next] = minimum[queue[head]] + 1;
                            queue[tail++] = next;
                        }
                    }
            int itemSlack = pool;
            for (int target : rows)
                itemSlack -= minimum[target % d];
            // Count and length choose their moduli independently.
            if (itemSlack < bestItemSlack ||
                (itemSlack == bestItemSlack && pool > remainingItems)) {
                bestItemSlack = itemSlack;
                itemDivisor = d;
                minimumItems = minimum;
                remainingItems = pool;
            }
        }
        contribution = new int[MAX_SHIP_LENGTH + 1];
        for (int length = 0; length <= MAX_SHIP_LENGTH; length++)
            contribution[length] = length % divisor != 0 ? length : 0;
        capacity = 0;
        for (int length : ships)
            capacity += contribution[length];
        suffixResidue = new int[m + 1];
        suffixItems = new int[m + 1];
    }

    static boolean pick(int pos, int[] free, long[][] reach, int k, int need) {
        if (limited && ++calls > SEARCH_LIMIT) {
            return false;
        }
        if (minimumItems[need % itemDivisor] + suffixItems[pos + 1] > remainingItems) {
            return false;
        }
        if (need % divisor + suffixResidue[pos + 1] > capacity) {
            return false;
        }
        if (need == 0) {
            return fill(pos + 1);
        }
        if (!has(reach[k], need)) {
            return false;
        }
        int last = -1;
        for (int j = k; j < free.length; j++) {
            int length = ships[free[j]];
            // equal ships are interchangeable: try each length once per place
            if (length == last || length > need || !has(reach[j + 1], need - length)) {
                continue;
            }
            last = length;
            if (score != null && score[length] + score[need - length] != score[need]) {
                continue;
            }
            owner[free[j]] = order[pos];
            capacity -= contribution[length];
            if (length % itemDivisor != 0)
                remainingItems--;
            if (pick(pos, free, reach, j + 1, need - length)) {
                return true;
            }
            owner[free[j]] = -1;
            capacity += contribution[length];
            if (length % itemDivisor != 0)
                remainingItems++;
            if (limited && calls > SEARCH_LIMIT) {
                return false;
            }
        }
        return false;
    }

    static boolean fill(int pos) {
        int[] free = new int[n];
        int count = 0;
        for (int i = 0; i < n; i++) {
            if (owner[i] < 0) {
                free[count++] = i;
            }
        }
        free = Arrays.copyOf(free, count);
        if (pos == m - 1) {
            // the last row takes every ship that is left
            int sum = 0;
            for (int i : free) {
                sum += ships[i];
            }
            if (sum != rows[order[pos]]) {
                return false;
            }
            for (int i : free) {
                owner[i] = order[pos];
            }
            return true;
        }
        // reach[k]: the sums that the free ships from k on can make
        long[][] reach = new long[count + 1][];
        reach[count] = new long[WORDS];
        reach[count][0] = 1;
        for (int k = count - 1; k >= 0; k--) {
            reach[k] = shiftOr(reach[k + 1], ships[free[k]]);
        }
        for (int q = pos; q < m; q++) {
            if (!has(reach[0], rows[order[q]])) {
                return false;
            }
        }
        return pick(pos, free, reach, 0, rows[order[pos]]);
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        n = in.nextInt();
        m = in.nextInt();
        Integer[] boxed = new Integer[n];
        for (int i = 0; i < n; i++) {
            boxed[i] = in.nextInt();
        }
        Arrays.sort(boxed, Collections.reverseOrder());
        ships = new int[n];
        for (int i = 0; i < n; i++) {
            ships[i] = boxed[i];
        }
        rows = new int[m];
        for (int i = 0; i < m; i++) {
            rows[i] = in.nextInt();
        }
        // try the shortest rows first as a heuristic
        order = new Integer[m];
        for (int r = 0; r < m; r++) {
            order[r] = r;
        }
        Arrays.sort(
            order,
            (a,
             b) -> rows[a] != rows[b] ? Integer.compare(rows[a], rows[b]) : Integer.compare(a, b));
        owner = new int[n];
        Arrays.fill(owner, -1);
        prepareResidueBound();
        int state = 1;
        // restart costly searches in a reproducible order; the final search is complete
        for (int attempt = 0; attempt <= ATTEMPTS; attempt++) {
            if (attempt == 1) {
                prepareTightScores();
            }
            for (int q = m - 1; q >= 0; q--)
                suffixResidue[q] = suffixResidue[q + 1] + rows[order[q]] % divisor;
            for (int q = m - 1; q >= 0; q--)
                suffixItems[q] = suffixItems[q + 1] + minimumItems[rows[order[q]] % itemDivisor];
            calls = 0;
            limited = attempt < ATTEMPTS;
            if (fill(0)) {
                break;
            }
            for (int i = m - 1; i > 0; i--) {
                state = (state * RNG_MULTIPLIER + 1) % RNG_MOD;
                int j = state % (i + 1);
                int temp = order[i];
                order[i] = order[j];
                order[j] = temp;
            }
            int[] rank = new int[(MAX_SHIP_LENGTH + 1)];
            for (int i = 0; i <= MAX_SHIP_LENGTH; i++) {
                rank[i] = i;
            }
            for (int i = MAX_SHIP_LENGTH; i > 1; i--) {
                state = (state * RNG_MULTIPLIER + 1) % RNG_MOD;
                int j = 1 + state % i;
                int temp = rank[i];
                rank[i] = rank[j];
                rank[j] = temp;
            }
            for (int i = 0; i < n; i++) {
                boxed[i] = ships[i];
            }
            Arrays.sort(boxed, (a, b) -> Integer.compare(rank[a], rank[b]));
            for (int i = 0; i < n; i++) {
                ships[i] = boxed[i];
            }
        }
        StringBuilder out = new StringBuilder();
        for (int r = 0; r < m; r++) {
            List<String> row = new ArrayList<>();
            for (int i = 0; i < n; i++) {
                if (owner[i] == r) {
                    row.add(String.valueOf(ships[i]));
                }
            }
            out.append(row.size()).append('\n').append(String.join(" ", row)).append('\n');
        }
        System.out.print(out);
    }
}
