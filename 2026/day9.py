#!/usr/bin/env python3
#Imports
import time
import math
import copy

#Zeit Start
start = time.time()

#Main
mainboard = [[_ for _ in line.strip()] for line in open("inputs/day9").readlines()]
   
def get(y, x, mainboard):
    if 0 <= y < len(mainboard) and 0 <= x < len(mainboard[y]):
        return mainboard[y][x]
    return 'x'



nachOben = ('|','F','7')
nachUnten = ('|','J','L')
nachRechts = ('-','J','7')
nachLinks = ('-','F','L')

obenWand = ('J','L','#','-','x')
rechtsWand = ('F','L','#','|','x')
untenWand = ('7','F','#','-','x')
linksWand = ('J','7','#','|','x')


def calcMainboard(m):
    changed = True
    while changed:
        changed = False
        for y,line in enumerate(m):
            for x,tile in enumerate(line):
                if(tile == '.'):
                    if(get(y,x-1,m) in nachLinks and get(y-1,x,m) in nachOben and not get(y,x+1,m) in nachRechts and not get(y+1,x,m) in nachUnten or 
                        # rechts/unten wand
                        get(y,x+1,m) in rechtsWand and get(y+1,x,m) in untenWand):
                        m[y][x] = 'J'
                        changed = True
                    elif(get(y,x-1,m) in nachLinks and not get(y-1,x,m) in nachOben and not get(y,x+1,m) in nachRechts and get(y+1,x,m) in nachUnten or
                        # rechts/oben wand
                        get(y,x+1,m) in rechtsWand and get(y-1,x,m) in obenWand):
                        m[y][x] = '7'
                        changed = True
                    elif(not get(y,x-1,m) in nachLinks and not get(y-1,x,m) in nachOben and get(y,x+1,m) in nachRechts and get(y+1,x,m) in nachUnten or
                        # links/oben wand
                        get(y,x-1,m) in linksWand and get(y-1,x,m) in obenWand):
                        m[y][x] = 'F'
                        changed = True
                    elif(not get(y,x-1,m) in nachLinks and get(y-1,x,m) in nachOben and get(y,x+1,m) in nachRechts and not get(y+1,x,m) in nachUnten or
                        # links/unten wand
                        get(y,x-1,m) in linksWand and get(y+1,x,m) in untenWand):
                        m[y][x] = 'L'
                        changed = True
                    elif(not get(y,x-1,m) in nachLinks and get(y-1,x,m) in nachOben and not get(y,x+1,m) in nachRechts and get(y+1,x,m) in nachUnten or
                        # rechts/links wand
                        get(y,x-1,m) in linksWand and get(y,x+1,m) in rechtsWand):
                        m[y][x] = '|'
                        changed = True
                    elif(get(y,x-1,m) in nachLinks and not get(y-1,x,m) in nachOben and get(y,x+1,m) in nachRechts and not get(y+1,x,m) in nachUnten or
                        # unten/oben wand
                        get(y-1,x,m) in obenWand and get(y+1,x,m) in untenWand):
                        m[y][x] = '-'
                        changed = True
    return m

# calc time

def getTime(mainboard):
    printTimes = {'|':2,'-':3,'F':5,'7':7,'L':11,'J':13}
    t = 0

    for y,line in enumerate(mainboard):
        for x,tile in enumerate(line):
            if(tile not in ('.','#')):
                t += printTimes[tile] * (1 + y + (x * 1000))
    return t

mainboard = calcMainboard(mainboard)
for _ in mainboard:
    print("".join(_))

print(f"Part 1: {getTime(mainboard)}")


# Durchlaufen anfangen links oben
# Wenn Punkt, dann 6 neue möglichkeiten -> weiter -> wenn es in einem Zweig nicht weiter geht dann diesen beenden

directions = [(-1,0),(0,1),(1,0),(0,-1)]
possibleNextTiles = [('F','|','7'),('-','7','J'),('|','J','L'),('-','F','L')]


cursors = [[0,0,directions[1],copy.deepcopy(mainboard),[]]]

def getNextDirection(d,n):
    nextDirection = d
    match n:
        case 'F':
            if(d == (-1,0)):
                nextDirection = (0,1) 
            elif(d == (0,-1)):
                nextDirection = (1,0) 
        case 'L':
            if(d == (1,0)):
                nextDirection = (0,1) 
            elif(d == (0,-1)):
                nextDirection = (-1,0)
        case 'J':
            if(d == (1,0)):
                nextDirection = (0,-1) 
            elif(d == (0,1)):
                nextDirection = (-1,0)
        case '7':
            if(d == (-1,0)):
                nextDirection = (0,-1)
            elif(d == (0,1)):
                nextDirection = (1,0) 
    return nextDirection


anzahlFelder = sum(len(row) - row.count('#') for row in mainboard)
while len(cursors) > 0:
    c = cursors.pop()
    n = get(c[0]+c[2][0],c[1]+c[2][1],c[3])
    if((c[0],c[1]) not in c[4]):
        c[4].append((c[0],c[1]))
        if(n == '.'):
            for nt in possibleNextTiles[directions.index(c[2])]:
                newMainboard = copy.deepcopy(c[3])
                newMainboard[c[0]+c[2][0]][c[1]+c[2][1]] = nt
                cursors.append([c[0]+c[2][0],c[1]+c[2][1],getNextDirection(c[2],nt),calcMainboard(newMainboard),copy.deepcopy(c[4])])    
        elif(n in possibleNextTiles[directions.index(c[2])]):
            cursors.append([c[0]+c[2][0],c[1]+c[2][1],getNextDirection(c[2],n),c[3],c[4]])

    
    if((c[0]+c[2][0],c[1]+c[2][1]) == (0,0) and len(c[4]) == anzahlFelder):
        for _ in c[3]:
            print("".join(_))
        print(f"Part 2: {getTime(c[3])}")
        break


#Zeit Ende
ende = time.time()
print('Zeit:   {:.3f}s'.format(ende-start))