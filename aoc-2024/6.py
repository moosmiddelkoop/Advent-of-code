from aoc_helper import *

DAY = 6

def part1(filename):

    map = []

    with open(filename, 'r') as f:
        
        for line in f:
            line = line.strip()
            map.append(list(line))

    # find starting location
    for i, row in enumerate(map):
        if '^' in row:
            r = i
            c = row.index('^')
            map[r][c] = 'X'

    directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    direction_index = 0
    current_direction = directions[direction_index]

    # as long as guard is within map bounds
    while not c == 0 and not c == len(map[0]) - 1 and not r == 0 and not r == (len(map) - 1):

        r += current_direction[0]
        c += current_direction[1]

        if map[r][c] == '#':
            
            # revert that step
            r -= current_direction[0]
            c -= current_direction[1]

            # update direction
            direction_index += 1
            direction_index %= 4
            current_direction = directions[direction_index]
    
        # fill in in the map
        map[r][c] = 'X'

    # find al the X'es
    return sum([row.count('X') for row in map])
    

def part2(filename):

    map = []

    with open(filename, 'r') as f:
        
        for line in f:
            line = line.strip()
            map.append(list(line))

    # find starting location
    for i, row in enumerate(map):
        if '^' in row:
            r = i
            c = row.index('^')
            map[r][c] = 'X'

    directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    direction_index = 0
    current_direction = directions[direction_index]

    # as long as guard is within map bounds
    while not c == 0 and not c == len(map[0]) - 1 and not r == 0 and not r == (len(map) - 1):

        r += current_direction[0]
        c += current_direction[1]

        if map[r][c] == '#':
            
            # revert that step
            r -= current_direction[0]
            c -= current_direction[1]

            # update direction
            direction_index += 1
            direction_index %= 4
            current_direction = directions[direction_index]
    
        # fill in in the map
        map[r][c] = 'X'

    ## PART 2:
    ## put a new obstacle on every possible place where there is an X. See if there is a loop (this is the hard part)
    

# print(part1(f'aoc-2024/input/{DAY}_test.txt'))
print(part1(f'aoc-2024/input/{DAY}.txt'))

# print(part2(f'aoc-2024/input/{DAY}_test.txt'))
# print(part2(f'aoc-2024/input/{DAY}.txt'))

# run(f'aoc-2024/input/{DAY}.txt', part1, part2)