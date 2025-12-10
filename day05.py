#!/usr/bin/env python3


#filename = "day05_test.txt"
#filename = "day05_test2.txt"
filename = "day05_part1.txt"

fresh_ranges = []
ingredients = []
def parse_range(line):
    parts = [int(x) for x in line.split('-')]
    return parts
def parse_ingredient(line):
    return int(line)
with open(filename, "r") as file:
    ing_mode = False
    for line in file:
        inp = line.strip()
        if not ing_mode:
            if inp != '':
                fresh_ranges.append(parse_range(inp))
            else:
                ing_mode = True
        else:
            ingredients.append(parse_ingredient(inp))


#print(f'{fresh_ranges}')
#print(f'{ingredients}')
fresh_count = 0
for ing in ingredients:
    fresh = False
    for rang in fresh_ranges:
        if ing >= rang[0] and ing <= rang[1]:
            fresh=True
            break
    if fresh:
        fresh_count += 1

print(f'Part1: {fresh_count}')

count_before = len(fresh_ranges)

def get_overlap(rang1, rang2):
    max_left = max(rang1[0], rang2[0])
    min_right = min(rang1[1], rang2[1])
    return max(0, min_right - max_left + 1)

def clip1(rang1, rang2):
    # clip left endpoint
    if rang1[0] >= rang2[0] and rang1[0] <= rang2[1]:
        rang1[0] = rang2[1]+1
    # clip right endpoint
    if rang1[1] >= rang2[0] and rang1[1] <= rang2[1]:
        rang1[1] = rang2[0]-1
    
#print(f'{all_fresh}')
count_prior = 0
for rang in fresh_ranges:
    count_prior += (rang[1]-rang[0]+1)

for i in range(len(fresh_ranges)):
    for j in range(0, len(fresh_ranges)):
        if i == j:
            continue
        clip1(fresh_ranges[i],fresh_ranges[j])

count_post = 0
for rang in fresh_ranges:
    if rang[1] >= rang[0]:
        count_post += (rang[1]-rang[0]+1)
print(f'{fresh_ranges}')
print(f'Before clipping overlaps: {count_prior}')
print(f'Part 2: {count_post}')
# 400425464282594 is too high
# 343832745872666 is too low
# 351622095487099 is too high
# 345821388687084 is just right