#!/usr/bin/env python3

#filename = 'day04_test.txt'
filename = 'day04_part1.txt'

maze = []

with open(filename, 'r') as f:
    for line in f:
        maze.append(list(line.strip()))

def get_accessible(maze):
    num_accessible = 0
    for row in range(len(maze)):
        for col in range(len(maze[row])):
            if maze[row][col] != '@':
                print('.', end="")
                continue
            num_adj = 0
            for dr in [-1, 0, 1]:
                if row + dr < 0 or row + dr >= len(maze):
                    continue
                for dc in [-1, 0, 1]:
                    if dr == 0 and dc == 0:
                        continue
                    if col + dc < 0 or col + dc >= len(maze[row+dr]):
                        continue
                    if maze[row+dr][col+dc] == '@':
                        num_adj += 1
            if num_adj < 4:
                num_accessible += 1
                print('x',end="")
            else:
                print('@', end="")
        print("")
    return num_accessible

def remove_accessible(maze):
    num_accessible = 0
    accessible = []
    for row in range(len(maze)):
        for col in range(len(maze[row])):
            if maze[row][col] != '@':
                print('.', end="")
                continue
            num_adj = 0
            for dr in [-1, 0, 1]:
                if row + dr < 0 or row + dr >= len(maze):
                    continue
                for dc in [-1, 0, 1]:
                    if dr == 0 and dc == 0:
                        continue
                    if col + dc < 0 or col + dc >= len(maze[row+dr]):
                        continue
                    if maze[row+dr][col+dc] == '@':
                        num_adj += 1
            if num_adj < 4:
                num_accessible += 1
                print('x',end="")
                accessible.append((row, col))
            else:
                print('@', end="")
        print("")
    for (r,c) in accessible:
        maze[r][c] = '.'
    return num_accessible

        

print (f'Part1: {get_accessible(maze)}')

acc = remove_accessible(maze)
acc_tot = acc

while acc > 0:
    acc = remove_accessible(maze)
    acc_tot += acc
    print (f'{acc}')

print(f'Part2: {acc_tot}')