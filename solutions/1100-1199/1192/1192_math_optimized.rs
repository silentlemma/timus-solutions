#![no_main]

#[cfg_attr(windows, link(name = "msvcrt"))]
extern "C" {
    fn getchar() -> i32;
    fn puts(text: *const std::ffi::c_char) -> i32;
}

use std::cmp::Ordering;

const LIMB_BASE: u64 = 1_000_000_000;
const LIMB_DIGITS: usize = 9;
const INITIAL_DIGITS: usize = 32;
const MINIMUM_DIGITS: usize = 3;
const TAYLOR_ODD_START: u64 = 3;
const DECIMAL: usize = 10;
const GRAVITY: u64 = 10;
const CENTS: u64 = 100;
const PI_NUMERATOR: u64 = 31_415_926_535; // the statement's pi, scaled by 10^10
const ANGLE_DENOMINATOR: u64 = 900_000_000_000;

// Nonnegative integers in little-endian base-10^9 limbs; zero has no limbs.
#[derive(Clone, Debug, PartialEq, Eq)]
struct Nat(Vec<u32>);

impl Nat {
    fn new(mut value: u64) -> Self {
        let mut limbs = Vec::new();
        while value != 0 {
            limbs.push((value % LIMB_BASE) as u32);
            value /= LIMB_BASE;
        }
        Self(limbs)
    }

    fn normalize(&mut self) {
        while self.0.last() == Some(&0) {
            self.0.pop();
        }
    }

    fn decimal(text: &str) -> Self {
        let mut limbs = Vec::new();
        for part in text.as_bytes().rchunks(LIMB_DIGITS) {
            let mut value = 0_u32;
            for &digit in part {
                assert!(digit.is_ascii_digit());
                value = value * DECIMAL as u32 + u32::from(digit - b'0');
            }
            limbs.push(value);
        }
        let mut value = Self(limbs);
        value.normalize();
        value
    }

    fn power_of_ten(exponent: usize) -> Self {
        let mut limbs = vec![0; exponent / LIMB_DIGITS];
        limbs.push((DECIMAL as u32).pow((exponent % LIMB_DIGITS) as u32));
        Self(limbs)
    }

    fn compare(&self, other: &Self) -> Ordering {
        self.0
            .len()
            .cmp(&other.0.len())
            .then_with(|| self.0.iter().rev().cmp(other.0.iter().rev()))
    }

    fn add(&self, other: &Self) -> Self {
        let mut limbs = Vec::new();
        let mut carry = 0_u64;
        for i in 0..self.0.len().max(other.0.len()) {
            let value = u64::from(*self.0.get(i).unwrap_or(&0))
                + u64::from(*other.0.get(i).unwrap_or(&0))
                + carry;
            limbs.push((value % LIMB_BASE) as u32);
            carry = value / LIMB_BASE;
        }
        if carry != 0 {
            limbs.push(carry as u32);
        }
        Self(limbs)
    }

    fn subtract(&self, other: &Self) -> Self {
        assert!(self.compare(other) != Ordering::Less);
        let mut limbs = Vec::with_capacity(self.0.len());
        let mut borrow = 0_i64;
        for i in 0..self.0.len() {
            let value = i64::from(self.0[i]) - i64::from(*other.0.get(i).unwrap_or(&0)) - borrow;
            if value < 0 {
                limbs.push((value + LIMB_BASE as i64) as u32);
                borrow = 1;
            } else {
                limbs.push(value as u32);
                borrow = 0;
            }
        }
        assert_eq!(borrow, 0);
        let mut value = Self(limbs);
        value.normalize();
        value
    }

    fn saturating_subtract(&self, other: &Self) -> Self {
        if self.compare(other) == Ordering::Less {
            Self::new(0)
        } else {
            self.subtract(other)
        }
    }

    fn times_digit(&self, digit: u32) -> Self {
        if digit == 0 {
            return Self::new(0);
        }
        let mut limbs = Vec::with_capacity(self.0.len() + 1);
        let mut carry = 0_u64;
        for &part in &self.0 {
            let value = u64::from(part) * u64::from(digit) + carry;
            limbs.push((value % LIMB_BASE) as u32);
            carry = value / LIMB_BASE;
        }
        if carry != 0 {
            limbs.push(carry as u32);
        }
        Self(limbs)
    }

