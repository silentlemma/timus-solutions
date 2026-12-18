use std::io::{self, Read};

fn main() {
    let mut text = String::new();
    io::stdin().read_to_string(&mut text).unwrap();
    let mut n: u64 = text.trim().parse().unwrap();
    // A fold at x leaves max(x, length - x), at least ceil(length / 2).
    // Folding floor(length / 2) attains this bound without overhang.
    let mut folds = Vec::new();
    while n > 1 {
        folds.push((n / 2).to_string());
        n -= n / 2;
    }
    println!("{}", folds.len());
    println!("{}", folds.join(" "));
}
