use std::io::{self, Read, Write};

fn tile(
    board: &mut [u32],
    stride: usize,
    square: (usize, usize, usize, usize, usize),
    count: &mut u32,
) {
    let (top, left, side, hr, hc) = square;
    *count += 1;
    let label = *count;
    if side == 2 {
        // Fill only the three available cells; preserve the real or inherited hole.
        for r in top..top + 2 {
            for c in left..left + 2 {
                if r != hr || c != hc {
                    board[r * stride + c] = label;
                }
            }
        }
        return;
    }
    let half = side / 2;
    // Each square has one cell already taken by the hole or a parent tromino.
    // Reverse quadrants preserve the readable last-in-first-out numbering.
    for dr in (0..2).rev() {
        for dc in (0..2).rev() {
            let (r0, c0) = (top + dr * half, left + dc * half);
            let (r, c) = if (r0..r0 + half).contains(&hr) && (c0..c0 + half).contains(&hc) {
                (hr, hc)
            } else {
                // This quarter's cell adjacent to the middle of the square.
                let (r, c) = (top + half - 1 + dr, left + half - 1 + dc);
                board[r * stride + c] = label;
                (r, c)
            };
            tile(board, stride, (r0, c0, half, r, c), count);
        }
    }
}

fn main() {
    let mut input = String::new();
    io::stdin().read_to_string(&mut input).unwrap();
    let mut values = input
        .split_ascii_whitespace()
        .map(|word| word.parse::<usize>().unwrap());
    let (n, x, y) = (
        values.next().unwrap(),
        values.next().unwrap(),
        values.next().unwrap(),
    );
    let size = 1usize << n;
    // Labels reach 87381; u32 is required rather than a sixteen-bit cell.
    let mut board = vec![0u32; size * size];
    tile(&mut board, size, (0, 0, size, x - 1, y - 1), &mut 0);
    // Stream decimal chunks without allocating a second full-board representation.
    const OUTPUT_SIZE: usize = 16384;
    const DIGITS: usize = 5;
    let mut buffer = [0u8; OUTPUT_SIZE];
    let mut used = 0;
    let mut digits = [0u8; DIGITS];
    let mut output = io::stdout().lock();
    for (index, &cell) in board.iter().enumerate() {
        if used + DIGITS + 1 > buffer.len() {
            output.write_all(&buffer[..used]).unwrap();
            used = 0;
        }
        let mut value = cell;
        let mut start = DIGITS;
        loop {
            start -= 1;
            digits[start] = b'0' + (value % 10) as u8;
            value /= 10;
            if value == 0 {
                break;
            }
        }
        let length = DIGITS - start;
        buffer[used..used + length].copy_from_slice(&digits[start..]);
        used += length;
        buffer[used] = if (index + 1) % size == 0 { b'\n' } else { b' ' };
        used += 1;
    }
    output.write_all(&buffer[..used]).unwrap();
    output.flush().unwrap();
}
