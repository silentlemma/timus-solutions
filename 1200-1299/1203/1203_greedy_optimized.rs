use std::io::{self, Read};

const TIME: usize = 30000;
const BUFFER_SIZE: usize = 16384;

struct Input<R> {
    reader: R,
    bytes: [u8; BUFFER_SIZE],
    position: usize,
    length: usize,
}

impl<R: Read> Input<R> {
    #[inline]
    fn byte(&mut self) -> u8 {
        if self.position == self.length {
            self.length = self.reader.read(&mut self.bytes).unwrap();
            self.position = 0;
            if self.length == 0 {
                return 0;
            }
        }
        let value = self.bytes[self.position];
        self.position += 1;
        value
    }

    #[inline]
    fn number(&mut self) -> usize {
        let mut byte = self.byte();
        while byte != 0 && byte <= b' ' {
            byte = self.byte();
        }
        let mut value = 0;
        while byte.is_ascii_digit() {
            value = value * 10 + usize::from(byte - b'0');
            byte = self.byte();
        }
        value
    }
}

fn main() {
    let stdin = io::stdin();
    // Parse directly from a bounded block, without retaining all input text or tokens.
    let mut input = Input {
        reader: stdin.lock(),
        bytes: [0; BUFFER_SIZE],
        position: 0,
        length: 0,
    };
    let n = input.number();
    // Times <=30000 fit u16; latest end buckets preserve the earliest-finish greedy.
    let mut latest = vec![0_u16; TIME + 1];
    for _ in 0..n {
        let start = input.number() as u16;
        let end = input.number();
        latest[end] = latest[end].max(start);
    }
    let (mut count, mut last) = (0, 0);
    for (end, &start) in latest.iter().enumerate() {
        if usize::from(start) > last {
            count += 1;
            last = end;
        }
    }
    println!("{}", count);
}
