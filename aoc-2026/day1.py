from aoc_helper import read_data, to_ints, run
from collections import Counter

# CHANGE DAY
DAY = 1

def read_input(input):
    return read_data(input)

def part1(input):

    data = read_input(input)

    #1. Find 3 IDs that appear most often
    counts = Counter(data)
    most_common = counts.most_common(3)

    #2. Multiply them
    total = 1
    for id, count in most_common:
        total *= int(id)

    return total

def part2(input):

    data = read_input(input)

    #1. Find 3 IDs that appear most often
    counts = Counter(data)
    most_to_least_common = counts.most_common()
    least_common = most_to_least_common[-3:]
    print(least_common)

    #2. Multiply them
    total = 1
    for id, count in least_common:
        total *= int(id)

    return total

run(f'input/{DAY}.txt', part1, part2)



