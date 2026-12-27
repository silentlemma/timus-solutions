use std::io::{self, Read};

const ABSENT: u16 = u16::MAX;

fn number(input: &[u8], position: &mut usize) -> usize {
    while *position < input.len() && input[*position].is_ascii_whitespace() {
        *position += 1;
    }
    if *position < input.len() && input[*position] == b'+' {
        *position += 1;
    }
    let mut value = 0;
    while *position < input.len() && input[*position].is_ascii_digit() {
        value = value * 10 + usize::from(input[*position] - b'0');
        *position += 1;
    }
    value
}

fn main() {
    let mut input = Vec::new();
    io::stdin().read_to_end(&mut input).unwrap();
    let mut position = 0;
    let size = number(&input, &mut position);
    let edges = number(&input, &mut position);
    // Edge costs are at most 1000, leaving u16::MAX as an unambiguous sentinel.
    let mut weights = vec![ABSENT; size * size];
    let mut heaviest = vec![0u16; size * size];
    for _ in 0..edges {
        let a = number(&input, &mut position) - 1;
        let b = number(&input, &mut position) - 1;
        let cost = number(&input, &mut position) as u16;
        weights[a * size + b] = cost;
        weights[b * size + a] = cost;
    }
    let mut distance = weights[..size].to_vec();
    let mut parent = vec![0; size];
    let mut settled = vec![false; size];
    let mut order = Vec::with_capacity(size);
    order.push(0);
    settled[0] = true;
    let mut total = 0i32;
    for _ in 1..size {
        let mut city = 0;
        let mut best = ABSENT;
        for i in 0..size {
            if !settled[i] && distance[i] < best {
                city = i;
                best = distance[i];
            }
        }
        let source = parent[city];
        total += i32::from(best);
        // Both endpoints are settled; deleting this tree edge cannot affect future relaxations.
        weights[city * size + source] = ABSENT;
        weights[source * size + city] = ABSENT;
        // The new tree path goes through the parent and its edge to this city.
        for &other in &order {
            let cost = heaviest[source * size + other].max(best);
            heaviest[city * size + other] = cost;
            heaviest[other * size + city] = cost;
        }
        settled[city] = true;
        order.push(city);
        for other in 0..size {
            let cost = weights[city * size + other];
            if !settled[other] && cost < distance[other] {
                distance[other] = cost;
                parent[other] = city;
            }
        }
    }
    let mut extra = None;
    'rows: for a in 0..size {
        for b in 0..a {
            let index = a * size + b;
            if weights[index] != ABSENT {
                let difference = i32::from(weights[index]) - i32::from(heaviest[index]);
                extra = Some(extra.map_or(difference, |old: i32| old.min(difference)));
                // Equal-cost distinct trees are allowed; zero is the smallest possible increase.
                if difference == 0 {
                    break 'rows;
                }
            }
        }
    }
    println!("Cost: {}", total);
    println!("Cost: {}", extra.map_or(-1, |value| total + value));
}
