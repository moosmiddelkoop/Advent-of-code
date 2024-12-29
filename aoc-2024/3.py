from aoc_helper import *
import re

DAY = 3

def part1(filename):

    full_string = ""
    total = 0

    with open(filename, 'r') as f:

        for line in f:
            line = line.strip('\n')
            full_string += line

    matches = re.findall(r'(mul\([0-9]{1,3},[0-9]{1,3}\))', full_string)

    for match in matches:
        match = match.strip('mul(')
        match = match.strip(')')
        match = match.split(',')
        total += int(match[0]) * int(match[1])

    return total

def part2(filename):

    full_string = ""
    total = 0
    do = True

    with open(filename, 'r') as f:

        for line in f:
            line = line.strip('\n')
            full_string += line

    matches = re.findall(r'(mul\([0-9]{1,3},[0-9]{1,3}\))|(do\(\))|(don\'t\(\))', full_string)

    for match in matches:

        if match[1] != '':
            do=True
            continue
        elif match[2] != '':
            do=False
            continue

        if do:
            match = match[0].strip('mul(')
            match = match.strip(')')
            match = match.split(',')
            total += int(match[0]) * int(match[1])

    return total

# print(part1(f'aoc-2024/input/{DAY}_test.txt'))
# print(part1(f'aoc-2024/input/{DAY}.txt'))

# print(part2(f'aoc-2024/input/{DAY}_test.txt'))
# print(part2(f'aoc-2024/input/{DAY}.txt'))

run(f'aoc-2024/input/{DAY}.txt', part1, part2)