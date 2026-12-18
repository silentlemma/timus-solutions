use std::io::{self, Read};

fn main() {
    let mut input = String::new();
    io::stdin().read_to_string(&mut input).unwrap();
    let n: u64 = input.trim().parse().unwrap();
    // Value v appears once on each of the n non-double tiles v-w (w != v),
    // and twice on v-v, so the total is (n + 2) * (0 + ... + n).
    println!("{}", (n + 2) * n * (n + 1) / 2);
}
