import math
import re
from tqdm import tqdm

def solve_quadratic(a, b, c):

    # calculate the discriminant
    d = (b**2) - (4*a*c)

    # find two solutions
    sol1 = (-b-math.sqrt(d))/(2*a)
    sol2 = (-b+math.sqrt(d))/(2*a)

    return sol1, sol2

def part1(filepath):

    with open(filepath, 'r') as f:
        
        for i, line in enumerate(f):
            line = line.strip('\n')
            match = re.search(r'\d.*', line)
            
            if i == 0:
                times = match.group().split()
            if i == 1:
                distances = match.group().split()

    total = 1

    for time, dist in zip(times, distances):
        
        game_total = 0

        for hold in range(int(time)):

            d = (int(time) - hold) * hold
            
            if d > int(dist):
                game_total += 1
        
        total *= game_total

    return total


def part2(filepath):

    with open(filepath, 'r') as f:
        
        for i, line in enumerate(f):
            line = line.strip('\n')
            match = re.search(r'\d.*', line)
            
            if i == 0:
                time = match.group().replace(' ', '')
            if i == 1:
                distance = match.group().replace(' ', '')

    game_total = 0

    for hold in tqdm(range(int(time))):

        d = (int(time) - hold) * hold
        
        if d > int(distance):
            game_total += 1

    return game_total

def part2_v2(filepath):

    with open(filepath, 'r') as f:
        
        for i, line in enumerate(f):
            line = line.strip('\n')
            match = re.search(r'\d.*', line)
            
            if i == 0:
                time = match.group().replace(' ', '')
            if i == 1:
                distance = match.group().replace(' ', '')

    game_total = 0

    for hold in tqdm(range(int(time))):

        d = (int(time) - hold) * hold
        
        if d > int(distance):
            game_total = int(time) - (hold * 2 + 1)
            break

    return game_total

def part2_v3(filepath):
    
    with open(filepath, 'r') as f:
        
        for i, line in enumerate(f):
            line = line.strip('\n')
            match = re.search(r'\d.*', line)
            
            if i == 0:
                time = match.group().replace(' ', '')
            if i == 1:
                distance = match.group().replace(' ', '')

    upper_bound, lower_bound = solve_quadratic(-1, int(time), -int(distance))

    lower_bound = math.ceil(lower_bound)
    upper_bound = math.floor(upper_bound)

    return upper_bound - lower_bound + 1

print(part2_v2('inputs/6.txt'))