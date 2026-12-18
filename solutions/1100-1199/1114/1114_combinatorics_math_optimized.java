public class Main {
    // The entire input consists of three small integers. Read their ASCII
    // digits directly to avoid building a character reader and tokenizer.
    static int nextInt() throws java.io.IOException {
        int c;
        do {
            c = System.in.read();
        } while (c >= 0 && c <= ' ');
        int value = 0;
        while (c >= '0' && c <= '9') {
            value = value * 10 + c - '0';
            c = System.in.read();
        }
        return value;
    }

    static long ways(int boxes, int balls) {
        long result = 1;
        for (int count = 1; count <= balls; count++)
            result = result * (boxes + count) / count;
        return result;
    }

    public static void main(String[] args) throws Exception {
        int boxes = nextInt(), red = nextInt(), blue = nextInt();
        // Each coefficient fits in 32 unsigned bits, and its pre-division
        // intermediate fits signed 64 bits. The product fits unsigned 64 bits.
        long result = ways(boxes, red) * ways(boxes, blue);
        System.out.println(Long.toUnsignedString(result));
    }
}
