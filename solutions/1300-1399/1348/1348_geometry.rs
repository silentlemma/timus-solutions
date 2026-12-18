use std::io::{self, Read};

const RADIUS_BOUND: i64 = 30000;
const SQUARED_SCALE: i64 = 40000;

// Count half-cent thresholds. Divide before scaling to avoid overflowing i64.
fn cents(num: i64, den: i64) -> i64 {
    let scaled = num / den * SQUARED_SCALE + num % den * SQUARED_SCALE / den;
    let (mut low, mut high) = (0, RADIUS_BOUND * 100);
    while low + 1 < high {
        let mid = (low + high) / 2;
        let edge = 2 * mid - 1;
        if edge * edge <= scaled {
            low = mid;
        } else {
            high = mid;
        }
    }
    low
}

fn main() {
    let mut input = String::new();
    io::stdin().read_to_string(&mut input).unwrap();
    let mut it = input.split_ascii_whitespace();
    let mut next = || it.next().unwrap().parse::<i64>().unwrap();
    let (ax, ay, bx, by) = (next(), next(), next(), next());
    let (cx, cy) = (next(), next());
    // an unbounded rope may become infinity; then both extensions are zero.
    let rope: f64 = it.next().unwrap().parse().unwrap();
    let rope = rope.min(RADIUS_BOUND as f64) as i64;

    let (dx, dy) = (bx - ax, by - ay);
    let (u, v) = (cx - ax, cy - ay);
    let (length, dot) = (dx * dx + dy * dy, u * dx + v * dy);
    let a = u * u + v * v;
    let b = (cx - bx) * (cx - bx) + (cy - by) * (cy - by);
    // The nearest point is C projected onto AB, clamped to the segment.
    let nearest = if 0 < dot && dot < length {
        let cross = dx * v - dy * u;
        cents(cross * cross, length)
    } else {
        cents(a.min(b), 1)
    };
    for amount in [nearest, cents(a.max(b), 1)] {
        let extra = (amount - 100 * rope).max(0);

        println!("{}.{:02}", extra / 100, extra % 100);
    }
}
