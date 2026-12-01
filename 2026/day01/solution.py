"""Advent of Code 2026 - Day 1.

Puzzle: https://adventofcode.com/2026/day/1
"""

from pathlib import Path

def count_nums(nums: list) -> dict:
    counters = dict({})
    for num in nums:
        if num in counters.keys():
            counters[num] += 1
        else:
            counters[num] = 0
    return counters

def product_least_common(counters: dict) -> int:
    sorted_counters = dict(sorted(counters.items(), key=lambda item: item[1])[:3])
    total = 1
    for num in sorted_counters.keys():
        total *= num
    return total

def product_most_common(counters: dict) -> int:
    sorted_counters = dict(sorted(counters.items(), key=lambda item: item[1], reverse=True)[:3])
    total = 1
    for num in sorted_counters.keys():
        total *= num
    return total

if __name__ == "__main__":
    input_path = Path(__file__).with_name("input.txt")
    data = input_path.read_text(encoding="utf-8")
    nums = [int(num) for num in data.replace(",", " ").split()]
    print(f"Product of the three most common numbers: {product_most_common(count_nums(nums))}")
    print(f"Product of the three least common numbers: {product_least_common(count_nums(nums))}")   
