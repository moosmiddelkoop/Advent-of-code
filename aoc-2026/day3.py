from aoc_helper import *

# CHANGE DAY
DAY = 3


def part1(input):
    grid, shape = make_grid(input, dictgrid=True, return_shape=True)

    square_count = 0
    known_squares = set()

    for p, v in grid.items():
        if v == "#":
            # print(p)
            # find if it is part of a square
            for x in range(p[0] + 1, shape[0] + 1):
                # print(x)
                if grid[(x, p[1])] == "#":
                    # print(x, p[1])
                    dist = x - p[0]
                    y = p[1] + dist

                    if y > shape[1]:
                        continue

                    if grid[(p[0], y)] == "#" and grid[(x, y)] == "#" and (p, (x, y)) not in known_squares:
                        # print("found square:", p, (x, y))
                        square_count += 1
                        known_squares.add((p, (x, y)))

                    # for y in range(p[1] + 1, shape[1] + 1):

    return square_count


print(part1("input/3.txt"))


def part2(input):
    return


# run(f"inputs/{DAY}.txt", part1, part2)
