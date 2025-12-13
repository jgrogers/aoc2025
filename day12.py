#!/usr/bin/env python3
import numpy as np
import math
#filename = "day12_test.txt"
filename = "day12_input.txt"

def load(filename):
    presents = {} 
    jobs = []
    with open(filename, "r") as file:
        lines = []
        for line in file:
            lines.append(line.strip())
        for i in range(6):
            ind = int(lines[i*5].strip(':'))
            r1 = [1 if c == '#' else 0 for c in list(lines[i*5+1])]
            r2 = [1 if c == '#' else 0 for c in list(lines[i*5+2])]
            r3 = [1 if c == '#' else 0 for c in list(lines[i*5+3])]
            p = np.array([r1,r2,r3])
            print(p)
            presents[ind] = p
        for line in lines[30:]:
            toks = line.split(':')
            shapestr = toks[0].split('x')
            shape = (int(shapestr[0]), int(shapestr[1]))
            counts = toks[1][1:].split(' ')
            countsint = [int (c) for c in counts]
            job = {'shape':shape, 'counts':countsint}
            jobs.append(job)


        return presents, jobs

presents,jobs = load(filename)

#print(presents)

#print(jobs)
def get_area_of_present(present):
    return np.count_nonzero(present)

def part1(presents, jobs):
    trivially_solvable = 0
    trivially_impossible = 0
    might_be_solvable = 0
    areas = [get_area_of_present(p) for p in presents]
    for j in jobs:
        (w,h) = j['shape']
        counts = j['counts']
        area_remaining_trivial = math.floor(w/3)*math.floor(h/3)
        area_remaining_minimal = w*h
        for i, c in enumerate(counts):
            area_remaining_trivial -= c #each block gets its own 3x3
            area_remaining_minimal -= areas[i] * c # somehow if we can make them all fit
        if area_remaining_trivial >= 0:
            trivially_solvable += 1
        elif area_remaining_minimal < 0:
            trivially_impossible += 1
        else:
            might_be_solvable += 1
    print(f'Trivially solvable : {trivially_solvable}, trivially impossible : {trivially_impossible}, might be solvable: {might_be_solvable}')
    return trivially_solvable


print(f'Part1: {part1(presents, jobs)}')
