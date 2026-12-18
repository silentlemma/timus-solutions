#![no_main]

#[cfg_attr(windows, link(name = "msvcrt"))]
extern "C" {
    fn getchar() -> i32;
    fn putchar(character: i32) -> i32;
}

fn read_byte() -> i32 {
    // SAFETY: getchar has no pointer arguments.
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
    const MAXIMUM: usize = 10000;
    const COUNT: usize = 10;
    // Each input is at most 10000, so the combined exponent is at most 10 * 13 = 130.
    let mut exponents = [0u8; MAXIMUM + 1];
    for _ in 0..COUNT {
        let mut value = number() as usize;
        let mut divisor = 2;
        while divisor <= value / divisor {
            while value % divisor == 0 {
                exponents[divisor] += 1;
                value /= divisor;
            }
            divisor += 1;
        }
        if value > 1 {
            exponents[value] += 1;
        }
    }
    let mut answer = 1;
    for &power in &exponents {
        answer = answer * (i64::from(power) + 1) % 10;
    }
    write_number(answer);
    write_byte(b'\n');
    0
}
