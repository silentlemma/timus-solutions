public class Main {
    static final int SIDE = 4, CELLS = SIDE * SIDE, INPUT_SIZE = 64;

    static byte[] decode(int mask, byte[] sheet) {
        byte[] answer = new byte[CELLS + 1];
        int length = 0;
        for (int turn = 0; turn < SIDE; turn++) {
            int rotated = 0;
            // Bit 4*r+c is a hole; scanning cells visits them in reading order.
            for (int cell = 0; cell < CELLS; cell++) {
                if ((mask & (1 << cell)) != 0) {
                    answer[length++] = sheet[cell];
                    // Rotate (r,c) to (c,3-r) while rebuilding the clockwise mask.
                    rotated |= 1 << (SIDE * (cell % SIDE) + SIDE - 1 - cell / SIDE);
                }
            }
            mask = rotated;
        }
        answer[length] = '\n';
        return answer;
    }

    public static void main(String[] args) throws java.io.IOException {
        byte[] input = new byte[INPUT_SIZE], sheet = new byte[CELLS];
        int mask = 0, characters = 0;
        while (characters < 2 * CELLS) {
            int size = System.in.read(input);
            if (size < 0)
                return;
            for (int at = 0; at < size && characters < 2 * CELLS; at++) {
                int c = input[at];
                if (c <= ' ')
                    continue;
                if (characters < CELLS) {
                    if (c == 'X')
                        mask |= 1 << characters;
                } else {
                    sheet[characters - CELLS] = (byte)c;
                }
                characters++;
            }
        }
        System.out.write(decode(mask, sheet));
        System.out.flush();
    }
}
