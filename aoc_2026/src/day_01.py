import os
import sys
sys.path.append(os.path.abspath(os.path.join(__file__, '..', '..', '..')))
import aoc_tools as aoct
from utils import *

YEAR = 2026
DAY = 1

data = aoct.get_input(YEAR, DAY)
# data = data * 1000000

# data = """57
# 57
# 55
# 57
# 76
# 78
# 57
# 45
# 43
# 78
# 43
# 76
# 43
# 78
# 57
# 45
# 57
# 76
# 43
# 43
# 76"""

IDs = Counter(data.split())
keys = sorted(list(IDs.keys()), key=lambda x : IDs[x])

print("part1 :", math.prod(map(lambda x : int(x), keys[-3:])))
print("part2 :", math.prod(map(lambda x : int(x), keys[:3])))

# in O(n)
IDs = Counter(data.split())
k1 = heapq.nlargest(3, IDs.keys(), key = lambda x : IDs[x])
k2 = heapq.nsmallest(3, IDs.keys(), key = lambda x : IDs[x])


print("part1 :", math.prod(map(lambda x : int(x), k1)))
print("part2 :", math.prod(map(lambda x : int(x), k2)))