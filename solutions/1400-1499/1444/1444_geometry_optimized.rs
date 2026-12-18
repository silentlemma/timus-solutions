#![no_main]

const U64_DECIMAL_DIGITS: usize = 20;

const MAX_COORD: i64 = 1000;
const MAX_DENOMINATOR: u64 = (4 * MAX_COORD) as u64;
const SCALE: u64 = MAX_DENOMINATOR * MAX_DENOMINATOR;
const HALF_TURN: u64 = 2 * SCALE;
const FULL_TURN: u64 = 4 * SCALE;
const DISTANCE_BITS: u32 = 12;
const ID_BITS: u32 = 15;
const KEY_SHIFT: u32 = DISTANCE_BITS + ID_BITS;
const ID_MASK: u64 = (1 << ID_BITS) - 1;

fn solve_entry() {
    let mut tokens = NativeNumbers::new();
    let n = tokens.next().unwrap() as usize;
    let ox = tokens.next().unwrap();
    let oy = tokens.next().unwrap();
    let mut keys = Vec::with_capacity(n - 1);
    for identity in 2..=n {
        let dx = tokens.next().unwrap() - ox;
        let dy = tokens.next().unwrap() - oy;
        let distance = (dx.abs() + dy.abs()) as u64;
        // The two half-turn formulas increase with angle. Denominators are at
        // most 4000, so distinct values differ by at least 1/4000^2. Scaling
        // by 4000^2 before flooring preserves the order of distinct rays.
        let rank = if dy > 0 || (dy == 0 && dx > 0) {
            (distance as i64 - dx) as u64 * SCALE / distance
        } else {
            HALF_TURN + (distance as i64 + dx) as u64 * SCALE / distance
        };
        keys.push((rank << KEY_SHIFT) | (distance << ID_BITS) | identity as u64);
    }
    // Sort by angle around the first pumpkin, nearer first on the same ray.
    keys.sort_unstable();
    // Cut after a gap of at least half a turn so each step stays in its own wedge.
    let mut start = 0;
    let mut previous = keys[keys.len() - 1] >> KEY_SHIFT;
    for (i, &key) in keys.iter().enumerate() {
        let current = key >> KEY_SHIFT;
        let gap = if current >= previous {
            current - previous
        } else {
            current + FULL_TURN - previous
        };
        if gap >= HALF_TURN {
            start = i;
        }
        previous = current;
    }
    let mut out = NativeOutput::new();
    out.unsigned(n as u64);
    out.bytes(b"\n1\n");
    for &key in keys[start..].iter().chain(keys[..start].iter()) {
        out.unsigned(key & ID_MASK);
        out.bytes(b"\n");
    }
    out.flush();
}

// Return after all native output writes have completed.
#[no_mangle]
pub extern "C" fn main() -> i32 {
    native_setup();
    solve_entry();
    0
}

const NATIVE_INPUT_BYTES: usize = 4096;

#[cfg(windows)]
#[link(name = "msvcrt")]
extern "C" {
    #[link_name = "_read"]
    fn native_read(fd: i32, data: *mut u8, size: u32) -> i32;
    #[link_name = "_write"]
    fn native_write(fd: i32, data: *const u8, size: u32) -> i32;
    fn _setmode(fd: i32, mode: i32) -> i32;
}

#[cfg(not(windows))]
extern "C" {
    #[link_name = "read"]
    fn native_read(fd: i32, data: *mut u8, size: usize) -> isize;
    #[link_name = "write"]
    fn native_write(fd: i32, data: *const u8, size: usize) -> isize;
}

fn native_setup() {
    #[cfg(windows)]
    {
        const BINARY_MODE: i32 = 0x8000;
        // SAFETY: descriptors zero/one are the inherited standard streams.
        unsafe {
            assert!(_setmode(0, BINARY_MODE) != -1);
            assert!(_setmode(1, BINARY_MODE) != -1);
        }
    }
}

