#!/usr/bin/env python3
#Imports
import time
import math

#Zeit Start
start = time.time()

#Main
instructions = ['r','o','y','g','b','v']

barcodes = tuple([[_ for _ in line.strip()] for line in open("inputs/day4.sample").readlines()])

for bc in barcodes:
    for i,c in instructions:


print(set(barcodes[0]) & instructions)

#Zeit Ende
ende = time.time()
print('Zeit:   {:.3f}s'.format(ende-start))