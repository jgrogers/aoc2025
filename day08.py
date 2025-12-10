#!/usr/bin/env python3
import numpy as np
import math
#filename = "day08_test.txt"
filename = "day08_part1.txt"

def load(filename):
    boxes = []
    with open(filename, "r") as file:
        for line in file:
            [a,b,c] = line.strip().split(',')
            boxes.append((int(a),int(b),int(c)))
        return boxes

def dist(a,b):
    (x1,y1,z1) = a
    (x2,y2,z2) = b
    dx = x1-x2
    dy = y1-y2
    dz = z1-z2
    distsq = dx*dx + dy*dy + dz*dz
    return math.sqrt(distsq)

def circuit_dist(a,b, printout=False):
    min_dist = None
    min_a = None
    min_b = None
    for aa in a:
        for bb in b:
            distv = dist(aa,bb)
            if min_dist is None or distv < min_dist:
                min_dist = distv
                min_a = aa
                min_b = bb
    if printout:
        print(f'Min dist {min_dist} achieved with {min_a} and {min_b}')
    return min_dist

circuits = {}
box_map = {}

boxes = load(filename)

# Put each box into its own circuit
for i, box in enumerate(boxes):
    box_map[box] = i
    circuits[i] = [box]

num_connections = 1000 # 1000
def part1(num_connections, boxes, circuits, box_map):
    dists = []
    for i1 in range(len(boxes)):
        for i2 in range(i1+1, len(boxes)):
            a = boxes[i1]
            b = boxes[i2]
            d = dist(a, b)

            dists.append((d, a, b))
    dists.sort()
    for i in range(num_connections):
        (d, a, b) = dists[i]
        #print(f'{d}, {a}, {b}')
        #print(f'{box_map[a]}, {box_map[b]}')
        if box_map[a] != box_map[b]: #In different circuits
            #merge them
            ckt1 = min(box_map[a], box_map[b])
            ckt2 = max(box_map[a], box_map[b])
            #print(f'Merging {ckt2} into {ckt1}')
            circuits[ckt1] += circuits[ckt2]
            for c in circuits[ckt2]:
                #print(f'Setting box {c} from circuit {box_map[c]} to circuit {ckt1}')
                box_map[c] = ckt1
            del circuits[ckt2]
#        else:
#            print(f'{a} and {b} are in same circuit, {box_map[a]}, not linking')
#    for k in circuits.keys():
#        print(f'circuit {k}: {circuits[k]}')


def part1_wrong(num_connections, circuits, box_map):
    for i in range(num_connections):
        # Make one link between circuits
        min_dist = None
        ckt1 = None
        ckt2 = None
        for c1 in circuits.keys():
            for c2 in circuits.keys():
                if c1 == c2:
                    continue
                distv = circuit_dist(circuits[c1], circuits[c2])
                if min_dist is None or distv < min_dist:
                    min_dist = distv
                    ckt1 = c1
                    ckt2 = c2
        #print(f'Merging circuit {ckt1} and {ckt2} with distsq {min_dist}')
        #For debug print:
        circuit_dist(circuits[ckt1], circuits[ckt2], printout=True)

        circuits[ckt1] = circuits[ckt1]+circuits[ckt2]
        for k in circuits[ckt1]:
            box_map[k] = ckt1
        del circuits[ckt2]
#    for k in circuits.keys():
#        print(f'circuit {k}: {circuits[k]}')

def get_prod(circuits):
    prod = 1
    s = [len(c) for c in circuits.values()]
    s.sort(reverse=True)
    for i in range(3):
        l = s[i]
        print(f'Circuit {i} has {l}')
        prod *= l
    return prod
#part1(num_connections, boxes, circuits, box_map)
#print(f'Part1: {get_prod(circuits)}')
def part2(boxes):
    for i, box in enumerate(boxes):
        box_map[box] = i
        circuits[i] = [box]
    dists = []
    for i1 in range(len(boxes)):
        for i2 in range(i1+1, len(boxes)):
            a = boxes[i1]
            b = boxes[i2]
            d = dist(a, b)

            dists.append((d, a, b))
    dists.sort()
    for i in range(len(dists)):
        (d, a, b) = dists[i]
        #print(f'{d}, {a}, {b}')
        #print(f'{box_map[a]}, {box_map[b]}')
        if box_map[a] != box_map[b]: #In different circuits
            #merge them
            ckt1 = min(box_map[a], box_map[b])
            ckt2 = max(box_map[a], box_map[b])
            #print(f'Merging {ckt2} into {ckt1}')
            circuits[ckt1] += circuits[ckt2]
            for c in circuits[ckt2]:
                #print(f'Setting box {c} from circuit {box_map[c]} to circuit {ckt1}')
                box_map[c] = ckt1
            del circuits[ckt2]
            if len(circuits) == 1:
                (xa,ya,za) = a
                (xb, yb, zb) = b
                return xa*xb

print(f'Part2: {part2(boxes)}')


