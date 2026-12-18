import java.io.BufferedInputStream;
import java.math.BigDecimal;
import java.math.BigInteger;
import java.util.Locale;
import java.util.Scanner;

public class Main {
    private static final int DIMENSIONS = 3;
    private static final int COMPONENTS = 2 * DIMENSIONS;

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

    private static Root entry(BigInteger[] first, BigInteger[] second, BigInteger distanceSquared) {
        BigInteger speedSquared = BigInteger.ZERO;
        BigInteger projection = BigInteger.ZERO;
        BigInteger gap = distanceSquared.negate();
        for (int axis = 0; axis < DIMENSIONS; axis++) {
            BigInteger position = second[axis].subtract(first[axis]);
            BigInteger velocity = second[axis + DIMENSIONS].subtract(first[axis + DIMENSIONS]);
            projection = projection.add(position.multiply(velocity));
            speedSquared = speedSquared.add(velocity.multiply(velocity));
            gap = gap.add(position.multiply(position));
        }
        if (projection.signum() >= 0) {
            return null;
        }

        BigInteger projectionSquared = projection.multiply(projection);
        BigInteger discriminant = projectionSquared.subtract(speedSquared.multiply(gap));
        if (discriminant.signum() < 0) {
            return null;
        }
        // Keep the exact normalized quadratic through root comparison and final rounding.
        return new Root(speedSquared, projection, gap);
    }

    public static void main(String[] args) {
        Scanner input = new Scanner(new BufferedInputStream(System.in));
        int count = input.nextInt();
        BigDecimal distance = new BigDecimal(input.next());
        BigDecimal[][] decimal = new BigDecimal[count][COMPONENTS];
        int scale = distance.scale();
        for (BigDecimal[] object : decimal) {
            for (int axis = 0; axis < COMPONENTS; axis++) {
                object[axis] = new BigDecimal(input.next()).stripTrailingZeros();
                scale = Math.max(scale, object[axis].scale());
            }
        }

        BigInteger[][] objects = new BigInteger[count][COMPONENTS];
        for (int i = 0; i < count; i++) {
            for (int axis = 0; axis < COMPONENTS; axis++) {
                objects[i][axis] = decimal[i][axis].setScale(scale).unscaledValue();
            }
        }
        BigInteger limit = distance.setScale(scale).unscaledValue();
        BigInteger distanceSquared = limit.multiply(limit);
        Root best = null;
        int first = 0, second = 0;
        for (int i = 0; i < count; i++) {
            for (int j = i + 1; j < count; j++) {
                Root time = entry(objects[i], objects[j], distanceSquared);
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
}