    fn multiply(&self, other: &Self) -> Self {
        if self.0.is_empty() || other.0.is_empty() {
            return Self::new(0);
        }
        let mut limbs = vec![0_u32; self.0.len() + other.0.len()];
        for (i, &a) in self.0.iter().enumerate() {
            let mut carry = 0_u64;
            for (j, &b) in other.0.iter().enumerate() {
                let value = u64::from(limbs[i + j]) + u64::from(a) * u64::from(b) + carry;
                limbs[i + j] = (value % LIMB_BASE) as u32;
                carry = value / LIMB_BASE;
            }
            limbs[i + other.0.len()] = carry as u32;
        }
        let mut value = Self(limbs);
        value.normalize();
        value
    }

    fn div_rem(&self, divisor: &Self) -> (Self, Self) {
        assert!(!divisor.0.is_empty());
        if self.compare(divisor) == Ordering::Less {
            return (Self::new(0), self.clone());
        }
        if divisor.0.len() == 1 {
            let mut quotient = self.clone();
            let mut remainder = 0_u64;
            for digit in quotient.0.iter_mut().rev() {
                let value = remainder * LIMB_BASE + u64::from(*digit);
                *digit = (value / u64::from(divisor.0[0])) as u32;
                remainder = value % u64::from(divisor.0[0]);
            }
            quotient.normalize();
            return (quotient, Self::new(remainder));
        }
        let mut quotient = Self(vec![0; self.0.len()]);
        let mut remainder = Self::new(0);
        for i in (0..self.0.len()).rev() {
            remainder.0.insert(0, self.0[i]);
            remainder.normalize();
            if remainder.compare(divisor) == Ordering::Less {
                continue;
            }
            // The previous remainder is smaller than divisor, so one quotient
            // limb suffices after appending a base-10^9 digit.
            let (mut low, mut high) = (0_u32, (LIMB_BASE - 1) as u32);
            while low < high {
                let mid = low + (high - low + 1) / 2;
                if divisor.times_digit(mid).compare(&remainder) != Ordering::Greater {
                    low = mid;
                } else {
                    high = mid - 1;
                }
            }
            quotient.0[i] = low;
            if low != 0 {
                remainder = remainder.subtract(&divisor.times_digit(low));
            }
        }
        quotient.normalize();
        (quotient, remainder)
    }

    fn divide(&self, divisor: &Self) -> Self {
        self.div_rem(divisor).0
    }

    fn ceil_divide(&self, divisor: &Self) -> Self {
        let (quotient, remainder) = self.div_rem(divisor);
        if remainder.0.is_empty() {
            quotient
        } else {
            quotient.add(&Self::new(1))
        }
    }

    fn text(&self) -> String {
        let Some(last) = self.0.last() else {
            return String::from("0");
        };
        let mut result = last.to_string();
        for digit in self.0[..self.0.len() - 1].iter().rev() {
            result.push_str(&format!("{digit:0width$}", width = LIMB_DIGITS));
        }
        result
    }
}

fn retention_bounds(token: &str, digits: usize, scale: &Nat) -> (Nat, Nat) {
    let token = token.strip_prefix('+').unwrap_or(token);
    let exponent_at = token.find(|ch| ch == 'e' || ch == 'E');
    let coefficient = &token[..exponent_at.unwrap_or(token.len())];
    let mut exponent = 0_isize;
    if let Some(at) = exponent_at {
        let text = &token[at + 1..];
        let negative = text.starts_with('-');
        let limit = (token.len() + digits + DECIMAL) as isize;
        for ch in text.trim_start_matches(|ch| ch == '+' || ch == '-').bytes() {
            exponent = exponent
                .saturating_mul(DECIMAL as isize)
                .saturating_add(isize::from(ch - b'0'))
                .min(limit);
        }
        if negative {
            exponent = -exponent;
        }
    }
    let integer_digits = coefficient.find('.').unwrap_or(coefficient.len());
    let raw = coefficient.replace('.', "");
    let significant = raw.trim_start_matches('0');
    let first = raw.len() - significant.len();
    let power = integer_digits as isize - first as isize - 1 + exponent;
    if power >= digits as isize + 2 {
        // K >= 100*scale puts the extra scale/(K-1) strictly below one.
        return (scale.clone(), scale.add(&Nat::new(1)));
    }
    let mut numerator = Nat::decimal(significant);
    let shift = power - significant.len() as isize + 1;
    let mut denominator = Nat::new(1);
    if shift >= 0 {
        numerator = numerator.multiply(&Nat::power_of_ten(shift as usize));
    } else {
        denominator = Nat::power_of_ten((-shift) as usize);
    }
    assert!(numerator.compare(&denominator) == Ordering::Greater);
    let loss = numerator.subtract(&denominator);
    let scaled = scale.multiply(&numerator);
    (scaled.divide(&loss), scaled.ceil_divide(&loss))
}

