import java.io.BufferedInputStream;
import java.io.IOException;
import java.math.BigDecimal;
import java.math.BigInteger;
import java.util.Locale;

public class Main {
    private static final int DIMENSIONS = 3;
    private static final int COMPONENTS = 2 * DIMENSIONS;
    private static final double ROUNDING_MARGIN = 64.0 * Math.ulp(1.0);
    // Underflow must not make a rejection error allowance vanish.
    private static final double UNDERFLOW_MARGIN = 1e-280;

    private static final int MILLISECONDS = 1000;

    private static final class Root {
        final BigInteger a, b, c;

        Root(BigInteger a, BigInteger b, BigInteger c) {
            this.a = a;
            this.b = b;
            this.c = c;
        }
    }

    private static int compareRational(Root root, BigInteger numerator, BigInteger denominator) {
        if (numerator.signum() < 0) {
            return 1;
        }
        BigInteger vertex = root.a.multiply(numerator).add(root.b.multiply(denominator));
        if (vertex.signum() >= 0) {
            return vertex.signum() == 0 && root.b.multiply(root.b).equals(root.a.multiply(root.c))
                ? 0
                : -1;
        }
        return root.a.multiply(numerator)
            .add(root.b.shiftLeft(1).multiply(denominator))
            .multiply(numerator)
            .add(root.c.multiply(denominator.multiply(denominator)))
            .signum();
    }

    private static int compareRoots(Root left, Root right) {
        if (compareRational(right, left.b.negate(), left.a) > 0) {
            return -1;
        }
        BigInteger slope = left.b.multiply(right.a).subtract(left.a.multiply(right.b)).shiftLeft(1);
        BigInteger intercept = left.c.multiply(right.a).subtract(left.a.multiply(right.c));
        if (slope.signum() == 0) {
            return intercept.signum();
        }
        return slope.signum() > 0 ? compareRational(right, intercept.negate(), slope)
                                  : -compareRational(right, intercept, slope.negate());
    }

    private static BigInteger integerSqrt(BigInteger value) {
        if (value.signum() == 0) {
            return BigInteger.ZERO;
        }
        BigInteger root = BigInteger.ONE.shiftLeft((value.bitLength() + 1) / 2);
        while (true) {
            BigInteger next = root.add(value.divide(root)).shiftRight(1);
            if (next.compareTo(root) >= 0) {
                return root;
            }
            root = next;
        }
    }

    private static String timeText(Root root) {
        BigInteger scale = BigInteger.valueOf(2 * MILLISECONDS);
        BigInteger disc = root.b.multiply(root.b).subtract(root.a.multiply(root.c));
        BigInteger radical = integerSqrt(disc.multiply(scale.multiply(scale)));
        BigInteger ticks = root.b.negate().multiply(scale).subtract(radical).divide(root.a);
        if (compareRational(root, ticks, scale) < 0) {
            ticks = ticks.subtract(BigInteger.ONE);
        }
        // Exact half-up rounding does not convert the final time to floating point.
        ticks = ticks.add(BigInteger.ONE).shiftRight(1);
        BigInteger[] parts = ticks.divideAndRemainder(BigInteger.valueOf(MILLISECONDS));
        String fraction = parts[1].toString();
        while (fraction.length() < 3) {
            fraction = "0" + fraction;
        }
        return parts[0].toString() + "." + fraction;
    }

    private static final class Input {
        private final BufferedInputStream stream = new BufferedInputStream(System.in);

        String next() throws IOException {
            int c;
            do {
                c = stream.read();
            } while (c >= 0 && c <= ' ');
            StringBuilder token = new StringBuilder();
            while (c > ' ') {
                token.append((char)c);
                c = stream.read();
            }
            return token.toString();
        }
    }

