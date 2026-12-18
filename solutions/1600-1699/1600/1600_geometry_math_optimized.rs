use std::cmp::Ordering;
use std::io::{self, Read};

const DIM: usize = 3;
const COMPONENTS: usize = 2 * DIM;
const LIMB_DIGITS: usize = 9;
const BASE: i64 = 1_000_000_000;
// Coordinate differences are at most 10^9. The quadratic coefficients
// have magnitude at most 3 * 10^18, so the discriminant fits in i128.
const FIXED_LIMIT: i64 = 500_000_000;

#[derive(Clone, Default)]
struct Integer {
    // Little-endian magnitude. Zero has no limbs and is always nonnegative.
    limbs: Vec<i64>,
    negative: bool,
}

impl Integer {
    fn new(mut limbs: Vec<i64>, negative: bool) -> Self {
        while limbs.last() == Some(&0) {
            limbs.pop();
        }
        let negative = !limbs.is_empty() && negative;
        Self { limbs, negative }
    }

    fn is_zero(&self) -> bool {
        self.limbs.is_empty()
    }

    fn add(&self, other: &Self) -> Self {
        self.add_with_sign(other, other.negative)
    }

    fn sub(&self, other: &Self) -> Self {
        self.add_with_sign(other, !other.negative)
    }

    fn add_with_sign(&self, other: &Self, negative: bool) -> Self {
        if self.negative == negative {
            let count = self.limbs.len().max(other.limbs.len());
            let mut result = Vec::with_capacity(count + 1);
            let mut carry = 0;
            for i in 0..count {
                let sum =
                    self.limbs.get(i).unwrap_or(&0) + other.limbs.get(i).unwrap_or(&0) + carry;
                result.push(sum % BASE);
                carry = sum / BASE;
            }
            result.push(carry);
            return Self::new(result, negative);
        }
        let order = self
            .limbs
            .len()
            .cmp(&other.limbs.len())
            .then_with(|| self.limbs.iter().rev().cmp(other.limbs.iter().rev()));
        let (large, small, negative) = match order {
            Ordering::Equal => return Self::default(),
            Ordering::Greater => (&self.limbs, &other.limbs, self.negative),
            Ordering::Less => (&other.limbs, &self.limbs, negative),
        };
        let mut result = Vec::with_capacity(large.len());
        let mut borrow = 0;
        for (i, digit) in large.iter().enumerate() {
            let difference = digit - small.get(i).unwrap_or(&0) - borrow;
            borrow = i64::from(difference < 0);
            result.push(difference + BASE * borrow);
        }
        Self::new(result, negative)
    }

    fn mul(&self, other: &Self) -> Self {
        if self.is_zero() || other.is_zero() {
            return Self::default();
        }
        let mut result = vec![0; self.limbs.len() + other.limbs.len()];
        for (i, a) in self.limbs.iter().enumerate() {
            let mut carry = 0;
            for (j, b) in other.limbs.iter().enumerate() {
                let sum = a * b + result[i + j] + carry;
                result[i + j] = sum % BASE;
                carry = sum / BASE;
            }
            result[i + other.limbs.len()] = carry;
        }
        Self::new(result, self.negative != other.negative)
    }

    fn fixed(&self) -> Option<i128> {
        if self.limbs.len() > 1 {
            return None;
        }
        let value = self.limbs.first().copied().unwrap_or(0);
        if value > FIXED_LIMIT {
            return None;
        }
        Some(i128::from(if self.negative { -value } else { value }))
    }
}

const MILLISECONDS: i128 = 1000;

#[derive(Clone)]
struct Root {
    a: Integer,
    b: Integer,
    c: Integer,
}

fn integer(value: i128) -> Integer {
    let mut magnitude = value.unsigned_abs();
    let mut limbs = Vec::new();
    while magnitude != 0 {
        limbs.push((magnitude % BASE as u128) as i64);
        magnitude /= BASE as u128;
    }
    Integer::new(limbs, value < 0)
}

fn sign(value: &Integer) -> i32 {
    if value.is_zero() {
        0
    } else if value.negative {
        -1
    } else {
        1
    }
}

fn half(value: Integer) -> Integer {
    let mut limbs = value.limbs;
    let mut carry = 0;
    for digit in limbs.iter_mut().rev() {
        let current = carry * BASE + *digit;
        *digit = current / 2;
        carry = current % 2;
    }
    Integer::new(limbs, false)
}

