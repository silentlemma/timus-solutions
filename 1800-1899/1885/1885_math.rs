use std::io::{self, Read};

fn main() {
    let mut input = String::new();
    io::stdin().read_to_string(&mut input).unwrap();
    let v: Vec<f64> = input
        .split_ascii_whitespace()
        .map(|s| s.parse().unwrap())
        .collect();
    let (h, t, speed, x) = (v[0], v[1], v[2], v[2 + 1]);
    // For the minimum, use speed x or less and cover any deficit at v.
    // If h > t*x, speed h/t counts for all t seconds. Otherwise h/x is
    // only a supremum, approached as the speed tends to x from above.
    let least = (h - t * x).max(0.0) / (speed - x);
    let most = t.min(h / x);
    println!("{:.6} {:.6}", least, most);
}