    private static Root exactEntry(BigDecimal[] left, BigDecimal[] right, BigDecimal threshold) {
        BigDecimal speed = BigDecimal.ZERO;
        BigDecimal projection = BigDecimal.ZERO;
        BigDecimal gap = threshold.negate();
        for (int axis = 0; axis < DIMENSIONS; axis++) {
            BigDecimal p = right[axis].subtract(left[axis]);
            BigDecimal v = right[axis + DIMENSIONS].subtract(left[axis + DIMENSIONS]);
            speed = speed.add(v.multiply(v));
            projection = projection.add(p.multiply(v));
            gap = gap.add(p.multiply(p));
        }
        if (projection.signum() >= 0) {
            return null;
        }
        BigDecimal discriminant = projection.multiply(projection).subtract(speed.multiply(gap));
        if (discriminant.signum() < 0) {
            return null;
        }
        int scale = Math.max(speed.scale(), Math.max(projection.scale(), gap.scale()));
        return new Root(speed.setScale(scale).unscaledValue(),
                        projection.setScale(scale).unscaledValue(),
                        gap.setScale(scale).unscaledValue());
    }

    public static void main(String[] args) throws IOException {
        Input input = new Input();
        String count = input.next();
        if (count.isEmpty()) {
            return;
        }
        int n = Integer.parseInt(count);
        BigDecimal distance = new BigDecimal(input.next());
        BigDecimal exactThreshold = distance.multiply(distance);
        double threshold = exactThreshold.doubleValue();
        double[][] objects = new double[n][COMPONENTS];
        BigDecimal[][] exactObjects = new BigDecimal[n][COMPONENTS];
        for (int i = 0; i < n; i++) {
            for (int k = 0; k < COMPONENTS; k++) {
                exactObjects[i][k] = new BigDecimal(input.next());
                objects[i][k] = exactObjects[i][k].doubleValue();
            }
        }

        Root best = null;
        int first = 0;
        int second = 0;
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                double[] p = objects[i];
                double[] q = objects[j];
                double speed = 0;
                double projection = 0;
                double gap = -threshold;
                double positionScale = 0;
                double velocityScale = 0;
                for (int axis = 0; axis < DIMENSIONS; axis++) {
                    double x = q[axis] - p[axis];
                    double v = q[axis + DIMENSIONS] - p[axis + DIMENSIONS];
                    speed += v * v;
                    projection += x * v;
                    gap += x * x;
                    positionScale += Math.abs(p[axis]) + Math.abs(q[axis]);
                    velocityScale +=
                        Math.abs(p[axis + DIMENSIONS]) + Math.abs(q[axis + DIMENSIONS]);
                }

                double xError = ROUNDING_MARGIN * positionScale;
                double vError = ROUNDING_MARGIN * velocityScale;
                if (speed == 0 && sameVelocity(exactObjects[i], exactObjects[j])) {
                    continue;
                }
                double xLength = Math.sqrt(Math.max(0, gap + threshold));
                double vLength = Math.sqrt(speed);
                double dotError = xError * (vLength + vError) + vError * xLength + UNDERFLOW_MARGIN;
                if (projection > dotError) {
                    continue;
                }
                double gapError = xError * (2 * xLength + xError) + ROUNDING_MARGIN * threshold +
                                  UNDERFLOW_MARGIN;
                double speedError = vError * (2 * vLength + vError);
                double discriminant = projection * projection - speed * gap;
                double discError = dotError * (2 * Math.abs(projection) + dotError) +
                                   speedError * Math.abs(gap) + (speed + speedError) * gapError +
                                   UNDERFLOW_MARGIN;
                if (discriminant < -discError && gap > gapError && projection < -dotError) {
                    continue;
                }
                Root time = exactEntry(exactObjects[i], exactObjects[j], exactThreshold);
                if (time != null && (best == null || compareRoots(time, best) < 0)) {
                    best = time;
                    first = i + 1;
                    second = j + 1;
                }
            }
        }
        if (first == 0) {
            System.out.println("OK");
        } else {
            System.out.printf(Locale.US, "ALARM!%n%s %d %d%n", timeText(best), first, second);
        }
    }

    private static boolean sameVelocity(BigDecimal[] left, BigDecimal[] right) {
        for (int axis = DIMENSIONS; axis < COMPONENTS; axis++) {
            if (left[axis].compareTo(right[axis]) != 0) {
                return false;
            }
        }
        return true;
    }
}
