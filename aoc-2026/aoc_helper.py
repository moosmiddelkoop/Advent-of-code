### AOC HELPER FILE
import time


def read_data(filepath):
    """
    turns raw .txt data into list of the lines
    """
    data = []

    with open(filepath, "r") as f:
        for line in f:
            data.append(line.strip("\n"))

    return data


def to_ints(data):
    """
    Turns raw data into ints if input is list of ints represented as strings
    """

    ints = []
    for line in data:
        ints.append(int(line))

    return ints


def make_grid(filepath, dictgrid=False, return_shape=False):
    """
    turns raw .txt into a 2D grid
    """

    with open(filepath, "r") as f:
        # shape = len(f.readline().strip("\n"), len(f))

        if dictgrid:
            grid = {(x, y): val for y, line in enumerate(f) for x, val in enumerate(line.strip("\n"))}
            shape = list(grid)[-1]
            # shape = (shape[0] + 1, shape[1] + 1)
        else:
            grid = [[i for i in line.strip("\n")] for line in f]
            shape = len(grid[0], len(grid))
            # shape = (shape[0] + 1, shape[1] + 1)

    if return_shape:
        return grid, shape
    else:
        return grid


def run(input, part1, part2):
    try:
        print("Solution to part 1:")

        start = time.time()
        solution = part1(input)
        end = time.time()

        print(solution)
        print(f"this took {(end - start) * 1000} ms")
    except:
        print("There is no function for part 1 yet")

    try:
        print("\nSolution to part 2:")

        start = time.time()
        solution = part2(input)
        end = time.time()

        print(solution)
        print(f"this took {(end - start) * 1000} ms")
    except:
        print("There is no function for part 2 yet")


# Implements a stack
class Stack:
    def __init__(self):
        self._data = []

    def push(self, element):
        self._data.append(element)

    def pop(self):
        assert self.size() > 0
        return self._data.pop(-1)

    def size(self):
        return len(self._data)

    def peek(self):
        return self._data[-1]

    def empty(self):
        self._data = []
