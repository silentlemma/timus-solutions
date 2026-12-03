use std::io::{self, Read};

fn main() {
    let mut input = String::new();
    io::stdin().read_to_string(&mut input).unwrap();
    let v: Vec<i64> = input
        .split_ascii_whitespace()
        .map(|t| t.parse().unwrap())
        .collect();
    let (n, k) = (v[0], v[1]);
    // Double the working count below min(n, k); it may overshoot n.
    // If computers remain, at most k receive a copy per later hour.
    let (mut have, mut hours) = (1i64, 0i64);
    while have < n && have < k {
        have *= 2;
        hours += 1;
    }
    if have < n {
        hours += (n - have + k - 1) / k;
    }
    println!("{}", hours);
}
