"""Advent of Code 2026 - Day 2.

Puzzle: https://adventofcode.com/2026/day/2
"""

from pathlib import Path

def distance(program: str) -> int:
    pattern = "roygbv"
    total = 0
    
    for waypoint in program:
        if waypoint == pattern[0]:
            total += 6
        else:
            index = pattern.index(waypoint)
            total += index
            pattern = pattern[index:] + pattern[:index]

    return total

def rearrange(program: str) -> int:
    new_program = ("r"*program.count("r")) + ("v"*program.count("v")) + ("b"*program.count("b"))  + ("g"*program.count("g"))  + ("y"*program.count("y"))  + ("o"*program.count("o"))
    return new_program

if __name__ == "__main__":
    input_path = Path(__file__).with_name("input.txt")
    data = input_path.read_text(encoding="utf-8")
    program = str(data.strip())
    print(distance(program))
    print(distance(rearrange(program)))