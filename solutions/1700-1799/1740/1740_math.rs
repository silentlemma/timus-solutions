use std::io::{self, Read};

fn main() {
    let mut input = String::new();
    io::stdin().read_to_string(&mut input).unwrap();
    let mut it = input
        .split_ascii_whitespace()
        .map(|w| w.parse::<u32>().unwrap());
    let (l, k, h) = (it.next().unwrap(), it.next().unwrap(), it.next().unwrap());
    // Each complete k-km stretch takes h hours; for r = l mod k,
    // the remaining r km take between 0 and h hours (zero if r = 0).
    let whole = l / k;
    let slowest = whole + u32::from(l % k > 0);
    println!("{:.8} {:.8}", f64::from(whole * h), f64::from(slowest * h));
}
