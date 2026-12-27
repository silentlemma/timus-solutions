use std::collections::HashMap;
use std::io::{self, Read, Write};

const END_OF_INPUT: i64 = -1;

/// Disjoint sets of prefix positions; `parity[x]` is the parity of the number
/// of ones between x and its parent.
struct Dsu {
    parent: Vec<usize>,
    parity: Vec<u8>,
    rank: Vec<u8>,
}

impl Dsu {
    fn add(&mut self) -> usize {
        self.parent.push(self.parent.len());
        self.parity.push(0);
        self.rank.push(0);
        self.parent.len() - 1
    }

    fn find(&mut self, x: usize) -> (usize, u8) {
        let mut path = Vec::new();
        let mut root = x;
        while self.parent[root] != root {
            path.push(root);
            root = self.parent[root];
        }
        let mut acc = 0;
        for &node in path.iter().rev() {
            acc ^= self.parity[node];
            self.parity[node] = acc;
            self.parent[node] = root;
        }
        (root, if path.is_empty() { 0 } else { self.parity[x] })
    }

    /// Records that x and y differ by parity w; false on a contradiction.
    fn union(&mut self, x: usize, y: usize, w: u8) -> bool {
        let (mut rx, px) = self.find(x);
        let (mut ry, py) = self.find(y);
        if rx == ry {
            return px ^ py == w;
        }
        if self.rank[rx] < self.rank[ry] {
            std::mem::swap(&mut rx, &mut ry);
        }
        self.parent[ry] = rx;
        self.parity[ry] = px ^ py ^ w;
        if self.rank[rx] == self.rank[ry] {
            self.rank[rx] += 1;
        }
        true
    }
}

const INPUT_BUFFER_BYTES: usize = 4096;

struct Input<R> {
    reader: R,
    buffer: [u8; INPUT_BUFFER_BYTES],
    position: usize,
    available: usize,
}

impl<R: Read> Input<R> {
    fn new(reader: R) -> Self {
        Self {
            reader,
            buffer: [0; INPUT_BUFFER_BYTES],
            position: 0,
            available: 0,
        }
    }

    fn byte(&mut self) -> Option<u8> {
        if self.position == self.available {
            self.available = loop {
                match self.reader.read(&mut self.buffer) {
                    Ok(count) => break count,
                    Err(error) if error.kind() == io::ErrorKind::Interrupted => continue,
                    Err(error) => panic!("input read failed: {}", error),
                }
            };
            self.position = 0;
            if self.available == 0 {
                return None;
            }
        }
        let value = self.buffer[self.position];
        self.position += 1;
        Some(value)
    }

    // Input bounds guarantee that each decimal token fits its destination integer.
    fn value(&mut self) -> Option<i64> {
        let first = loop {
            let byte = self.byte()?;
            if !byte.is_ascii_whitespace() {
                break byte;
            }
        };
        let mut current = Some(first);
        let mut value = 0;
        let mut negative = false;
        // Valid parity words become 0/1; other fields are decimal integers.
        // Accumulate negatives directly so the minimum signed integer fits.
        while let Some(byte) = current {
            if byte.is_ascii_whitespace() {
                break;
            }
            if byte.is_ascii_digit() {
                let digit = i64::from(byte - b'0');
                value = if negative {
                    value * 10 - digit
                } else {
                    value * 10 + digit
                };
            } else if byte == b'-' {
                negative = true;
            } else if byte == b'o' {
                value = 1;
            }
            current = self.byte();
        }
        Some(value)
    }
}

fn main() {
    let stdin = io::stdin();
    let mut input = Input::new(stdin.lock());
    let stdout = io::stdout();
    let mut out = io::BufWriter::with_capacity(INPUT_BUFFER_BYTES, stdout.lock());
    while let Some(length) = input.value() {
        if length == END_OF_INPUT {
            break;
        }
        let q = input.value().unwrap() as usize;
        let mut dsu = Dsu {
            parent: Vec::new(),
            parity: Vec::new(),
            rank: Vec::new(),
        };
        let mut ids: HashMap<i64, usize> = HashMap::new();
        let mut answer = q;
        for i in 0..q {
            let left = input.value().unwrap();
            let right = input.value().unwrap();
            let parity = input.value().unwrap() as u8;
            if answer != q {
                continue;
            }
            // ones in [left, right] = prefix(right) - prefix(left - 1)
            let a = *ids.entry(left - 1).or_insert_with(|| dsu.add());
            let b = *ids.entry(right).or_insert_with(|| dsu.add());
            if !dsu.union(a, b, parity) {
                answer = i;
            }
        }
        writeln!(out, "{}", answer).unwrap();
    }
    out.flush().unwrap();
}
