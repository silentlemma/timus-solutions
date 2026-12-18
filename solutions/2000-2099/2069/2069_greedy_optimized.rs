use std::io::{self, Read};

const INPUT_BUFFER_SIZE: usize = 32768;

fn main() {
    let mut input = io::stdin().lock();
    let mut buffer = [0u8; INPUT_BUFFER_SIZE];
    let (mut value, mut digits) = (0u32, false);
    let (mut i, mut n, mut m) = (0usize, 0usize, 0usize);
    let (mut first_v, mut last_v, mut max_v) = (0, 0, 0);
    let (mut first_h, mut last_h, mut max_h) = (0, 0, 0);

    // Keep an unfinished number across reads. End the last token at EOF.
    loop {
        let size = input.read(&mut buffer).unwrap();
        let bytes = if size == 0 {
            &b"\n"[..]
        } else {
            &buffer[..size]
        };
        for &c in bytes {
            if c.is_ascii_digit() {
                value = value * 10 + u32::from(c - b'0');
                digits = true;
            } else if digits {
                if i == 0 {
                    n = value as usize;
                } else if i == 1 {
                    m = value as usize;
                } else if i < n + 2 {
                    if i == 2 {
                        first_v = value;
                    }
                    last_v = value;
                    max_v = max_v.max(value);
                } else {
                    if i == n + 2 {
                        first_h = value;
                    }
                    last_h = value;
                    max_h = max_h.max(value);
                }
                i += 1;
                value = 0;
                digits = false;
            }
        }
        if i == n + m + 2 || size == 0 {
            break;
        }
    }
    // At a given threshold, every qualifying vertical meets every qualifying horizontal.
    // With both orientations present, a qualifying street at each endpoint suffices.
    println!(
        "{}",
        max_v
            .min(max_h)
            .min(first_v.max(first_h))
            .min(last_v.max(last_h))
    );
}
