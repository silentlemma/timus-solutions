#![no_main]
#[cfg_attr(windows, link(name = "msvcrt"))]
extern "C" {
    fn getchar() -> i32;
    fn scanf(format: *const std::ffi::c_char, ...) -> i32;
    fn printf(format: *const std::ffi::c_char, ...) -> i32;
}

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

#[no_mangle]
pub extern "C" fn main() -> i32 {
    const FIELDS: i32 = 6;
    let (mut ax, mut ay, mut bx, mut by, mut cx, mut cy) = (0i32, 0i32, 0i32, 0i32, 0i32, 0i32);
    // SAFETY: the static format supplies exactly six live C int pointers.
    let read = unsafe {
        scanf(
            b"%d%d%d%d%d%d\0".as_ptr().cast(),
            &mut ax as *mut i32,
            &mut ay as *mut i32,
            &mut bx as *mut i32,
            &mut by as *mut i32,
            &mut cx as *mut i32,
            &mut cy as *mut i32,
        )
    };
    if read != FIELDS {
        return 1;
    }
    // The radius is unbounded, but once it reaches 30000 it covers the entire segment.
    let mut rope = 0i64;
    while rope < RADIUS_BOUND {
        // SAFETY: getchar has no pointer arguments.
        let c = unsafe { getchar() };
        if c < 0 {
            break;
        }
        if (48..=57).contains(&c) {
            rope = rope * 10 + i64::from(c - 48);
        }
    }
    let [ax, ay, bx, by, cx, cy] = [ax, ay, bx, by, cx, cy].map(i64::from);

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

        // SAFETY: the static format takes two C ints. The distance is below 30000.
        unsafe {
            printf(
                b"%d.%02d\n\0".as_ptr().cast(),
                (extra / 100) as i32,
                (extra % 100) as i32,
            );
        }
    }
    0
}
