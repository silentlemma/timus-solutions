use std::io::{self, Read};

// the shot and the number of corners come before the corners
const HEADER: usize = 3;
const THOUSANDTHS: i64 = 1000;

// Floor the squared distance in half-thousandths of the diameter.
fn scaled_square(p: (i64, i64), a: (i64, i64), b: (i64, i64)) -> i64 {
    const SCALE: i64 = 16 * THOUSANDTHS * THOUSANDTHS;
    let (dx, dy) = (b.0 - a.0, b.1 - a.1);
    let t = (p.0 - a.0) * dx + (p.1 - a.1) * dy;
    let length2 = dx * dx + dy * dy;
    if t <= 0 {
        return SCALE * ((p.0 - a.0).pow(2) + (p.1 - a.1).pow(2));
    }
    if t >= length2 {
        return SCALE * ((p.0 - b.0).pow(2) + (p.1 - b.1).pow(2));
    }
    let square = ((p.0 - a.0) * dy - (p.1 - a.1) * dx).pow(2);
    // Divide first to avoid overflowing the scaled numerator.
    square / length2 * SCALE + square % length2 * SCALE / length2
}

fn rounded_diameter(square: i64) -> i64 {
    let (mut low, mut high) = (0_i64, 1_i64 << 25); // Larger than 4000 times the diagonal.
    while high - low > 1 {
        let mid = (low + high) / 2;
        if mid * mid <= square {
            low = mid;
        } else {
            high = mid;
        }
    }
    (low + 1) / 2
}

fn main() {
    let mut input = String::new();
    io::stdin().read_to_string(&mut input).unwrap();
    let v: Vec<i64> = input
        .split_ascii_whitespace()
        .map(|t| t.parse().unwrap())
        .collect();
    let (px, py, n) = (v[0], v[1], v[2] as usize);
    let pts: Vec<(i64, i64)> = v[HEADER..]
        .chunks(2)
        .take(n)
        .map(|c| (c[0], c[1]))
        .collect();
    let mut inside = true;
    let mut best = i64::MAX;
    for i in 0..n {
        let (a, b) = (pts[i], pts[(i + 1) % n]);
        // inside a counterclockwise polygon the point is left of every edge
        if (b.0 - a.0) * (py - a.1) - (b.1 - a.1) * (px - a.0) < 0 {
            inside = false;
        }
        best = best.min(scaled_square((px, py), a, b));
    }
    let answer = if inside { 0 } else { rounded_diameter(best) };
    println!("{}.{:03}", answer / THOUSANDTHS, answer % THOUSANDTHS);
}
