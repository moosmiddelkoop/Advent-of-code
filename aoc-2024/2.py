from aoc_helper import *

def part1(filename):

    reports = []
    safe_count = 0

    with open(filename, 'r') as f:

        for line in f:

            line.strip('\n')
            line = line.split(' ')
            reports.append([int(level) for level in line])

    for report in reports:

        safe = True
        increasing = False
        decreasing = False

        if report[0] - report[1] > 0:
            decreasing = True
        elif report[0] - report[1] < 0:
            increasing = True
        else:
            # print('unsafe: ', report)
            # print('reason: ', 'first two levels are equal')
            safe = False
            continue

        for i in range(1, len(report)):

            prev_level = report[i-1]
            current_level = report[i]

            if increasing and current_level < prev_level:
                # print('unsafe: ', report)
                # print('reason: ', 'increasing but current level is less than previous level')
                safe = False
                break
            if decreasing and current_level > prev_level:
                # print('unsafe: ', report)
                # print('reason: ', 'decreasing but current level is greater than previous level')
                safe = False
                break

            if abs(current_level - prev_level) > 3 or abs(current_level - prev_level) == 0:
                # print('unsafe: ', report)
                # print('reason: ', 'difference between current level and previous level is greater than 3')
                safe = False
                break
        
        if safe:
            safe_count += 1

    return safe_count

def part2(filename):

    reports = []
    report_indices = []
    safe_count = 0
    safe_list = []

    with open(filename, 'r') as f:

        for i, line in enumerate(f):

            line.strip('\n')
            line = line.split(' ')
            line = [int(level) for level in line]
            
            # full report
            reports.append(line)
            report_indices.append(i)

            for j in range(len(line)):
                line_copy = line.copy()
                line_copy.pop(j)
                reports.append(line_copy)
                report_indices.append(i)
    
    for report, index in zip(reports, report_indices):

        safe = True
        increasing = False
        decreasing = False

        if report[0] - report[1] > 0:
            decreasing = True
        elif report[0] - report[1] < 0:
            increasing = True
        else:
            # print('unsafe: ', report)
            # print('reason: ', 'first two levels are equal')
            safe = False
            continue

        for i in range(1, len(report)):

            prev_level = report[i-1]
            current_level = report[i]

            if increasing and current_level < prev_level:
                # print('unsafe: ', report)
                # print('reason: ', 'increasing but current level is less than previous level')
                safe = False
                break
            if decreasing and current_level > prev_level:
                # print('unsafe: ', report)
                # print('reason: ', 'decreasing but current level is greater than previous level')
                safe = False
                break

            if abs(current_level - prev_level) > 3 or abs(current_level - prev_level) == 0:
                # print('unsafe: ', report)
                # print('reason: ', 'difference between current level and previous level is greater than 3')
                safe = False
                break
        
        if safe:
            safe_list.append(index)
            # print('safe! list appended:', safe_list)

    safe_set = set(safe_list)

    return (len(safe_set))

run('aoc-2024/input/2.txt', part1, part2)