#!/usr/bin/env python3
#Imports
import time
import math

#Zeit Start
start = time.time()

#Main


ids = [int(id.strip()) for id in open("inputs/day1").readlines()]

idcounts = sorted(list(zip([ids.count(_) for _ in set(ids)],set(ids))), key = lambda x:x[0], reverse=True)
print(f"Part1: {math.prod(_[1] for _ in idcounts[:3])}")

idcounts = sorted(list(zip([ids.count(_) for _ in set(ids)],set(ids))), key = lambda x:x[0])
print(f"Part2: {math.prod(_[1] for _ in idcounts[:3])}")


#Zeit Ende
ende = time.time()
print('Zeit:   {:.3f}s'.format(ende-start))