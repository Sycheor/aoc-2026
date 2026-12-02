import sys
from collections import Counter

def parse(text):
    return [x for x in text]

def part1(lines):
    wp = ['r', 'o', 'y', 'g', 'b', 'v']
    current = 'r'
    distance = 0
    for path in lines:
        distance += (wp.index(path) - wp.index(current)) % 6 or 6
        current = path

    return distance


def part2(lines):
    wp = ['r', 'o', 'y', 'g', 'b', 'v']
    def dist(a, b):
        return (wp.index(a) - wp.index(b)) % 6 or 6
    c = Counter(lines)
    current = 'r'
    distance = 0
    while c.total() > 0:
        max_dist_list = [dist(x, current) if c[x] else 0 for x in wp]
        max_dist = max(max_dist_list)
        i = max_dist_list.index(max_dist)
        distance += max_dist + 6 * (c[wp[i]] - 1)
        c[wp[i]] = 0
        current = wp[i]
    return distance




if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "inputs/day02.txt"
    lines = parse(open(path).read())
    print("Part 1:", part1(lines))
    print("Part 2:", part2(lines))