fn compare_rational(root: &Root, numerator: &Integer, denominator: &Integer) -> i32 {
    if numerator.negative {
        return 1;
    }
    let vertex = root.a.mul(numerator).add(&root.b.mul(denominator));
    if !vertex.negative {
        let disc = root.b.mul(&root.b).sub(&root.a.mul(&root.c));
        return if vertex.is_zero() && disc.is_zero() {
            0
        } else {
            -1
        };
    }
    sign(
        &root
            .a
            .mul(numerator)
            .add(&root.b.add(&root.b).mul(denominator))
            .mul(numerator)
            .add(&root.c.mul(denominator).mul(denominator)),
    )
}

fn compare_roots(left: &Root, right: &Root) -> i32 {
    if compare_rational(right, &Integer::default().sub(&left.b), &left.a) > 0 {
        return -1;
    }
    let slope = left.b.mul(&right.a).sub(&left.a.mul(&right.b));
    let slope = slope.add(&slope);
    let intercept = left.c.mul(&right.a).sub(&left.a.mul(&right.c));
    if slope.is_zero() {
        return sign(&intercept);
    }
    if slope.negative {
        -compare_rational(right, &intercept, &Integer::default().sub(&slope))
    } else {
        compare_rational(right, &Integer::default().sub(&intercept), &slope)
    }
}

fn floor_time(root: &Root, scale: i128) -> Integer {
    let one = integer(1);
    let denominator = integer(scale);
    let mut low = Integer::default();
    let mut high = one.clone();
    while compare_rational(root, &high, &denominator) >= 0 {
        low = high.clone();
        high = high.add(&high);
    }
    while sign(&high.sub(&low).sub(&one)) > 0 {
        let middle = half(low.add(&high));
        if compare_rational(root, &middle, &denominator) >= 0 {
            low = middle;
        } else {
            high = middle;
        }
    }
    low
}

fn time_text(root: &Root) -> String {
    // Exact half-up rounding does not lose decimals at an enormous time.
    let ticks = half(floor_time(root, 2 * MILLISECONDS).add(&integer(1)));
    let mut text = ticks.limbs.last().unwrap_or(&0).to_string();
    for digit in ticks.limbs.iter().rev().skip(1) {
        text.push_str(&format!("{digit:0LIMB_DIGITS$}"));
    }
    if text.len() < 4 {
        text = format!("{text:0>4}");
    }
    text.insert(text.len() - 3, '.');
    text
}

struct Decimal {
    approximate: f64,
    digits: Vec<u8>,
    exponent: i32,
    negative: bool,
}

impl Decimal {
    fn parse(token: &str) -> Self {
        let (mantissa, power) = token
            .split_once(['e', 'E'])
            .map_or((token, 0), |(m, e)| (m, e.parse::<i32>().unwrap()));
        let unsigned = mantissa.trim_start_matches(['+', '-']);
        let (whole, fraction) = unsigned.split_once('.').unwrap_or((unsigned, ""));
        let mut exponent = power - fraction.len() as i32;
        let mut digits: Vec<_> = whole
            .bytes()
            .chain(fraction.bytes())
            .skip_while(|&byte| byte == b'0')
            .collect();
        while digits.last() == Some(&b'0') {
            digits.pop();
            exponent += 1;
        }
        if digits.is_empty() {
            exponent = 0;
        }
        Self {
            approximate: token.parse().unwrap(),
            digits,
            exponent,
            negative: token.starts_with('-'),
        }
    }

    fn fixed_scaled(&self, exponent: i32) -> Option<i128> {
        if self.digits.is_empty() {
            return Some(0);
        }
        let zeros = (self.exponent - exponent) as usize;
        if self.digits.len() + zeros > 9 {
            return None;
        }
        let value = self
            .digits
            .iter()
            .fold(0_i64, |a, &b| a * 10 + i64::from(b - b'0'))
            * 10_i64.pow(zeros as u32);
        if value > FIXED_LIMIT {
            return None;
        }
        Some(i128::from(if self.negative { -value } else { value }))
    }

