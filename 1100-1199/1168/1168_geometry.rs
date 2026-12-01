use std::io::{self, Read};

// R is a real number; all other lengths are integers, so a squared distance
// is an integer and only the integer part of R*R matters
// above every altitude a station allows: 32000 plus 100000
const SKY: i64 = 1_000_000;

fn isqrt(v: i64) -> i64 {
    let mut s = (v as f64).sqrt() as i64;
    while s * s > v {
        s -= 1;
    }
    while (s + 1) * (s + 1) <= v {
        s += 1;
    }
    s
}

// Square the decimal digits exactly; a tolerance could admit points outside the sphere.
fn squared_radius(token: &str) -> i64 {
    let (mantissa, exponent) = token
        .split_once(['e', 'E'])
        .map_or((token, 0), |(m, e)| (m, e.parse::<i32>().unwrap()));
    let fractional = mantissa.find('.').map_or(0, |p| mantissa.len() - p - 1);
    let mut scale = fractional as i32 - exponent;
    let mut digits: Vec<u32> = mantissa
        .bytes()
        .filter(u8::is_ascii_digit)
        .map(|c| u32::from(c - b'0'))
        .collect();
    let first = digits.iter().position(|&d| d != 0).unwrap_or(digits.len());
    digits.drain(..first);
    if digits.is_empty() || scale >= digits.len() as i32 {
        return 0;
    }
    if scale < 0 {
        digits.resize(digits.len() + (-scale) as usize, 0);
        scale = 0;
    }
    digits.reverse();
    let mut product = vec![0u32; 2 * digits.len()];
    for (i, &a) in digits.iter().enumerate() {
        let mut carry = 0;
        for (j, &b) in digits.iter().enumerate() {
            let value = product[i + j] + a * b + carry;
            product[i + j] = value % 10;
            carry = value / 10;
        }
        product[i + digits.len()] += carry;
    }
    product[(2 * scale) as usize..]
        .iter()
        .rev()
        .fold(0i64, |value, &digit| value * 10 + i64::from(digit))
}

fn main() {
    let mut input = String::new();
    io::stdin().read_to_string(&mut input).unwrap();
    let mut it = input.split_ascii_whitespace();
    let mut next = || it.next().unwrap();
    let m: usize = next().parse().unwrap();
    let n: usize = next().parse().unwrap();
    let k: usize = next().parse().unwrap();
    let h: Vec<i64> = (0..m * n).map(|_| next().parse().unwrap()).collect();
    let mut taken = vec![false; m * n];
    let mut stations = Vec::new();
    for _ in 0..k {
        let i: i64 = next().parse::<i64>().unwrap() - 1;
        let j: i64 = next().parse::<i64>().unwrap() - 1;
        let reach = squared_radius(next());
        let c = i as usize * n + j as usize;
        taken[c] = true;
        stations.push((i, j, h[c], reach));
    }
    let mut total: i64 = 0;
    for i in 0..m {
        for j in 0..n {
            if taken[i * n + j] {
                continue;
            }
            // the receiver at altitude a hears a station at height z when
            // (a - z)^2 <= R^2 - (horizontal distance)^2
            let (mut low, mut high) = (h[i * n + j], SKY);
            for &(si, sj, z, reach) in &stations {
                let (di, dj) = (i as i64 - si, j as i64 - sj);
                let rest = reach - di * di - dj * dj;
                if rest < 0 {
                    high = -1;
                    break;
                }
                let s = isqrt(rest);
                low = low.max(z - s);
                high = high.min(z + s);
                if low > high {
                    break;
                }
            }
            if low <= high {
                total += high - low + 1;
            }
        }
    }
    println!("{}", total);
}
