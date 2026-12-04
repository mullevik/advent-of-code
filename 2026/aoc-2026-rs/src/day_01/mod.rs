use std::collections::HashMap;

pub fn p1(input: &str) -> i64 {
    let counts = value_counts(input);

    let mut items: Vec<_> = counts.iter().collect();
    items.sort_by(|a, b| b.1.cmp(a.1).then_with(|| a.0.cmp(b.0)));

    items.iter().take(3).map(|(&num, _)| num).product()
}

pub fn p2(input: &str) -> i64 {
    let counts = value_counts(input);

    let mut items: Vec<_> = counts.iter().collect();
    items.sort_by(|a, b| a.1.cmp(b.1).then_with(|| b.0.cmp(a.0)));

    items.iter().take(3).map(|(&num, _)| num).product()
}

fn value_counts(input: &str) -> HashMap<i64, u32> {
    let mut counts = HashMap::new();

    for line in input.lines() {
        if !line.trim().is_empty() {
            if let Ok(num) = line.trim().parse::<i64>() {
                *counts.entry(num).or_insert(0) += 1;
            }
        }
    }

    counts
}

#[cfg(test)]
mod tests {
    use super::*;
    const EXAMPLE: &'static str = "57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76";

    #[test]
    fn test_p1() {
        assert_eq!(p1(EXAMPLE), 186276);
    }

    #[test]
    fn test_p2() {
        assert_eq!(p2(EXAMPLE), 193050)
    }
}
