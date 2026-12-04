import os
import sys
sys.path.append(os.path.abspath(os.path.join(__file__, '..', '..', '..')))
import aoc_tools as aoct
from utils import *

YEAR = 2026
DAY = 3

data = aoct.get_input(YEAR, DAY)

trees = {(y, x) for y, row in enumerate(data.split("\n")) for x, cell in enumerate(list(row))  if cell == "#"}
sorted_trees = sorted(trees, key=lambda tree : tree[1])

part1 = 0
part2 = 0

for (y1, x1), (y2, x2) in combinations(sorted_trees, 2):
    if x1 >= x2 or y1 < y2:
        continue
    
    dy, dx = y2 - y1, x2 - x1
    p3 = (y2 + dx, x2 - dy)
    p4 = (y1 + dx, x1 - dy)
    
    if p3 in trees and p4 in trees:
        part2 += 1
        part1 += (y1 == y2)

print("part1 :", part1)
print("part2 :", part2) 