#!/usr/bin/env python3
import numpy as np
import math
#filename = "day09_test.txt"
filename = "day09_part1.txt"

def load(filename):
    tiles = []
    with open(filename, "r") as file:
        for line in file:
            [a,b] = line.strip().split(',')
            tiles.append((int(a),int(b)))
        return tiles

def area(t1, t2):
    [x1,y1] = t1
    [x2,y2] = t2
    dx = abs(x2-x1) + 1
    dy = abs(y2-y1) + 1
    return dx * dy
    
def is_inside(tiles, i, j, k):
    tix, tiy = tiles[i]
    tjx, tjy = tiles[j]
    tkx, tky = tiles[k]
    xmin = min(tix, tjx)
    xmax = max(tix, tjx)
    ymin = min(tiy, tjy)
    ymax = max(tiy, tjy)
    return tkx > xmin and tkx < xmax and tky > ymin and tky < ymax

def is_crossing(tiles, i, j, k):
    tix, tiy = tiles[i]
    tjx, tjy = tiles[j]
    tkx, tky = tiles[k]
    tkxp1,tkyp1 = tiles[k+1] if k < len(tiles)-1 else tiles[0]
    xmin = min(tix, tjx)
    xmax = max(tix, tjx)
    ymin = min(tiy, tjy)
    ymax = max(tiy, tjy)
    if tkx > xmin and tkx < xmax and tkxp1 > xmin and tkxp1 < xmax: # The line is within the x range
        if (tky < ymin and tkyp1 > ymax) or (tky > ymax and tkyp1 < ymin): 
            return True
    elif tky > ymin and tky < ymax and tkyp1 > ymin and tkyp1 < ymax:
        if (tkx < xmin and tkxp1 > xmax) or (tkx > xmax and tkxp1 < xmin):
            return True
    return False 


def part1(tiles):
    max_area = None

    for i in range(len(tiles)):
        for j in range(i+1, len(tiles)):
            a = area(tiles[i], tiles[j])
            #print(f'{tiles[i]} x {tiles[j]} => {a}')
            if max_area is None or max_area < a:
                max_area = a
    return max_area

    
tiles = load(filename)
print(f'Part1: {part1(tiles)}')

def check_all_adj(tiles):
    for i in range(len(tiles)):
        (x,y) = tiles[i]
        #print(f'Checking {i} = {x,y}')
        (xn, yn) = tiles[i+1] if i < len(tiles)-1 else tiles[0]
        (xp, yp) = tiles[i-1] if i > 0 else tiles[-1]
        if x != xn and y != yn:
            print(f'Breaks on {i}+ : {x,y} -> {xn,yn}')
        if x != xp and y != yp:
            print(f'Breaks on {i}- : {xp, yp} -> {x,y}')
        #if x == xp or y == yp and x == xn or y == yn:
        #    print(f'{i} passes')

#OK this works, the whole thing is one bigg loop
#check_all_adj(tiles)

# Invariants for a pair that forms a red/green rectangle:
# 1) All other corners will lie on the boundary or be outside of the rectangle (easy O(n) check for each pair)
# 1a) corollary - there are no holes fully enclosed in the rectangle. There could be holes that pass completely through the rectangle though?
# 2b) corollary - can the shape intersect itself? I dont think it can
# 2) all corners between the pair will have the inside winding order / be convex? Is this true?
# 3) The pair will have to be red so I don't have to look along edges 
# 4) the following vertex will have to go past the starting vertex
# 5) No edges will cross this rectangle
# Strategy - scan through until the turning direction changes left -> right or right-> left and this will be a change in convexity. 
def turning_direction(tiles, i):
    (x,y) = tiles[i]
    (xn, yn) = tiles[i+1] if i < len(tiles)-1 else tiles[0]
    (xp, yp) = tiles[i-1] if i > 0 else tiles[-1]
    dxp = x-xp
    dyp = y-yp
    dxn = xn-x
    dyn = yn-y
    cp = dxp * dyn - dyp*dxn
