#!/usr/bin/env python3
import math

#filename = 'day03_test.txt'
filename = 'day03_part1.txt'

joltages = []

with open(filename, 'r') as f:
    for line in f:
        joltages.append(line.strip())

def get_max_jolts(line):
    maxval = 0

    for i1 in range(len(line)):
        for i2 in range(i1+1, len(line)):
            joltage = int(line[i1]+line[i2])
            if joltage > maxval:
                maxval = joltage
    return maxval

def get_max_jolts2(line):
    maxval = 0
    def check_bounds(current, digits_left):
        nonlocal maxval
        return current == '' or int(current) > math.floor(maxval / (10**digits_left))
    def max_jolts_recursion(l2, current, digits_left):
        nonlocal maxval
        if digits_left == 0:
            if int(current) > maxval:
                maxval = int(current)
            return
        #Do we need an early stopping criterion? Oh yeah...
        if not check_bounds(current, digits_left):
            return

        for i in range(len(l2)):
            max_jolts_recursion(l2[i+1:], current+l2[i], digits_left - 1)
    max_jolts_recursion(line, '', 12)
    return maxval
    

#sum = 0
#for line in joltages:
#    sum += get_max_jolts(line)
#
#
#print(f'Part1: {sum}')
sum = 0
for line in joltages:

    val = get_max_jolts2(line)
    print(f'{val}')
    sum += val

print(f'{sum}')