fn sine_bounds(angle: u64, scale: &Nat) -> (Nat, Nat) {
    let mut numerator = Nat::new(angle * PI_NUMERATOR);
    let mut denominator = Nat::new(ANGLE_DENOMINATOR);
    let scaled = scale.multiply(&numerator);
    let (mut term_low, mut term_high) = (
        scaled.divide(&denominator),
        scaled.ceil_divide(&denominator),
    );
    let (mut positive_low, mut positive_high) = (Nat::new(0), Nat::new(0));
    let (mut negative_low, mut negative_high) = (Nat::new(0), Nat::new(0));
    numerator = numerator.multiply(&numerator);
    denominator = denominator.multiply(&denominator);
    let mut index = 0_u64;
    loop {
        if index % 2 == 0 {
            positive_low = positive_low.add(&term_low);
            positive_high = positive_high.add(&term_high);
        } else {
            negative_low = negative_low.add(&term_low);
            negative_high = negative_high.add(&term_high);
        }
        let divisor = denominator
            .multiply(&Nat::new(2 * index + 2))
            .multiply(&Nat::new(2 * index + TAYLOR_ODD_START));
        term_low = term_low.multiply(&numerator).divide(&divisor);
        term_high = term_high.multiply(&numerator).ceil_divide(&divisor);
        if index >= 1 && term_high.compare(&Nat::new(1)) != Ordering::Greater {
            break;
        }
        index += 1;
    }
    // The loop stops with decreasing terms and the next upper term at most one unit.
    // The remaining alternating tail is therefore bounded by one scaled unit.
    let low = positive_low
        .saturating_subtract(&negative_high)
        .saturating_subtract(&Nat::new(1));
    let high = positive_high
        .saturating_subtract(&negative_low)
        .add(&Nat::new(1));
    (low, high)
}

// One flight covers v^2 sin(2a) / g; every bounce keeps the angle and
// divides v^2 by K, so flights form a geometric series with ratio 1/K.
fn distance(speed: u64, angle: u64, retention: &str) -> String {
    if speed == 0 || angle == 0 {
        return String::from("0.00");
    }
    let mut digits = INITIAL_DIGITS;
    loop {
        let scale = Nat::power_of_ten(digits);
        let (sine_low, sine_high) = sine_bounds(angle, &scale);
        let (factor_low, factor_high) = retention_bounds(retention, digits, &scale);
        let denominator = scale.multiply(&scale);
        let multiplier = Nat::new(speed * speed * (CENTS / GRAVITY));
        let rounded = |sine: Nat, factor: Nat| {
            sine.multiply(&factor)
                .multiply(&multiplier)
                .times_digit(2)
                .add(&denominator)
                .divide(&denominator.times_digit(2))
        };
        let low = rounded(sine_low, factor_low);
        let high = rounded(sine_high, factor_high);
        if low == high {
            let mut text = low.text();
            while text.len() < MINIMUM_DIGITS {
                text.insert(0, '0');
            }
            text.insert(text.len() - 2, '.');
            return text;
        }
        digits = digits
            .checked_mul(2)
            .expect("precision exceeds address space");
    }
}

fn native_token() -> Option<String> {
    let mut bytes = Vec::new();
    loop {
        // SAFETY: getchar takes no pointers and returns one byte or EOF.
        let byte = unsafe { getchar() };
        if byte < 0 || (byte as u8).is_ascii_whitespace() {
            if !bytes.is_empty() || byte < 0 {
                break;
            }
        } else {
            bytes.push(byte as u8);
        }
    }
    if bytes.is_empty() {
        None
    } else {
        String::from_utf8(bytes).ok()
    }
}

#[no_mangle]
pub extern "C" fn main() -> i32 {
    let speed = match native_token().and_then(|text| text.parse().ok()) {
        Some(value) => value,
        None => return 1,
    };
    let angle = match native_token().and_then(|text| text.parse().ok()) {
        Some(value) => value,
        None => return 1,
    };
    let retention = match native_token() {
        Some(value) => value,
        None => return 1,
    };
    let mut output = distance(speed, angle, &retention).into_bytes();
    output.push(0);
    // SAFETY: output is a live NUL-terminated ASCII decimal string.
    let result = unsafe { puts(output.as_ptr().cast()) };
    if result < 0 {
        1
    } else {
        0
    }
}
