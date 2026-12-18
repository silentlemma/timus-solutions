use std::io::{self, BufRead, Write};

// the exponents p of the first 38 Mersenne primes 2^p - 1 (OEIS A000043)
const EXPONENTS: [u32; 38] = [
    2, 3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127, 521, 607, 1279, 2203, 2281, 3217, 4253, 4423,
    9689, 9941, 11213, 19937, 21701, 23209, 44497, 86243, 110503, 132049, 216091, 756839, 859433,
    1257787, 1398269, 2976221, 3021377, 6972593,
];

fn main() {
    let input = io::stdin();
    let mut lines = input.lock().lines();
    // Skip T without narrowing it; all remaining guaranteed lines are queries.
    let _ = lines.next();
    let output = io::stdout();
    let mut out = io::BufWriter::new(output.lock());
    for line in lines {
        let n: usize = line.unwrap().trim().parse().unwrap();
        writeln!(out, "{}", EXPONENTS[n - 1]).unwrap();
    }
    out.flush().unwrap();
}
