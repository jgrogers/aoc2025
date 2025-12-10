#!/usr/bin/env python3
import numpy as np

#filename = "day07_test.txt"
filename = "day07_part1.txt"

def load(filename):
    lines = []
    with open(filename, "r") as file:
        for line in file:
            lines.append(list(line.rstrip('\n')))
        manifold = np.array(lines)
        return manifold

def s_coordinates(manifold):
    (rows,cols) = np.shape(manifold)
    for r in range(rows):
        for c in range(cols):
            if manifold[r][c] == 'S':
                return (r,c)

def tachyon_propagate(manifold, beams):
    '''Propagate the tachyon beams one step. Output is the next step set of beams, additional split count'''
    next_beams = []
    splits = 0
    (rows, cols) = np.shape(manifold)
    def test_add(next_beam):
        nonlocal next_beams
        if next_beam not in next_beams:
            next_beams.append(next_beam)
            return True
        else:
            return False

    for beam in beams:
        # Tachyon beams go in the rows direction
        (r,c) = beam
        if r+1 < rows:
            if manifold[r+1][c] == '.': #Open space
                test_add((r+1, c))
            elif manifold[r+1][c] == '^': # Splitter
                one_added = False
                if c+1 < cols: #Split right
                    if test_add((r+1, c+1)):
                        one_added = True
                if c-1 >= 0: #Split left
                    if test_add((r+1, c-1)):
                        one_added = True
                if one_added:
                    splits += 1
    return next_beams, splits
def tachyon_many_worlds(manifold, beams):
    ''' Now do the many worlds thing for part 2. Beams now include how many timelines got to that beam'''
    next_beams = {} 
    timelines = 0
    (rows, cols) = np.shape(manifold)
    def test_add(next_beam):
        nonlocal next_beams
        (r,c), t = next_beam
        if (r,c) in next_beams.keys():
            next_beams[(r,c)] += t
        else:
            next_beams[(r,c)] = t
    def count_timelines(beams):
        tc = 0
        for t in beams.values():
            tc += t
        return tc

    for beam_key in beams.keys():
        # Tachyon beams go in the rows direction
        (r,c) = beam_key
        t = beams[beam_key]
        if r+1 < rows:
            if manifold[r+1][c] == '.': #Open space
                test_add(((r+1, c), t))
            elif manifold[r+1][c] == '^': # Splitter
                if c+1 < cols: #Split right
                    test_add(((r+1, c+1), t))
                if c-1 >= 0: #Split left
                    test_add(((r+1, c-1), t))
    if len(next_beams.keys()) == 0:
        timelines = count_timelines(beams)
    else:
        timelines = count_timelines(next_beams)
    return next_beams, timelines


manifold=load(filename)
print(f'{manifold}')
beams = [s_coordinates(manifold)]
splits = 0
while len(beams) > 0:
    beams, next_splits = tachyon_propagate(manifold, beams)
    splits += next_splits

print(f'Part 1: {splits}')

beams = {s_coordinates(manifold): 1}
timelines =0
while len(beams.keys()) > 0:
    beams, timelines = tachyon_many_worlds(manifold, beams)
    print(f'{timelines}')

print(f'Part 2: {timelines}')