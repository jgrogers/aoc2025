#!/usr/bin/env python3

#filename = "day01_test.txt"
filename = "day01_part1.txt"

def get_motion(cmd):
    amount = int(cmd[1:])
    if cmd[0] == 'L':
        #        print(f'left by {amount}')
        return -amount
    else:
        #print(f'right by {amount}')
        return amount

def part1(filename):
    dial_state=50
    zero_count = 0
    with open(filename, "r") as file:
        for line in file:
            delta = get_motion(line.strip())
            dial_state_prev = dial_state
            dial_state += delta
            while dial_state < 0:
                dial_state += 100
            while dial_state > 99:
                dial_state -= 100
            print(f'{line} {dial_state_prev} : {delta} : {dial_state}')
    #        print(f'Dial state: {dial_state}')
            if dial_state == 0:
                print('Increment!')
                zero_count += 1
    return zero_count
def count_zero_crossings_and_update(prev, motion):
    zero_crossings = 0
    while motion > 100:
        zero_crossings += 1
        motion -= 100
    while motion < -100:
        zero_crossings += 1
        motion += 100
    next_val = prev + motion
    if next_val >= 100:
        zero_crossings += 1
        next_val -= 100
    elif next_val < 0:
        if prev > 0:
            zero_crossings += 1
        next_val += 100
    elif next_val == 0:
        zero_crossings += 1
    return zero_crossings, next_val
    
def part2(filename):
    dial_state=50
    zero_count = 0
    with open(filename, "r") as file:
        for line in file:
            delta = get_motion(line.strip())
            dial_state_prev = dial_state
            new_zeroc, dial_state = count_zero_crossings_and_update(dial_state_prev, delta)
            zero_count += new_zeroc

            print(f'{line.strip()} {dial_state_prev} : {delta} : {dial_state} : {new_zeroc} -> {zero_count}')
    return zero_count

#print (f'Number of zero hits, part1: {part1(filename)}')
print (f'Number of zero hits, part2: {part2(filename)}')

