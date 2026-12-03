from aoc_helper import *
from collections import Counter

# CHANGE DAY
DAY = 2
COLOR_POSITIONS = {
        'r': 0,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5
    }

def part1(input):
    data = read_data(input)[0]
    solution = 0

    old = 'r'
    for new in data:
        solution += (COLOR_POSITIONS[new] - COLOR_POSITIONS[old]) % 6
        if old == new:
            solution += 6
        old = new

    return solution


def part2(input):
    data = read_data(input)[0]
    solution = 0

    # reorder the data
    counts = Counter(data)
    data = ""
    for c in 'rvbgyo':
        data += c * counts[c]

    # # perform the algo
    old = 'r'
    for new in data:
        solution += (COLOR_POSITIONS[new] - COLOR_POSITIONS[old]) % 6
        if old == new:
            solution += 6
        old = new

    return solution

def part2_optimized(input):
    data = read_data(input)[0]
    # counts = Counter(data)
    return 6 * len(data) - 5
    # return (6 * counts['r'] + 6 * counts['v'] + 6 * counts['b'] + 6 * counts['g'] + 6 * counts['y'] + 6 * counts['o']) - 5

run(f'input/{DAY}.txt', part1, part2_optimized)