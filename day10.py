#!/usr/bin/env python3

import numpy as np
import math
import copy
#filename = "day10_test.txt"
filename = "day10_part1.txt"

def load(filename):
    machines = []
    with open(filename, "r") as file:
        for line in file:
            toks = line.strip().split(' ')
            goal = [True if c == '#' else False for c in list(toks[0].strip("[]"))]
            buttons = [[int(c) for c in t.strip('()').split(',')] for t in toks[1:-1]]
            joltages = [int(c) for c in toks[-1].strip('{}').split(',')]
            machines.append({'goal':goal, 'buttons':buttons, 'joltages':joltages})
        return machines
    
machines = load(filename)

def press_button(state, button):
    newstate = copy.deepcopy(state)
    for b in button:
        if newstate[b]:
            newstate[b] = False
        else:
            newstate[b] = True
    return newstate


def dfs_minimum_press_search(state, goal, buttons, last_button=None, depth=0):
    if state == goal:
        return depth
    for button in buttons:
        if last_button is not None and button == last_button:
            continue
        newstate = press_button(state, button)
        dfs_minimum_press_search(newstate, goal, buttons, button, depth+1)

def minimum_press_search(state, goal, buttons):
    work_queue = [] # (press_count, state)
    work_queue.append((0, state))
    while len(work_queue) != 0:
        (presses, curstate) = work_queue.pop(0)
        if curstate == goal:
            print(f'{presses}')
            return presses
        for button in buttons:
            nextstate = press_button(curstate, button)
            work_queue.append((presses+1, nextstate))

    

def part1(machines):
    total_presses = 0
    for i, machine in enumerate(machines):
        print(f'Machine{i}')

        state = [False for _ in machine['goal']]
        total_presses += minimum_press_search(state, machine['goal'], machine['buttons'])
    return total_presses
print(f'Finding presses for {len(machines)} machines')
print(f'Part 1: {part1(machines)}')