    fn scaled(mut self, exponent: i32) -> Integer {
        if self.digits.is_empty() {
            return Integer::default();
        }
        self.digits.resize(
            self.digits.len() + (self.exponent - exponent) as usize,
            b'0',
        );
        let limbs = self
            .digits
            .rchunks(LIMB_DIGITS)
            .map(|chunk| std::str::from_utf8(chunk).unwrap().parse().unwrap())
            .collect();
        Integer::new(limbs, self.negative)
    }
}

fn arrival(a: &[Integer; COMPONENTS], b: &[Integer; COMPONENTS], limit: &Integer) -> Option<Root> {
    let (mut projection, mut speed) = (Integer::default(), Integer::default());
    let mut gap = Integer::default().sub(limit);
    for k in 0..DIM {
        let p = b[k].sub(&a[k]);
        let v = b[k + DIM].sub(&a[k + DIM]);
        projection = projection.add(&p.mul(&v));
        speed = speed.add(&v.mul(&v));
        gap = gap.add(&p.mul(&p));
    }
    if !projection.negative {
        return None;
    }
    let square = projection.mul(&projection);
    let discriminant = square.sub(&speed.mul(&gap));
    if discriminant.negative {
        return None;
    }
    // Keep the normalized smaller root exact for ordering and final rounding.
    Some(Root {
        a: speed,
        b: projection,
        c: gap,
    })
}

fn fixed_arrival(
    a: &[i128; COMPONENTS],
    b: &[i128; COMPONENTS],
    limit: i128,
    deadline: Option<i128>,
) -> Option<Root> {
    let (mut projection, mut speed, mut gap) = (0, 0, -limit);
    for k in 0..DIM {
        let p = b[k] - a[k];
        let v = b[k + DIM] - a[k + DIM];
        projection += p * v;
        speed += v * v;
        gap += p * p;
    }
    if projection >= 0 {
        return None;
    }
    if let Some(ticks) = deadline {
        // ticks <= FIXED_LIMIT+1 and coefficients <= 3e18 keep products below 8e35.
        let derivative = projection * MILLISECONDS + speed * ticks;
        let polynomial = gap * MILLISECONDS * MILLISECONDS
            + ticks * (2 * projection * MILLISECONDS + speed * ticks);
        if derivative < 0 && polynomial > 0 {
            return None;
        }
    }
    let discriminant = projection * projection - speed * gap;
    if discriminant < 0 {
        return None;
    }
    // Bounded i128 settles the sign; widened coefficients keep root ordering exact.
    Some(Root {
        a: integer(speed),
        b: integer(projection),
        c: integer(gap),
    })
}

// Floating values only reject certified misses; surviving roots stay exact.
fn possible_collision(
    a: &[f64; COMPONENTS],
    b: &[f64; COMPONENTS],
    limit: f64,
    deadline: Option<i128>,
) -> bool {
    let (mut projection, mut speed, mut length) = (0.0, 0.0, 0.0);
    let (mut position_scale, mut velocity_scale) = (0.0, 0.0);
    let (mut position, mut velocity) = ([0.0; DIM], [0.0; DIM]);
    for k in 0..DIM {
        let p = b[k] - a[k];
        let v = b[k + DIM] - a[k + DIM];
        position[k] = p;
        velocity[k] = v;
        projection += p * v;
        speed += v * v;
        length += p * p;
        position_scale += a[k].abs() + b[k].abs();
        velocity_scale += a[k + DIM].abs() + b[k + DIM].abs();
    }
    let product_scale = position_scale * velocity_scale;
    const ERROR_FACTOR: f64 = 512.0 * f64::EPSILON;
    const UNDERFLOW_MARGIN: f64 = 1e-280;
    if projection > ERROR_FACTOR * product_scale + UNDERFLOW_MARGIN {
        return false;
    }
    let discriminant = projection * projection - speed * (length - limit);
    let error = ERROR_FACTOR
        * (product_scale * product_scale + speed * (position_scale * position_scale + limit))
        + UNDERFLOW_MARGIN;
    if discriminant < -error {
        return false;
    }
    if let Some(ticks) = deadline {
        // ticks is positive and at most FIXED_LIMIT+1, exactly representable.
        // Advance the positive quotient by one ULP to round the bound upward.
        let time = ticks as f64 / MILLISECONDS as f64;
        let time = f64::from_bits(time.to_bits() + 1);
        let (mut future_projection, mut future_length) = (0.0, 0.0);
        for k in 0..DIM {
            let p = position[k] + velocity[k] * time;
            future_projection += p * velocity[k];
            future_length += p * p;
        }
        let scale = position_scale + velocity_scale * time;
        let projection_error = ERROR_FACTOR * scale * velocity_scale + UNDERFLOW_MARGIN;
        let gap_error = ERROR_FACTOR * (scale * scale + limit) + UNDERFLOW_MARGIN;
        if future_projection < -projection_error && future_length - limit > gap_error {
            return false;
        }
    }
    true
}

