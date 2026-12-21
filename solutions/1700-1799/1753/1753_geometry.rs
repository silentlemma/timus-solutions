use std::io::{self, Read};

fn main() {
    let mut input = String::new();
    io::stdin().read_to_string(&mut input).unwrap();
    let v: Vec<f64> = input
        .split_ascii_whitespace()
        .map(|w| w.parse().unwrap())
        .collect();
    let (rim, book) = (v[0], v[1]);
    // With the foot x from the rim, let r = hypot(x, rim). The midpoint shifts left
    // by x * (book / (2*r) - 1), maximal at r^3 = book * rim^2 / 2 if book > 2 * rim.
    // Otherwise the maximum shift is zero at x = 0.
    let r = (book * rim * rim / 2.0).cbrt();
    let mut shift = 0.0;
    if r > rim {
        let x = (r * r - rim * rim).sqrt();
        shift = x * (book / (2.0 * r) - 1.0);
    }
    println!("{:.6}", shift);
}
