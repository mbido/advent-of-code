import os
import sys
sys.path.append(os.path.abspath(os.path.join(__file__, '..', '..', '..')))
import aoc_tools as aoct
from utils import *

YEAR = 2026
DAY = 2

data = aoct.get_input(YEAR, DAY)

pattern = "roygbv" 
order = {c : i for i, c in enumerate(pattern)}
print("part1 :", sum([(order[r] - order[l]) % len(pattern) or len(pattern) for l, r in pairwise("r" + data)]))
print("part2 :", len(pattern) * (len(data) - 1) + 1)
