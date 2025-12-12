#!/usr/bin/env python3
import numpy as np
import math
#filename = "day11_test.txt"
#filename = "day11_test2.txt"
filename = "day11_part1.txt"

def load(filename):
    machines = {} 
    with open(filename, "r") as file:
        for line in file:
            nodes = line.strip().split(' ')
            node = nodes[0][0:-1]
            outps = nodes[1:]
            machines[node] = outps
        return machines

def count_paths(machines, path):
    current_node = path[-1]
    if current_node == 'out':
        return 1
    else:
        path_count = 0
        for con in machines[current_node]:
            if con in path:
                continue
            path_count += count_paths(machines, [*path, con])
        return path_count

# Assume there arent any loops?

def count_paths_with_limits(machines, path, goal, dont_visit=[]):
    current_node = path[-1]
    if current_node == goal:
        return 1
    else:
        path_count = 0
        for con in machines[current_node]:
            if con in path or con in dont_visit:
                continue # Don't loop, don't visit blocked node
            path_count += count_paths_with_limits(machines, [*path, con], goal, dont_visit)
        return path_count
memoized = {}
def count_paths_with_limits2(machines, node, goal, dont_visit=[]):
    global memoized
    if node == goal:
        return 1
    else:
        path_count = 0
        for con in machines[node]:
            if con in dont_visit:
                continue # don't visit blocked node
            if con in memoized.keys():
                this_con_count = memoized[con]
            else:
                this_con_count = count_paths_with_limits2(machines, con, goal, dont_visit)
                print(f'Memoizing count from {con} to {goal} is {this_con_count}')
                memoized[con] = this_con_count
            path_count += this_con_count
        return path_count
def reverse_machines(machines):
    rmachines = {}

    for k,v in list(machines.items()):
        for vv in v:
            if vv not in rmachines:
                rmachines[vv] = []
            if k not in rmachines[vv]:
                rmachines[vv].append(k)
    return rmachines
def count_paths_think_backwards(machines, node, goal, dont_visit=[]):
    print(f'Looking for paths from {node} to {goal} which avoid {dont_visit}')
    rmachines = reverse_machines(machines)
    #print(rmachines)
    #print(machines)
    paths = {}
    open = []
    next_open = []
    paths[goal] = 1
    for con in rmachines[goal]:
        if con in dont_visit:
            continue
        if con not in open:
            open.append(con)
##    for con in rmachines[goal]:
#        if con in dont_visit:
#            continue
#        print(f'looking at {con}')
#        #paths[con] = count_paths_with_limits2(machines, con, goal, dont_visit) # get and memoize the one step option paths. these are probably all 1
#        paths[con] = count_paths_with_limits(machines, [con], goal, dont_visit) # get and memoize the one step option paths. these are probably all 1
#        for ccon in rmachines[con]:
#            if ccon in dont_visit:
#                continue
#            if ccon not in open:
#                open.append(ccon) # Add them to the work queue
    while len(open) != 0:
        print(paths)
        for test in open:
            print(f'Working on {test}')
            # See if we can work on it - all of its connections are found, else put it on the new open list
            path_count = 0
            all_solved = True
            for con in machines[test]:
                if con in dont_visit:
                    continue
                if not con in paths.keys():
                    all_solved = False
                    print(f'Looking at {test}: Dont yet know path count through {con}')
                    if con not in next_open:
                        next_open.append(con)
                else:
                    path_count += paths[con]
            if all_solved:
                print(f'Now know all paths from {test} = {path_count}')
                paths[test] = path_count
                if test == node:
                    return path_count
                for ccon in rmachines[test]:
                    if ccon not in paths.keys():
                        if ccon not in next_open:
                            print(f'Adding unsolved node {ccon} which now has one of its dependents {test} ready')
                            next_open.append(ccon)
            else:
                if test not in next_open:
                    next_open.append(test)

        print(f'Next open size is {len(next_open)}, last open size was {len(open)}')
        open = next_open
        next_open = []
    print(f'No paths from {node} to {goal} with constraints avoid {dont_visit}')
    return 0 


def part1(machines):
    #return count_paths(machines, ['you'])
    #return count_paths_with_limits2(machines, 'you', 'out', [])
    return count_paths_think_backwards(machines, 'you', 'out', [])

def part2(machines):
    #return count_paths_with_visit(machines, ['svr'])
    #return count_paths(machines, ['svr'])
    #return count_paths_with_limits(machines, ['svr'], 'fft', ['dac', 'out'])
    #return count_paths_with_limits(machines, ['svr'], 'dac', ['fft', 'out'])
    #return count_paths_with_limits(machines, ['dac'], 'fft', ['svr', 'out'])
    svrdac = count_paths_think_backwards(machines, 'svr', 'dac', ['fft', 'out'])
    svrfft = count_paths_think_backwards(machines, 'svr', 'fft', ['dac', 'out'])
    fftdac = count_paths_think_backwards(machines, 'fft', 'dac', ['svr', 'out'])
    dacfft = count_paths_think_backwards(machines, 'dac', 'fft', ['svr', 'out'])
    dacout = count_paths_think_backwards(machines, 'dac', 'out', ['svr', 'fft'])
    fftout = count_paths_think_backwards(machines, 'fft', 'out', ['svr', 'dac'])
    # paths can go svr - fft - dac - out = srvfft * fftdac * dacout
    # and svr - dac - fft - out = svrdac * dacfft * fftout
    print(f'svr-!fft-dac: {svrdac} svr-!dac-fft: {svrfft} fft-!svr-dac: {fftdac} dac-!svr-fft: {dacfft} dac-!fft-out: {dacout} fft-!dac-out: {fftout}')
    print(f'svr-dac-fft-out: {svrdac*dacfft*fftout}, svr-fft-dac-out: {svrfft*fftdac*dacout}')
    return svrdac*dacfft*fftout + svrfft*fftdac*dacout

def part1_fromgoal(machines, start, goal):
    rmachines = reverse_machines(machines)
    # Nodes that reach goal with length 1 path are the ones in rmachines[goal]
    # Nodes that reach goal with length 2 path are the ones in rmachines[rmachines[goal]] and their number of ways of getting there are the duplicity
    pass


machines = load(filename)
#print(f'Part 1: {part1(machines)}')
print(f'Part 2: {part2(machines)}')