fn search<T>(
    objects: &[T],
    approximate: &[[f64; COMPONENTS]],
    fast_limit: f64,
    collision: impl Fn(&T, &T, Option<i128>) -> Option<Root>,
) {
    let mut best: Option<Root> = None;
    let mut deadline = None;
    let mut pair = None;
    for (i, a) in objects.iter().enumerate() {
        for (j, b) in objects.iter().enumerate().skip(i + 1) {
            if !possible_collision(&approximate[i], &approximate[j], fast_limit, deadline) {
                continue;
            }
            if let Some(time) = collision(a, b, deadline) {
                if best
                    .as_ref()
                    .map_or(true, |value| compare_roots(&time, value) < 0)
                {
                    deadline = floor_time(&time, MILLISECONDS).fixed().map(|t| t + 1);
                    best = Some(time);
                    pair = Some((i + 1, j + 1));
                }
            }
        }
    }
    match pair {
        Some((a, b)) => println!("ALARM!\n{} {a} {b}", time_text(best.as_ref().unwrap())),
        None => println!("OK"),
    }
}

fn main() {
    let mut input = String::new();
    io::stdin().read_to_string(&mut input).unwrap();
    let mut tokens = input.split_ascii_whitespace();
    let Some(count) = tokens.next() else {
        return;
    };
    let count: usize = count.parse().unwrap();
    let distance = Decimal::parse(tokens.next().unwrap());
    let fast_limit = distance.approximate * distance.approximate;
    let values: Vec<_> = tokens
        .take(count * COMPONENTS)
        .map(Decimal::parse)
        .collect();
    let approximate: Vec<[f64; COMPONENTS]> = values
        .chunks_exact(COMPONENTS)
        .map(|row| std::array::from_fn(|k| row[k].approximate))
        .collect();
    let exponent = values
        .iter()
        .filter(|value| !value.digits.is_empty())
        .map(|value| value.exponent)
        .fold(distance.exponent, i32::min);
    // Test the bounded exact path before allocating any arbitrary-precision limbs.
    if let Some(threshold) = distance.fixed_scaled(exponent) {
        let fixed: Option<Vec<[i128; COMPONENTS]>> = values
            .chunks_exact(COMPONENTS)
            .map(|object| {
                let mut result = [0; COMPONENTS];
                for (slot, value) in result.iter_mut().zip(object) {
                    *slot = value.fixed_scaled(exponent)?;
                }
                Some(result)
            })
            .collect();
        if let Some(fixed) = fixed {
            search(&fixed, &approximate, fast_limit, |a, b, deadline| {
                fixed_arrival(a, b, threshold * threshold, deadline)
            });
            return;
        }
    }
    let distance = distance.scaled(exponent);
    let mut scaled = values.into_iter().map(|value| value.scaled(exponent));
    let objects: Vec<[Integer; COMPONENTS]> = (0..count)
        .map(|_| std::array::from_fn(|_| scaled.next().unwrap()))
        .collect();

    if let Some(threshold) = distance.fixed() {
        let fixed: Option<Vec<_>> = objects
            .iter()
            .map(|object| {
                let mut result = [0i128; COMPONENTS];
                for (slot, value) in result.iter_mut().zip(object) {
                    *slot = value.fixed()?;
                }
                Some(result)
            })
            .collect();
        if let Some(fixed) = fixed {
            search(&fixed, &approximate, fast_limit, |a, b, deadline| {
                fixed_arrival(a, b, threshold * threshold, deadline)
            });
            return;
        }
    }
    let limit = distance.mul(&distance);
    search(&objects, &approximate, fast_limit, |a, b, _| {
        arrival(a, b, &limit)
    });
}
