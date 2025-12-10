#!/usr/bin/env python3
import numpy as np

#filename = "day06_test.txt"
filename = "day06_part1.txt"
import re

def part2(filename):
    lines = []
    with open(filename, "r") as file:
        for line in file:
            lines.append(list(line.rstrip('\n')))
    print(f'{lines}')
    arr = np.array(lines)
    arrt = np.transpose(arr)
#    print(f'{arrt}')
    (rows,cols) = np.shape(arrt)
    val = 0
    operation = '-'
    operands = []
    for r in range(rows):
        operand = ''
        for c in range(cols-1):
            operand += arrt[r][c]
        if operand.strip() == '':
            if operation == '*':
                val += np.prod(operands)
            elif operation == '+':
                val += np.sum(operands)
            else:
                print(f'Undefined operation {operation}')
            print(f'{val}')
            operands = []
        else:
            operand = int(operand)
            operands.append(operand)
            if arrt[r][-1] != ' ':
                operation = arrt[r][-1]
            print(f'{operand}, {operation}')
            if r == rows-1:
                if operation == '*':
                    val += np.prod(operands)
                elif operation == '+':
                    val += np.sum(operands)
                else:
                    print(f'Undefined operation {operation}')
                print(f'{val}')
                operands = []

    

    return val


 
def part1(filename):
    inputs = []
    operations = []
    with open(filename, "r") as file:
        for line in file:
            inp = re.sub(r'\s+', ' ', line).strip()
            inp_tokens = inp.split(" ")
            if inp_tokens[0] == '*' or inp_tokens[0] == '+':
                operations = inp_tokens
            #that was also the last line so should be ok
            else:
                inputs.append([int(x) for x in inp_tokens])

    # Now, need to transpose inputs

    inp_arr = np.array(inputs)
    input_vals = np.transpose(inp_arr)

    tot = 0
    def mulop(v):
        return np.prod(v)
    def addop(v):
        return np.sum(v)

    for i in range(len(operations)):
        if operations[i] == '*':
            tot += mulop(input_vals[i,:])
        else:
            tot += addop(input_vals[i,:])
    return tot

#print(f'Part1: {part1(filename)}')
print(f'Part2: {part2(filename)}')
