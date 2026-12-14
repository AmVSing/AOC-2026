from collections import defaultdict
from heapq import nsmallest
from functools import reduce

values: dict[int, int] = defaultdict(int)
with open("day_1.txt") as file:
    while line := file.readline():
        values[int(line.rstrip())] += 1


print(reduce(lambda acc, x: acc * x[0], nsmallest(3, values.items(), key=lambda kv: kv[1]), 1))
