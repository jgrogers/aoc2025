#!/usr/bin/env python3
import numpy as np
import math
filename = "day12_test.txt"
#filename = "day12_input.txt"

def load(filename):
    presents = {} 
    jobs = []
    with open(filename, "r") as file:
        lines = []
        for line in file:
            lines.append(line.strip())
        for i in range(6):
            ind = int(lines[i*5]).strip(':')
            r1 = list(lines[i*5+1])
            r2 = list(lines[i*5+2])
            r3 = list(lines[i*5+3])
            p = np.array([[r1],[r2],[r3]])
            print(p)
            presents[ind] = p
        for line in lines[30:]:
            toks = line.split(':')
            shapestr = toks[0].split('x')
            shape = (int(shapestr[0]), int(shapestr[1]))
            counts = toks[1].split(' ')
            countsint = [int (c) for c in counts]
            job = {'shape':shape, 'counts':countsint}
            jobs.append(job)


        return presents, jobs

presents,jobs = load(filename)

print(presents)

print(jobs)