import time
from functools import reduce, lru_cache

startTime = time.perf_counter_ns()
print("Start")

puzzleInput = open("./day3/input.txt")

trees = list()

for y, line in enumerate(puzzleInput.readlines()):
    for x, letter in enumerate(list(line)):
        if letter == "#":
            trees.append((x, y))

xMax = max(list(map(lambda x: x[0], trees)))
yMax = max(list(map(lambda x: x[1], trees)))

@lru_cache(maxsize=1000000)
def hasTree(position):
    return trees.__contains__(position)

print(f"Forest size: {xMax+1}x{yMax+1}")
# Algortimo:
# Por cada arbol:  
# 1. Agarro un arbol
# 2. Busco arboles en su diagonal inferior derecha
# 3. Me fijo si existen los otros dos para formar un cuadrado
# 4. Lo sumo 
# Como siempre analizo en la diagonal inferior derecha, no cuento el mismo varias veces

def diagonal(corner):
    x0 = corner[0]
    y0 = corner[1]
    if(xMax - x0) < (yMax - y0):
        diagonalSize = xMax - x0
    else:
        diagonalSize = yMax - y0
    diagonalPoints = [(x0 + i, y0 + i) for i in range(1, diagonalSize+1)]
    return diagonalPoints

squares = 0

def squarePoints(corner1, corner2):
    return [corner1, corner2, (corner1[0],corner2[1]), (corner2[0], corner1[1])]

for firstCorner in trees:
    for opposingCorner in diagonal(firstCorner):
        if hasTree(opposingCorner) and hasTree((firstCorner[0], opposingCorner[1])) and hasTree((opposingCorner[0], firstCorner[1])):
            #print(f"Tree found! --> {squarePoints(firstCorner, opposingCorner)}")
            squares += 1

print(f"Total squares: {squares}")

print("Finish")
finishTime = time.perf_counter_ns()
print(f"Total Time ={(finishTime-startTime)/1000000} ms")
