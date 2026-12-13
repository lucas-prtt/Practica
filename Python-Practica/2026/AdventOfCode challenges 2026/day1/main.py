import time
from functools import reduce

part = 2
reverseSearch = None
if part == 1:
    reverseSearch = True
elif part == 2:
    reverseSearch = False
else:
    raise RuntimeError("Part debe ser 1 o 2")

startTime = time.perf_counter_ns()
print("Start")

puzzleInput = open("./day1/input.txt")

counts = {}

for line in puzzleInput.readlines():
    num = int(line)
    if num in counts:
        counts[num] = counts[num] + 1
    else:
        counts[num] = 1

items = list(counts.items())
items.sort(key=lambda x : x[1], reverse=reverseSearch)
print(items[0:3])
print(reduce(lambda x, y: x*y,map(lambda x : x[0], items[:3])))
print("Finish")
finishTime = time.perf_counter_ns()
print(f"Total Time ={(finishTime-startTime)/1000000} ms")