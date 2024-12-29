from aoc_helper import *

DAY = 5

import sys
# make recursion depth deeper
sys.setrecursionlimit(2000)

def find_middle_value(l):
    n = len(l)

    # we assume there is a middle number
    return int(l[n // 2])

def part1(filename):

    with open(filename, 'r') as f:

        ordering_rules = []
        updates = []

        list_to_append = ordering_rules
        for line in f:
            line = line.strip()
            if line == '':
                list_to_append = updates
                continue
            list_to_append.append(line)

    # turn updates into list of lists
    updates = [update.split(',') for update in updates]

    faithful_updates = []

    # check each update
    for update in updates:

        faithful = True

        # check each rule
        for rule in ordering_rules:
            rule = rule.split('|')

            if rule[0] in update and rule[1] in update and update.index(rule[0]) > update.index(rule[1]):
                faithful = False
                break

        # once all rules have been checked
        if faithful:
            faithful_updates.append(update)

    middle_values = [find_middle_value(update) for update in faithful_updates]

    return sum(middle_values)

def check_all_rules(update: list, rules: list):
    
    for rule in rules:
            rule = rule.split('|')

            if rule[0] in update and rule[1] in update and update.index(rule[0]) > update.index(rule[1]):

                # move latter to the end
                # LOL PYTHONIC
                update.append(update.pop(update.index(rule[1])))
                
                # RECURSE
                check_all_rules(update, rules)

    # go out of recursion
    return update


def part2(filename):

    with open(filename, 'r') as f:

        ordering_rules = []
        updates = []

        list_to_append = ordering_rules
        for line in f:
            line = line.strip()
            if line == '':
                list_to_append = updates
                continue
            list_to_append.append(line)

    # turn updates into list of lists
    updates = [update.split(',') for update in updates]

    unfaithful_updates = []

    # check each update
    for update in updates:

        faithful = True

        # check each rule
        for rule in ordering_rules:
            rule = rule.split('|')

            if rule[0] in update and rule[1] in update and update.index(rule[0]) > update.index(rule[1]):
                faithful = False
                break

        # once all the rules have been checked
        if not faithful:
            unfaithful_updates.append(update)

    # correct unfaithful updates
    sorted_unfaithful_updates = [check_all_rules(update, ordering_rules) for update in unfaithful_updates]

    # find middle value
    middle_values = [find_middle_value(update) for update in sorted_unfaithful_updates]

    return sum(middle_values)


# print(part1(f'aoc-2024/input/{DAY}_test.txt'))
# print(part1(f'aoc-2024/input/{DAY}.txt'))

# print(part2(f'aoc-2024/input/{DAY}_test.txt'))
# print(part2(f'aoc-2024/input/{DAY}.txt'))

run(f'aoc-2024/input/{DAY}.txt', part1, part2)