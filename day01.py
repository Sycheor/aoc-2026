import sys

def parse(text):
    return text.strip().splitlines()

def part1(lines):
    return 0

def part2(lines):
    return 0

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "inputs/day01.txt"
    lines = parse(open(path).read())
    print("Part 1:", part1(lines))
    print("Part 2:", part2(lines))
