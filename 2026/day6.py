#!/usr/bin/env python3
#Imports
import time
import math

#Zeit Start
start = time.time()

#Main
conns = {line.strip().split("-")[0]:set(line.strip().split("-")[1].split(",")) for line in open("inputs/day6").readlines()}
joinedConns = dict()

for key in conns:
    if not key in joinedConns.keys():
        joinedConns.setdefault(key,conns[key]) 
    else:
        joinedConns[key].update(conns[key])

    for l in conns[key]:
        joinedConns[l].add(key) if l in joinedConns.keys() else joinedConns.setdefault(l,set([key]))

sqrsize = int(math.sqrt(len(joinedConns)))
maxsteps = int(sqrsize / 2) * 2 

def getDist(startLight):
    dist = {startLight: 0}
    q = [startLight]
    while q:
        light = q.pop(0)
        for l in joinedConns[light]:
            if l not in dist:
                dist[l] = dist[light] + 1
                q.append(l)
    return dist

points = None
for con in [_ for _ in joinedConns if len(joinedConns[_]) == 2]:
    dist = getDist(con)
    found = set([l for l in dist if dist[l] == maxsteps])
    points = found if not points else points & found

print(f"Part 1: {list(points)[0]}")
   
        

#Zeit Ende
ende = time.time()
print('Zeit:   {:.3f}s'.format(ende-start))