import time
from functools import reduce, cache

startTime = time.perf_counter_ns()
print("Start")

puzzleInput = open("./day2/input.txt")

# Patron: 
# roygbv
program = puzzleInput.readline().rstrip("\n")
@cache
def walkingDistance(start, finish):
    path = list("roygbvroygbv")
    position = path.index(start)
    distance = path[position+1:].index(finish) + 1
    return distance

def simulateWalking(inputProgram):
    totalDistance = 0
    positionsOverTime = ["r"] + list(inputProgram)
    for i in range(inputProgram.__len__()):
        location = positionsOverTime[i]
        instruction = positionsOverTime[i+1]
        totalDistance += walkingDistance(location, instruction)
    return totalDistance


print(f"PT1: Total distance walked = {simulateWalking(program)}")
# Part 2 
# Conviene siempre en este orden: 
bestOrder = list("rvbgyo")

counts = {
    "r": 0,
    "v": 0,
    "b": 0,
    "g": 0,
    "y": 0,
    "o": 0
}

for step in program:
    counts[step] = counts[step] + 1
newInstructions = ""
for instruction, amount in [(letter, counts[letter]) for letter in bestOrder]:
    newInstructions += instruction * amount
print(f"PT2: Best posible distance = {simulateWalking(newInstructions)}")
print("Finish")
finishTime = time.perf_counter_ns()
print(f"Total Time ={(finishTime-startTime)/1000000} ms")
