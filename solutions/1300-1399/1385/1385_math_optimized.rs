#![no_main]

// For n >= 3, the one-digit divisors of 10^n stay 1, 2, 4, 5 and 8.
// Each extra digit scales every contribution by ten, appending one output zero.
const SIGNIFICANT_DIGITS: i64 = 3;
const LARGEST_DIGIT: i64 = 9;

#[cfg_attr(windows, link(name = "msvcrt"))]
extern "C" {
    fn getchar() -> i32;
    fn putchar(character: i32) -> i32;
}

fn read_byte() -> i32 {
    // SAFETY: getchar has no pointer arguments and reads the standard stream.
    unsafe { getchar() }
}

fn number() -> i64 {
    let mut byte = read_byte();
    while byte >= 0 && byte <= b' ' as i32 {
        byte = read_byte();
    }
    let negative = byte == b'-' as i32;
    if negative || byte == b'+' as i32 {
        byte = read_byte();
    }
    let mut value = 0i64;
    while (b'0' as i32..=b'9' as i32).contains(&byte) {
        let digit = i64::from(byte - b'0' as i32);
        // Accumulating negatives directly also accepts i64::MIN.
        value = if negative {
            value * 10 - digit
        } else {
            value * 10 + digit
        };
        byte = read_byte();
    }
    value
}

fn write_byte(byte: u8) {
    // SAFETY: putchar accepts a byte promoted to int and has no pointers.
    unsafe {
        putchar(i32::from(byte));
    }
}

fn write_number(value: i64) {
    const DIGITS: usize = 20;
    let mut remaining = value.unsigned_abs();
    if value < 0 {
        write_byte(b'-');
    }
    let mut buffer = [0u8; DIGITS];
    let mut start = buffer.len();
    loop {
        start -= 1;
        buffer[start] = b'0' + (remaining % 10) as u8;
        remaining /= 10;
        if remaining == 0 {
            break;
        }
    }
    for &digit in &buffer[start..] {
        write_byte(digit);
    }
}

#[no_mangle]
pub extern "C" fn main() -> i32 {
    let n = number();
    let mut scale = 1;
    for _ in 0..n.min(SIGNIFICANT_DIGITS) {
        scale *= 10;
    }
    let mut coefficient = 0;
    for divisor in 1..=LARGEST_DIGIT {
        if scale % divisor == 0 {
            coefficient += scale / divisor - scale / 10;
        }
    }
    write_number(coefficient);
    for _ in SIGNIFICANT_DIGITS..n {
        write_byte(b'0');
    }
    write_byte(b'\n');
    0
}
