#!/usr/bin/env python3

import numpy as np
import math
import copy
from scipy.optimize import linprog
from scipy.optimize import milp
from scipy.optimize import LinearConstraint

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

def press_button_joltage(joltage, button):
    new_joltage = copy.deepcopy(joltage)
    for i in button:
        new_joltage[i] += 1
    return new_joltage

def dfs_minimum_press_search_single(state, goal, buttons, depth=0) -> int:
    if state == goal:
        return depth
    for button in buttons:
        newstate = press_button(state, button)
        dfs_minimum_press_search_single(newstate, goal, buttons[1:], depth+1)
    return -1

def minimum_press_search_order_invariant(state, goal, buttons, num_pressed=0) -> int:
    # Try all combinations of buttons - order doesnt matter
    if state == goal:
        return num_pressed
    else:
        if len(buttons) == 0:
            return -1
        if len(buttons) == 1:
            next_state_pressed = press_button(state, buttons[0])
            return minimum_press_search_order_invariant(next_state_pressed, goal, [], num_pressed+1)

        button, rest = buttons[0], buttons[1:]
        next_state_pressed = press_button(state, button)
        press_val = minimum_press_search_order_invariant(next_state_pressed, goal, rest, num_pressed+1)
        not_press_val = minimum_press_search_order_invariant(state, goal, rest, num_pressed)
        if press_val == -1:
            return not_press_val
        elif not_press_val == -1:
            return press_val
        else:
            return min(press_val, not_press_val)

def minimum_press_search_order_invariant_joltage2(goal_joltage, buttons) -> int:
    # This is a linear program! No, it is a milp!
    A_eq = np.zeros((len(goal_joltage), len(buttons)))
    weights = np.ones((len(buttons)))
    for col, button in enumerate(buttons):
        for v in button:
            A_eq[v][col] = 1
    b_eq = np.array(goal_joltage)

#    print(f'{A_eq}')
#    print(f'{weights}')

    #res = linprog(weights, A_ub=None, b_ub=None, A_eq=A_eq, b_eq=b_eq)
    constraint = LinearConstraint(A_eq, b_eq, b_eq)
    all_integers = np.ones((len(buttons)))
    res = milp(weights, integrality=all_integers, constraints=constraint)
    print(f'Res: {res.x} val: {res.fun}, valid: {res.success}')
    return int(res.fun)

def minimum_press_search_order_invariant_joltage(joltage, goal_joltage, buttons, num_pressed=0) -> int:
    # Try all combinations of buttons - order doesnt matter
    def pressing_will_help(button):
        nonlocal joltage
        nonlocal goal_joltage
        for i in button:
            if joltage[i] > goal_joltage[i]-1:
                return False
        return True
    print(f'Joltage: {joltage}, goal: {goal_joltage}, button_options remaining: {len(buttons)}')
    if joltage == goal_joltage:
        return num_pressed
    else:
        # Try pressing and not pressing each button again if it will help
        best_val = -1
        buttons_without = copy.deepcopy(buttons)
        while len(buttons_without) != 0:
            buttons_with = copy.deepcopy(buttons_without)
            button = buttons_without.pop(0)

            if pressing_will_help(button):
                next_joltage_pressed = press_button_joltage(joltage, button)
                press_val = minimum_press_search_order_invariant_joltage(next_joltage_pressed, goal_joltage, buttons_with, num_pressed+1)
                not_press_val = minimum_press_search_order_invariant_joltage(joltage, goal_joltage, buttons_without, num_pressed)
                if press_val != -1:
                    if not_press_val == -1 or press_val < not_press_val:
                        if best_val == -1 or press_val < best_val:
                            best_val = press_val
                if not_press_val != -1:
                    if press_val == -1 or not_press_val < press_val:
                        if best_val == -1 or not_press_val < best_val:
                            best_val = not_press_val
        return best_val

def minimum_press_search(state, goal, buttons) -> int:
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
    return -1

    

def part1(machines):
    total_presses = 0
    for i, machine in enumerate(machines):
        print(f'Machine {i} / {len(machines)}')

        state = [False for _ in machine['goal']]
        #total_presses += minimum_press_search(state, machine['goal'], machine['buttons'])
        #total_presses += dfs_minimum_press_search_single(state, machine['goal'], machine['buttons'])
        total_presses += minimum_press_search_order_invariant(state, machine['goal'], machine['buttons'])
    return total_presses

def part2(machines):
    total_presses = 0
    for i, machine in enumerate(machines):
        print(f'Machine {i} / {len(machines)}')

        #total_presses += minimum_press_search_order_invariant_joltage(joltage, machine['joltages'], machine['buttons'])
        total_presses += minimum_press_search_order_invariant_joltage2(machine['joltages'], machine['buttons'])
    return total_presses

#print(f'Finding presses for {len(machines)} machines')
#print(f'Part 1: {part1(machines)}')
print(f'Part 2: {part2(machines)}')


#19523 too low