from aoc_helper import *

def part1(filepath):

    list1 = []
    list2 = []
    sum_of_diffs = 0

    # open file, create two lists
    with open(filepath, 'r') as f:

        for line in f:

            line.strip("\n")
            line = line.split("   ")

            list1.append(int(line[0]))
            list2.append(int(line[1]))

        # sort lists
        list1.sort()
        list2.sort()

        for num1, num2, in zip(list1, list2):
            sum_of_diffs += abs(num1 - num2)

    return sum_of_diffs

# print(part1('aoc-2024/input/1.txt'))

def part2(filepath):

    list1 = []
    list2 = []
    similarity_score = 0

    # open file, create two lists
    with open(filepath, 'r') as f:

        for line in f:

            line.strip("\n")
            line = line.split("   ")

            list1.append(int(line[0]))
            list2.append(int(line[1]))

        for num1 in list1:

            dupes = [num2 for num2 in list2 if num2 == num1]
            count = len(dupes)
            similarity_score += num1 * count

    return similarity_score

run('aoc-2024/input/1.txt', part1, part2)

