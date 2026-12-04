use std::env;
use std::fs;

fn main() {
    let args: Vec<String> = env::args().collect();

    if args.len() < 3 {
        eprintln!("Usage: aoc-2026-rs <day> <input_file>");
        std::process::exit(1);
    }

    let day_str = &args[1];
    let input_file = &args[2];

    let day = match day_str.parse::<u32>() {
        Ok(day) => day,
        Err(_) => {
            eprintln!("Error: Invalid day number '{}'", day_str);
            std::process::exit(1);
        }
    };

    let content = match fs::read_to_string(input_file) {
        Ok(content) => content,
        Err(e) => {
            eprintln!("Error reading file '{}': {}", input_file, e);
            std::process::exit(1);
        }
    };

    execute_day(day, &content);
}

fn execute_day(day: u32, content: &str) {
    match day {
        1 => {
            let result1 = aoc_2026_rs::day_01::p1(content);
            let result2 = aoc_2026_rs::day_01::p2(content);
            println!("{} p1: {:?}", day, result1);
            println!("{} p2: {:?}", day, result2);
        }
        2 => {
            let result1 = aoc_2026_rs::day_02::p1(content);
            let result2 = aoc_2026_rs::day_02::p2(content);
            println!("{} p1: {:?}", day, result1);
            println!("{} p2: {:?}", day, result2);
        }
        _ => {
            eprintln!("Error: Unknown day {}. Supported days: 1 or 2", day);
            std::process::exit(1);
        }
    }
}
