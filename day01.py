import sys
from collections import Counter

def parse(text):
    return [int(x) for x in text.split()]

def part1(lines):
    prod = 1
    for no, count in Counter(lines).most_common(3):
        prod *= no
    return prod

def part2(lines):
    prod = 1
    for no, count in Counter(lines).most_common()[-3:]:
        prod *= no
    return prod

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "inputs/day01.txt"
    lines = parse(open(path).read())
    print("Part 1:", part1(lines))
    print("Part 2:", part2(lines))