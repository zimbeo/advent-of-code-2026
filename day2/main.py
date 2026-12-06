import os

inputs = open('inputs.txt', 'r')
counts = dict()

for input in inputs:
  stripped = input.rstrip()
  counts[stripped] = counts.get(stripped, 0) + 1

# sorting values in descending order
output = dict(sorted(counts.items(), key=lambda item: item[1], reverse=True))

# printing output
first_three_pairs = dict(list(output.items())[-3:])
print(first_three_pairs)

first_three_numbers = list(first_three_pairs.keys())
calculated = int(first_three_numbers[0]) * int(first_three_numbers[1]) * int(first_three_numbers[2])
print(calculated)

