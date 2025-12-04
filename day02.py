#!/usr/bin/env python3
import math

#filename = 'day02_test.txt'
filename = 'day02_part1.txt'

ranges = []

with open(filename, 'r') as f:
    for line in f:
        raw = [x.strip() for x in line.split(',')]
        rang = [x.split('-') for x in raw]
        ranges += [(int(a[0]),int(a[1])) for a in rang]
print(f'{ranges}')

def check_part1(num):
    num_digits = math.floor(math.log10(num))+1
    if num_digits %2 == 0:
        return False #Odd # digits
    half_digits = num_digits / 2
    upper = math.floor(num / math.pow(10, half_digits))
    lower = num - math.floor(upper * math.pow(10, half_digits))
    return upper == lower

def do_it(checkfun):
    tot = 0
    for rang in ranges:
        print(f'{rang}')
        (a, b) = rang
        
        for num in range(a, b+1):
            if checkfun(num):
                tot += num
                print(f'{num}')
    return tot

def check_partition(s, parts):
    patternlen = math.floor(len(s) / parts)
    parts = [s[i:i+patternlen] for i in range(0, len(s), patternlen)]
    for i in range(1,len(parts)):
        if parts[i] != parts[0]:
            return False
    return True

def check_part2(num):
    s = str(num)
    num_digits = len(s)
    
    partition = 2
    while math.floor(num_digits / partition) >=1:
        if num_digits % partition == 0:
            if check_partition(s, partition):
                return True
        partition += 1
    return False

#print (f'Part1 : {do_it(check_part1)}')
print (f'Part2 : {do_it(check_part2)}')


