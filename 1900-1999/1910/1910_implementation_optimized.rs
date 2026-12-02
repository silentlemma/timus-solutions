#![no_main]

use std::io::{self, Read, Write};

struct Input<'a> {
    data: &'a [u8],
    position: usize,
}

impl<'a> Input<'a> {
    fn word(&mut self) -> &'a [u8] {
        while self.position < self.data.len() && self.data[self.position].is_ascii_whitespace() {
            self.position += 1;
        }
        let start = self.position;
        while self.position < self.data.len() && !self.data[self.position].is_ascii_whitespace() {
            self.position += 1;
        }
        &self.data[start..self.position]
    }

    fn number(&mut self) -> u64 {
        self.word()
            .iter()
            .fold(0, |value, &digit| value * 10 + u64::from(digit - b'0'))
    }
}

// A signed i64 needs at most 20 characters plus a separator.
// This call site emits at most two values, which fit in the 64-byte buffer.
fn emit(values: &[i64]) {
    const OUTPUT_CAPACITY: usize = 64;
    let mut buffer = [0_u8; OUTPUT_CAPACITY];
    let mut position = buffer.len();
    for (index, &value) in values.iter().enumerate().rev() {
        position -= 1;
        buffer[position] = if index + 1 == values.len() {
            b'\n'
        } else {
            b' '
        };
        let mut digits = value.unsigned_abs();
        loop {
            position -= 1;
            buffer[position] = b'0' + (digits % 10) as u8;
            digits /= 10;
            if digits == 0 {
                break;
            }
        }
        if value < 0 {
            position -= 1;
            buffer[position] = b'-';
        }
    }
    io::stdout().lock().write_all(&buffer[position..]).unwrap();
}

fn solve_entry() {
    let mut data = Vec::new();
    io::stdin().read_to_end(&mut data).unwrap();
    let mut input = Input {
        data: &data,
        position: 0,
    };
    let n = input.number() as usize;
    let mut left = input.number() as i64;
    let mut center = input.number() as i64;
    // try every section as the middle of the three
    let (mut best, mut middle) = (0, 0);
    for right in 2..n {
        let value = input.number() as i64;
        let sum = left + center + value;
        if sum > best {
            best = sum;
            middle = right as i64;
        }
        left = center;
        center = value;
    }
    emit(&[best, middle]);
}

// Run the algorithm directly and flush Rust's global output before returning to C.
#[no_mangle]
pub extern "C" fn main() -> i32 {
    solve_entry();
    std::io::Write::flush(&mut std::io::stdout()).unwrap();
    0
}