fn native_write_all(mut data: &[u8]) {
    while !data.is_empty() {
        // SAFETY: the live readable slice is bounded by the documented output size.
        let count = unsafe {
            #[cfg(windows)]
            {
                native_write(1, data.as_ptr(), data.len() as u32)
            }
            #[cfg(not(windows))]
            {
                native_write(1, data.as_ptr(), data.len())
            }
        };
        if count < 0 {
            #[cfg(not(windows))]
            if std::io::Error::last_os_error().kind() == std::io::ErrorKind::Interrupted {
                continue;
            }
            panic!("output write failed");
        }
        assert!(count > 0);
        data = &data[count as usize..];
    }
}

struct NativeNumbers {
    data: [u8; NATIVE_INPUT_BYTES],
    position: usize,
    length: usize,
}

impl NativeNumbers {
    fn new() -> Self {
        Self {
            data: [0; NATIVE_INPUT_BYTES],
            position: 0,
            length: 0,
        }
    }

    fn refill(&mut self) -> bool {
        loop {
            // SAFETY: the live writable array is passed with its exact bounded length.
            let count = unsafe {
                #[cfg(windows)]
                {
                    native_read(0, self.data.as_mut_ptr(), self.data.len() as u32)
                }
                #[cfg(not(windows))]
                {
                    native_read(0, self.data.as_mut_ptr(), self.data.len())
                }
            };
            if count < 0 {
                #[cfg(not(windows))]
                if std::io::Error::last_os_error().kind() == std::io::ErrorKind::Interrupted {
                    continue;
                }
                panic!("input read failed");
            }
            self.position = 0;
            self.length = count as usize;
            return count != 0;
        }
    }

    #[inline]
    fn byte(&mut self) -> Option<u8> {
        if self.position == self.length && !self.refill() {
            return None;
        }
        let byte = self.data[self.position];
        self.position += 1;
        Some(byte)
    }
}

impl Iterator for NativeNumbers {
    type Item = i64;

    // Input bounds guarantee that each decimal token fits its destination integer.
    // Accumulate negative values directly so the minimum signed integer also fits.
    #[inline]
    fn next(&mut self) -> Option<i64> {
        let mut byte = self.byte()?;
        while byte.is_ascii_whitespace() {
            byte = self.byte()?;
        }
        let negative = byte == b'-';
        if negative || byte == b'+' {
            byte = self.byte().expect("incomplete integer");
        }
        assert!(byte.is_ascii_digit());
        let mut value = 0_i64;
        loop {
            let digit = i64::from(byte - b'0');
            value = if negative {
                value * 10 - digit
            } else {
                value * 10 + digit
            };
            match self.byte() {
                Some(next) if next.is_ascii_digit() => byte = next,
                Some(next) => {
                    assert!(next.is_ascii_whitespace());
                    break;
                }
                None => break,
            }
        }
        Some(value)
    }
}

const NATIVE_OUTPUT_BYTES: usize = 8192;

struct NativeOutput {
    data: [u8; NATIVE_OUTPUT_BYTES],
    size: usize,
}
impl NativeOutput {
    fn new() -> Self {
        Self {
            data: [0; NATIVE_OUTPUT_BYTES],
            size: 0,
        }
    }
    fn flush(&mut self) {
        native_write_all(&self.data[..self.size]);
        self.size = 0;
    }
    fn bytes(&mut self, mut text: &[u8]) {
        while !text.is_empty() {
            let count = (self.data.len() - self.size).min(text.len());
            self.data[self.size..self.size + count].copy_from_slice(&text[..count]);
            self.size += count;
            text = &text[count..];
            if self.size == self.data.len() {
                self.flush();
            }
        }
    }
    fn unsigned(&mut self, mut value: u64) {
        let mut digits = [0_u8; U64_DECIMAL_DIGITS];
        let mut first = digits.len();
        loop {
            first -= 1;
            digits[first] = b'0' + (value % 10) as u8;
            value /= 10;
            if value == 0 {
                break;
            }
        }
        self.bytes(&digits[first..]);
    }
}
