import os
import sys
sys.path.append(os.path.abspath(os.path.join(__file__, '..', '..', '..')))
import aoc_tools as aoct
from utils import *

YEAR = 2026
DAY = 4

data = aoct.get_input(YEAR, DAY)

res = 0

def is_periodic(string, period):
    return all([len(set(string[i::period]) - {"?"}) <= 1 for i in range(period)])

def min_period(string):
    return next(period for period in range(1, len(string) + 1) if is_periodic(string, period))

lines = as_lines(data)
print("part1 :", sum([min_period(line) for line in lines]))
print("part2 :", min_period("".join(lines)))