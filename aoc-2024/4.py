from aoc_helper import *
import numpy as np

DAY = 4

def part1(filename):
    
    with open(filename, 'r') as f:

        lines = f.readlines()
        lines = [line.strip() for line in lines]

        grid = np.zeros((len(lines), len(lines[0])), dtype='U1')

        for i, line in enumerate(lines):
            for j, char in enumerate(line):

                grid[i, j] = char

    directions = [
        (0, 1), (0, -1),  # Horizontal
        (1, 0), (-1, 0),  # Vertical
        (1, 1), (-1, -1), (1, -1), (-1, 1)  # Diagonal
    ]

    rows, cols = len(grid), len(grid[0])
    target = "XMAS"
    word_length = len(target)
    count = 0

    for r in range(rows):
        for c in range(cols):
            for dr, dc in directions:

                # Check if the word fits within bounds
                if 0 <= r + (word_length - 1) * dr < rows and \
                   0 <= c + (word_length - 1) * dc < cols:

                    # Check the word
                    match = True
                    for i in range(word_length):
                        if grid[r + i * dr][c + i * dc] != target[i]:
                            match = False
                            break
                    if match:
                        count += 1
    return count

def part2(filename):

    with open(filename, 'r') as f:

        lines = f.readlines()
        lines = [line.strip() for line in lines]

        grid = np.zeros((len(lines), len(lines[0])), dtype='U1')

        for i, line in enumerate(lines):
            for j, char in enumerate(line):

                grid[i, j] = char

    directions = [
        (0, 1), (0, -1),  # Horizontal
        (1, 0), (-1, 0),  # Vertical
        (1, 1), (-1, -1), (1, -1), (-1, 1)  # Diagonal
    ]

    rows, cols = len(grid), len(grid[0])
    target = "MAS"
    word_length = len(target)
    count = 0

    for r in range(rows):
        for c in range(cols):

            # check if the word fits within bounds
            if r < 1 or r > (rows - 2) or \
                c < 1 or c > (cols - 2):
                continue

            # check if center letter is 'A'
            if grid[r][c] != 'A':
                continue

            # check the word
            if grid[r - 1][c - 1] == 'M' and grid[r + 1][c + 1] == 'S' and grid[r - 1][c + 1] == 'M' and grid[r + 1][c - 1] == 'S':
                count += 1
            
            elif grid[r - 1][c - 1] == 'M' and grid[r + 1][c + 1] == 'S' and grid[r - 1][c + 1] == 'S' and grid[r + 1][c - 1] == 'M':
                count += 1

            elif grid[r - 1][c - 1] == 'S' and grid[r + 1][c + 1] == 'M' and grid[r - 1][c + 1] == 'M' and grid[r + 1][c - 1] == 'S':
                count += 1

            elif grid[r - 1][c - 1] == 'S' and grid[r + 1][c + 1] == 'M' and grid[r - 1][c + 1] == 'S' and grid[r + 1][c - 1] == 'M':
                count += 1

    return count

# print(part1(f'aoc-2024/input/{DAY}_test.txt'))
# print(part1(f'aoc-2024/input/{DAY}.txt'))

# print(part2(f'aoc-2024/input/{DAY}_test.txt'))
print(part2(f'aoc-2024/input/{DAY}.txt'))

# run(f'aoc-2024/input/{DAY}.txt', part1, part2)