#    print(f'{dxp} {dyp} {dxn} {dyn} {cp}')
    return cp > 0
    # 2 cases, either dxp == 0 dyp !=0 and dxn != 0 dyn ==0 or dxp != 0 dyp ==0 and dyn != 0
    typexy = dxp == 0 and dxn != 0
    typeyx = dyp == 0 and dyn != 0
    assert not (typexy and typeyx)
    assert typexy or typeyx
    if typexy:
        # Going along the x direction and then the y direction, signs should match for cw turn
        return dyp > 0 and dxn > 0 or dyp < 0 and dxn < 0
    elif typeyx:
        return dxp > 0 and dyn > 0 or dxp < 0 and dyn < 0
def part2_try2(tiles):
    # Process points in order
    # Process the other points also 
    # Keep bounds on the dx and dy as we go through the points
    # constraints are applied with each point
    # a convex corner adds a 
    # a concave corner adds a 
    max_area = None
    for i in range(len(tiles)):
        (xi,yi) = tiles[i]
        xmin = None
        ymin = None
        xmax = None
        ymax = None # Convex constraints based on points j processed
        for j in range(i+1, len(tiles)):
            (xj,yj) = tiles[j]
            (xjm1,yjm1) = tiles[j-1]
            if xmin is not None and xj < xmin or xmax is not None and xj > xmax or ymin is not None and yj < ymin or ymax is not None and yj > ymax:
                continue # Point can't be the other corner from point i - it is outside of established bounds
            dx = xj - xjm1
            dy = yj - yjm1
            if turning_direction(tiles, j): #Convex 
                if dx == 0:
                    if dy < 0:
                        pass
                    else:
                        pass
                else:
                    if dy < 0:
                        pass
                    else:
                        pass
            else: # Not convex
                if dx == 0:
                    if dy < 0:
                        xmin = xj
                    else:
                        xmax = xj
                else: # dy == 0
                    if dx < 0:
                        ymin = yj
                    else:
                        ymax = yj
            
            for k in range(len(tiles)):
                kp1 = k + 1
                if kp1 > len(tiles) -1:
                    kp1 = 0
                # Check edge km1 to k
                # Invariant condition for i and j to be a valid rectangle:
                # point i and point j have to be on the inside of line from k to kp1
                # on the interval of k to kp1
                (xk,yk) = tiles[k]
                (xkp1,ykp1) = tiles[k+1]
                dx = xkp1 - xk
                dy = ykp1 - yk
                if dx == 0:

                dxi = xi - xk
                dyi = yi - yk
                dxj = xj - xk
                dyj = yj - yk
                # Cross product 


    return max_area
def part2(tiles):
    max_area = None
    candidates = []
    print(f'Possible candidates size before: {len(tiles) * (len(tiles)-1)}')
    for i in range(len(tiles)):
#        print(f'start: {i} is {tiles[i]}')
        for j in range(i+1, len(tiles)):
#            print(f'candidate end: {j} is {tiles[j]}')
#            if turning_direction(tiles, j) == False:
##                print(f'Turning condition check failed')
#                continue #break
            invariant_1_no_inside = True
            # Check all other corners to make sure they don't fall within this rectangle
            for k in range(len(tiles)):
                if i == k or j == k:
                    continue
                if is_inside(tiles, i, j, k):
                    invariant_1_no_inside = False
#                    print(f'Invariant 1 condition failed with {k} = {tiles[k]}')
                    break
            if invariant_1_no_inside:
                #this is a candidate with invariant1
                candidates.append((area(tiles[i], tiles[j]), i, j))
    candidates.sort(reverse=True)
    print(f'Candidates size after invariant condition 1 check: {len(candidates)}')
    candidates2 = []
    for candidate in candidates:
        (a, i, j) = candidate
        invariant_2_no_crosses = True
        for k in range(len(tiles)):
            if i == k or j == k:
                continue
            if is_crossing(tiles, i, j, k):
                #print(f'Tile {k} crosses {i} {j}')
                invariant_2_no_crosses = False
                break
        if invariant_2_no_crosses:
            candidates2.append(candidate)

    print(f'Candidates size after invariant condition 2 check: {len(candidates2)}')
    return candidates2[0][0]
        # Check invariant condition - no edge crosses 
    #print(candidates)
#        for j in range(i+1, len(tiles)):
#            a = area(tiles[i], tiles[j])
#            #print(f'{tiles[i]} x {tiles[j]} => {a}')
#            if max_area is None or max_area < a:
#                max_area = a
    return max_area


print(f'Part2: {part2(tiles)}')
# 1597246662 too high
# 1478326656 too high
# 1333728 too low