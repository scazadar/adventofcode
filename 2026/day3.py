#!/usr/bin/env python3
#Imports
import time
import math

#Zeit Start
start = time.time()

#Main




lines = tuple([line.strip() for line in open("inputs/day3").readlines()])

ps = []
# (y,x)
for i in range(1,len(lines)):
    ps.append([(0,0),(0,i),(i,0),(i,i)])
    
cs = 0
for y,_ in enumerate(lines):
    for x,c in enumerate(lines[y]):
        poslen = len(lines[y]) - x if len(lines) - y > len(lines[y]) - x else len(lines) - y
        for s in ps[:poslen-1]:
            if set([lines[y1 + y][x1 + x] for y1, x1 in s]) == {'#'}:
                cs += 1
    
print(f"Part 1: {cs}")

ps = []
# (y,x)
for i in range(1,len(lines)):
    ps.append([(0,0),(0,i),(i,0),(i,i)])


#Zeit Ende
ende = time.time()
print('Zeit:   {:.3f}s'.format(ende-start))