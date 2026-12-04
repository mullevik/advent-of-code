const COLORS: &[u8] = b"roygbv";
const COLORS_TWICE: &[u8] = b"roygbvroygbv";

pub fn p1(inp: &str) -> usize {
    let chars: Vec<u8> = inp.bytes().filter(|&b| COLORS.contains(&b)).collect();

    if chars.is_empty() {
        return 0;
    }

    distance(&chars)
}

fn distance(chars: &[u8]) -> usize {
    let mut total_dst = 0;
    let mut curr_idx = 0;

    for ch in chars.iter() {
        let next_idx = COLORS_TWICE[curr_idx + 1..]
            .iter()
            .position(|&c| c == *ch)
            .map(|pos| curr_idx + 1 + pos);

        if let Some(next_position) = next_idx {
            total_dst += next_position - curr_idx;
            curr_idx = COLORS.iter().position(|&c| c == *ch).unwrap_or(0);
        } else {
            break;
        }
    }

    total_dst
}

pub fn p2(input: &str) -> usize {
    let mut chars: Vec<u8> = input.bytes().filter(|&b| COLORS.contains(&b)).collect();

    if chars.is_empty() {
        return 0;
    }

    chars.sort_by(|&a, &b| {
        let pos_a = get_sorted_position(a).unwrap_or(COLORS_TWICE.len());
        let pos_b = get_sorted_position(b).unwrap_or(COLORS_TWICE.len());
        pos_b.cmp(&pos_a)
    });

    distance(&chars)
}

fn get_sorted_position(chr: u8) -> Option<usize> {
    COLORS_TWICE[1..]
        .iter()
        .position(|&c| c == chr)
        .map(|pos| pos + 1)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_p1() {
        assert_eq!(p1("roygbv"), 11);
        assert_eq!(p1("vbgyor"), 30);
        assert_eq!(p1("vvvvvv"), 35);
    }

    #[test]
    fn test_p2_single_color() {
        assert_eq!(p2("vrvbvg"), 33);
        assert_eq!(p2("groovyyoyo"), 55);
        assert_eq!(p2("roygbvroygbvroygbv"), 103);
    }
}
