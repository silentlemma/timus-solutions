#![no_main]

use std::io;
use std::io::Write;

fn solve_entry() {
    let mut input = TokenInput::new();
    let mut read = || {
        let n = input.number() as usize;
        (0..n)
            .map(|_| (input.number(), input.number(), input.number()))
            .collect::<Vec<_>>()
    };
    let (first, second) = (read(), read());
    // Each masking interval can add at most one split.
    let mut out = Vec::with_capacity(first.len() + second.len());
    let mut j = 0;
    for &(a, b, y) in &first {
        let mut cur = a;
        // walk through [a, b) and keep what no interval of the second covers
        while cur < b {
            while j < second.len() && second[j].1 <= cur {
                j += 1;
            }
            if j < second.len() && second[j].0 <= cur {
                cur = second[j].1;
                continue;
            }
            let end = if j < second.len() {
                b.min(second[j].0)
            } else {
                b
            };
            out.push((cur, end, y));
            cur = end;
        }
    }
    let mut writer = io::BufWriter::with_capacity(OUTPUT_BUFFER_BYTES, io::stdout().lock());
    write!(writer, "{}", out.len()).unwrap();
    // Format each bounded triple into one reusable row fragment.
    let mut row = [0u8; 21];
    for (a, b, y) in out {
        let mut start = row.len();
        for v in [y, b, a] {
            let mut mag = v.unsigned_abs();
            loop {
                start -= 1;
                row[start] = b'0' + (mag % 10) as u8;
                mag /= 10;
                if mag == 0 {
                    break;
                }
            }
            if v < 0 {
                start -= 1;
                row[start] = b'-';
            }
            start -= 1;
            row[start] = b' ';
        }
        writer.write_all(&row[start..]).unwrap();
    }
    writeln!(writer).unwrap();
    writer.flush().unwrap();
}

const INPUT_BUFFER_BYTES: usize = 4096;
const OUTPUT_BUFFER_BYTES: usize = 16384;

#[cfg(windows)]
#[link(name = "msvcrt")]
extern "C" {
    #[link_name = "_read"]
    fn input_read(fd: i32, data: *mut u8, size: u32) -> i32;
}

#[cfg(not(windows))]
extern "C" {
    #[link_name = "read"]
    fn input_read(fd: i32, data: *mut u8, size: usize) -> isize;
}

struct TokenInput {
    buffer: [u8; INPUT_BUFFER_BYTES],
    position: usize,
    length: usize,
}

impl TokenInput {
    fn new() -> Self {
        Self {
            buffer: [0; INPUT_BUFFER_BYTES],
            position: 0,
            length: 0,
        }
    }

    #[inline]
    fn byte(&mut self) -> Option<u8> {
        if self.position == self.length {
            loop {
                // SAFETY: the live writable array is passed with its exact bounded length.
                let count = unsafe {
                    #[cfg(windows)]
                    {
                        input_read(0, self.buffer.as_mut_ptr(), INPUT_BUFFER_BYTES as u32)
                    }
                    #[cfg(not(windows))]
                    {
                        input_read(0, self.buffer.as_mut_ptr(), INPUT_BUFFER_BYTES)
                    }
                };
                if count > 0 {
                    self.position = 0;
                    self.length = count as usize;
                    break;
                }
                if count == 0 {
                    return None;
                }
                let error = io::Error::last_os_error();
                if error.kind() != io::ErrorKind::Interrupted {
                    panic!("stdin read failed: {error}");
                }
            }
        }
        let byte = self.buffer[self.position];
        self.position += 1;
        Some(byte)
    }
}

impl TokenInput {
    // Input bounds guarantee that each decimal token fits its destination integer.
    // Accumulate negative values directly so the minimum signed integer also fits.
    #[inline]
    fn number(&mut self) -> i16 {
        let mut byte = self.byte().unwrap();
        while byte <= b' ' {
            byte = self.byte().unwrap();
        }
        let negative = byte == b'-';
        if negative || byte == b'+' {
            byte = self.byte().unwrap();
        }
        let mut value = 0i16;
        while byte.is_ascii_digit() {
            value = value * 10 - i16::from(byte - b'0');
            byte = self.byte().unwrap_or(b' ');
        }
        if negative {
            value
        } else {
            -value
        }
    }
}

// Run the algorithm directly and flush Rust's global output before returning to C.
#[no_mangle]
pub extern "C" fn main() -> i32 {
    solve_entry();
    std::io::Write::flush(&mut std::io::stdout()).unwrap();
    0
}
