#!/usr/bin/env python3
#Imports
import time
import math
import copy

#Zeit Start
start = time.time()

#Main
i = [line.strip() for line in open("inputs/day10.sample").readlines()]


def getRegions():
    regions = []

    robots = []
    region = []
    y = 0
    for _ in i:
        if(_ == ''):
            regions.append([region,robots])
            region=[]
            robots=[]
            y = 0
        else:
            for x,val in enumerate(_):
                if(val == '@'):
                    # y,x,steps,visited
                    robots.append((y,x,0,[]))
            y += 1
            region.append(_)
    else:
        regions.append([region,robots])
    
    return copy.deepcopy(regions)

instructions_sums = []
directions = [(-1,0),(0,1),(1,0),(0,-1)]

for region in getRegions():
    instructions = []
    while len(region[1]) > 0:
        robot = region[1].pop(0)
        robot[3].append((robot[0],robot[1]))
        for d in directions:
            nxt = region[0][robot[0] + d[0]][robot[1] + d[1]]
            if(nxt == '.' and (robot[0] + d[0],robot[1] + d[1]) not in robot[3]):
                region[1].append((robot[0] + d[0],robot[1] + d[1],robot[2]+1,robot[3]))
            elif(nxt == 'S'):
                instructions.append(robot[2]+1)
                region[1] == []
    instructions_sums.append(sum(instructions))

print(f"Part 1: {math.prod(instructions_sums)}")


# Part 2
""" instructions_sums = []

for region in getRegions():
    instructions = []
    while len(region[1]) > 0:
        robot = region[1].pop(0)
        robot[3].append((robot[0],robot[1]))
        for d in directions:
            nxt = region[0][robot[0] + d[0]][robot[1] + d[1]]
            if(nxt == '.' and (robot[0] + d[0],robot[1] + d[1]) not in robot[3]):
                region[1].append((robot[0] + d[0],robot[1] + d[1],robot[2]+1,robot[3]))
            elif(nxt == 'S'):
                instructions.append(robot[2]+1)
                #region[1] == []
    instructions_sums.append(sum(instructions))

print(f"Part 2: {math.prod(instructions_sums)}") """



#Zeit Ende
ende = time.time()
print('Zeit:   {:.3f}s'.format(ende-start))