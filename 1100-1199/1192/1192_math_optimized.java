import java.math.BigInteger;

public class Main {
    static final int INITIAL_DIGITS = 32;
    static final int MINIMUM_DIGITS = 3, TAYLOR_ODD_START = 3;
    static final int DECIMAL = 10, GRAVITY = 10, CENTS = 100;
    // The statement fixes pi as this numerator divided by 10^10.
    static final BigInteger PI_NUMERATOR = new BigInteger("31415926535");
    static final BigInteger ANGLE_DENOMINATOR = new BigInteger("900000000000");
    static final BigInteger TWO = BigInteger.valueOf(2);

    static BigInteger ceilDivide(BigInteger numerator, BigInteger denominator) {
        BigInteger[] qr = numerator.divideAndRemainder(denominator);
        return qr[1].signum() == 0 ? qr[0] : qr[0].add(BigInteger.ONE);
    }

    static BigInteger[] retentionBounds(String token, int digits, BigInteger scale) {
        if (token.startsWith("+"))
            token = token.substring(1);
        int exponentAt = Math.max(token.indexOf('e'), token.indexOf('E'));
        String coefficient = exponentAt < 0 ? token : token.substring(0, exponentAt);
        int exponent = 0;
        if (exponentAt >= 0) {
            String text = token.substring(exponentAt + 1);
            boolean negative = text.startsWith("-");
            int at = text.startsWith("+") || negative ? 1 : 0;
            int limit = token.length() + digits + DECIMAL;
            for (; at < text.length(); at++) {
                int value = text.charAt(at) - '0';
                exponent =
                    exponent > (limit - value) / DECIMAL ? limit : exponent * DECIMAL + value;
            }
            if (negative)
                exponent = -exponent;
        }
        int point = coefficient.indexOf('.');
        int integerDigits = point < 0 ? coefficient.length() : point;
        String raw = coefficient.replace(".", "");
        int first = 0;
        while (first < raw.length() && raw.charAt(first) == '0')
            first++;
        String significant = raw.substring(first);
        int power = integerDigits - first - 1 + exponent;
        if (power >= digits + 2) {
            // K >= 100*scale puts the extra scale/(K-1) strictly below one.
            return new BigInteger[] {scale, scale.add(BigInteger.ONE)};
        }
        BigInteger numerator = new BigInteger(significant);
        int shift = power - significant.length() + 1;
        BigInteger denominator = BigInteger.ONE;
        if (shift >= 0)
            numerator = numerator.multiply(BigInteger.TEN.pow(shift));
        else
            denominator = BigInteger.TEN.pow(-shift);
        BigInteger loss = numerator.subtract(denominator);
        if (loss.signum() <= 0)
            throw new IllegalArgumentException("K must exceed one");
        BigInteger scaled = scale.multiply(numerator);
        return new BigInteger[] {scaled.divide(loss), ceilDivide(scaled, loss)};
    }

    static BigInteger[] sineBounds(int angle, BigInteger scale) {
        BigInteger numerator = PI_NUMERATOR.multiply(BigInteger.valueOf(angle));
        BigInteger scaled = scale.multiply(numerator);
        BigInteger termLow = scaled.divide(ANGLE_DENOMINATOR);
        BigInteger termHigh = ceilDivide(scaled, ANGLE_DENOMINATOR);
        BigInteger positiveLow = BigInteger.ZERO, positiveHigh = BigInteger.ZERO;
        BigInteger negativeLow = BigInteger.ZERO, negativeHigh = BigInteger.ZERO;
        numerator = numerator.multiply(numerator);
        BigInteger denominator = ANGLE_DENOMINATOR.multiply(ANGLE_DENOMINATOR);
        int index = 0;
        while (true) {
            if ((index & 1) == 0) {
                positiveLow = positiveLow.add(termLow);
                positiveHigh = positiveHigh.add(termHigh);
            } else {
                negativeLow = negativeLow.add(termLow);
                negativeHigh = negativeHigh.add(termHigh);
            }
            BigInteger divisor = denominator.multiply(BigInteger.valueOf(2L * index + 2))
                                     .multiply(BigInteger.valueOf(2L * index + TAYLOR_ODD_START));
            termLow = termLow.multiply(numerator).divide(divisor);
            termHigh = ceilDivide(termHigh.multiply(numerator), divisor);
            if (index >= 1 && termHigh.compareTo(BigInteger.ONE) <= 0)
                break;
            index++;
        }
        // The loop stops with decreasing terms and the next upper term at most one unit.
        // The remaining alternating tail is therefore bounded by one scaled unit.
        BigInteger low =
            positiveLow.subtract(negativeHigh).subtract(BigInteger.ONE).max(BigInteger.ZERO);
        BigInteger high = positiveHigh.subtract(negativeLow).add(BigInteger.ONE);
        return new BigInteger[] {low, high};
    }

    // One flight covers v^2 sin(2a) / g; every bounce keeps the angle and
    // divides v^2 by K, so flights form a geometric series with ratio 1/K.
    static String distance(int speed, int angle, String retention) {
        if (speed == 0 || angle == 0)
            return "0.00";
        int digits = INITIAL_DIGITS;
        while (true) {
            BigInteger scale = BigInteger.TEN.pow(digits);
            BigInteger[] sine = sineBounds(angle, scale);
            BigInteger[] factor = retentionBounds(retention, digits, scale);
            BigInteger denominator = scale.multiply(scale);
            BigInteger multiplier = BigInteger.valueOf((long)speed * speed * (CENTS / GRAVITY));
            BigInteger low = sine[0]
                                 .multiply(factor[0])
                                 .multiply(multiplier)
                                 .multiply(TWO)
                                 .add(denominator)
                                 .divide(denominator.multiply(TWO));
            BigInteger high = sine[1]
                                  .multiply(factor[1])
                                  .multiply(multiplier)
                                  .multiply(TWO)
                                  .add(denominator)
                                  .divide(denominator.multiply(TWO));
            if (low.equals(high)) {
                String text = low.toString();
                while (text.length() < MINIMUM_DIGITS)
                    text = "0" + text;
                return text.substring(0, text.length() - 2) + "." +
                    text.substring(text.length() - 2);
            }
            digits = Math.multiplyExact(digits, 2);
        }
    }
    // Preserve K as decimal digits so tiny losses survive input conversion.
    private static String nextToken() throws java.io.IOException {
        StringBuilder token = new StringBuilder();
        int c;
        do {
            c = System.in.read();
        } while (c <= ' ' && c != -1);
        while (c > ' ') {
            token.append((char)c);
            c = System.in.read();
        }
        return token.toString();
    }

    public static void main(String[] args) throws java.io.IOException {
        int speed = Integer.parseInt(nextToken()), angle = Integer.parseInt(nextToken());
        System.out.println(distance(speed, angle, nextToken()));
    }
}
