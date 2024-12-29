import re

def part1(filepath):

    with open(filepath, 'r') as f:

        lines = f.readlines()

        symbols = ['*', '#', '+', '$', '/', '&', '%', '=', '-']
        
        for i, line in enumerate(lines):
            
            # collect all numbers and their indices
            numbers = re.findall(r'\d+', line)
            start_indices = [m.start() for m in re.finditer(r'\d+', line)]
            end_indices = [m.end() for m in re.finditer(r'\d+', line)]
            # numbers are never longer than 3 😎 so if start or end is niet in de buurt dan is niks

            # check if a symbol is in the neighbourhood of a number, otherwise it doesn't count
            for j, number in enumerate(numbers):
                if start_indices[j] > 0:
                    if line[start_indices[j]-1] in symbols:
                        print(line[start_indices[j]-1])
                if end_indices[j] < len(line):
                    if line[end_indices[j]] in symbols:
                        print(line[end_indices[j]])
                # if line[start_indices[j]-1] in symbols or line[end_indices[j]] in symbols:
                #     print(line[start_indices[j]-1], line[end_indices[j]])
                #     print(line[start_indices[j]:end_indices[j]])
            

    print(lines)


print(part1('inputs/3_test.txt'))