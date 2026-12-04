"""Advent of Code 2026 - Day 1.

Puzzle: https://adventofcode.com/2026/day/1
"""

from pathlib import Path

def count_squares(grid: list) -> int:
    rows = len(grid)
    cols = len(grid[0])
    total = 0

    for r in range(rows):
        for c in range(cols):

            if grid[r][c] != "#":
                continue

            for d in range(1, min(rows - r, cols - c)):
                if grid[r][c+d] == "#" and grid[r+d][c] == "#" and  grid[r+d][c+d] == "#":
                    total += 1
                

    return total

def count_rotated_squares(grid: list) -> int:
    trees = set()
    total = 0

    # Collect the coordinates of every tree
    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c] == "#":
                trees.add((r, c))

    # Consider every pair of trees
    for r1, c1 in trees:
        for r2, c2 in trees:

            if (r1, c1) == (r2, c2):
                continue

            dr = r2 - r1
            dc = c2 - c1

            # Calculate the remaining corners
            corner3 = (r1 + dc, c1 - dr)
            corner4 = (r2 + dc, c2 - dr)

            if corner3 in trees and corner4 in trees:
                total += 1

    return total // 4

if __name__ == "__main__":
    input_path = Path(__file__).with_name("input.txt")
    data = input_path.read_text(encoding="utf-8")
    forest = [list(row) for row in data.splitlines()]
    print(f"Part 1: {count_squares(forest)}")
    print(f"Part 2: {count_rotated_squares(forest)}")
