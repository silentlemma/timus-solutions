use std::io::{self, Read};

fn main() {
    let mut line = String::new();
    io::stdin().read_to_string(&mut line).unwrap();
    let v: Vec<i64> = line
        .split_whitespace()
        .map(|t| t.parse().unwrap())
        .collect();
    let (n, m) = (v[0], v[1]);
    // every full lap turns four times and peels two rows and two columns; the
    // rows or columns run out first, with the initial horizontal sweep setting the branch
    println!("{}", if n <= m { 2 * (n - 1) } else { 2 * m - 1 });
}
