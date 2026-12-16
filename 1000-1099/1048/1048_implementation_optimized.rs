use std::io::{self, BufRead, Write};

const BASE: u8 = 10;

fn main() {
    let stdin = io::stdin();
    let mut input = stdin.lock();
    let mut header = String::new();
    input.read_line(&mut header).unwrap();
    let n: usize = header.trim().parse().unwrap();
    // Discard input immediately; the column-sum buffer becomes the output.
    let mut out = vec![b'\n'; n + 1];
    let mut column = 0;
    let mut first = None;
    while column < n {
        let block = input.fill_buf().unwrap();
        assert!(!block.is_empty());
        // Keep the first digit if a buffer boundary splits a pair.
        for &c in block {
            if c.is_ascii_digit() {
                if let Some(a) = first.take() {
                    out[column] = a + (c - b'0');
                    column += 1;
                } else {
                    first = Some(c - b'0');
                }
            }
        }
        let length = block.len();
        input.consume(length);
    }
    let mut carry = 0;
    for slot in out[..n].iter_mut().rev() {
        let value = *slot + carry;
        carry = value / BASE;
        *slot = b'0' + value % BASE;
    }
    io::stdout().write_all(&out).unwrap();
}
