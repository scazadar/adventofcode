#!/usr/bin/env python3
#Imports
import time
import math

#Zeit Start
start = time.time()

#Main

def getRange(cmds):
    d = 0

    for x,cmd in enumerate(cmds):
        i = pattern.index(cmd)
        li = pattern.index(cmds[x-1]) if x > 0 else 0

        if(i > li):
            d += i - li
        else:
            d += i + (len(pattern) - li)
    return d


pattern = tuple(['r','o','y','g','b','v'])

cmds = tuple([cmd.strip() for cmd in open("inputs/day2").read()])
print(f"Part 1: {getRange(cmds)}")

cmds = [p for p in ['r','v','b','g','y','o'] for _ in range(cmds.count(p))]
print(f"Part 2: {getRange(cmds)}")

#Zeit Ende
ende = time.time()
print('Zeit:   {:.3f}s'.format(ende-start))