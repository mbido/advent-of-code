import os
import sys
sys.path.append(os.path.abspath(os.path.join(__file__, '..', '..', '..')))
import aoc_tools as aoct
from utils import *

YEAR = 2026
DAY = 6

data = aoct.get_input(YEAR, DAY)

res = 0

T1 = time.perf_counter()
edges = [(nums(l)[0], n) for l in as_lines(data) for n in nums(l)[1:]]
G = ig.Graph.TupleList(edges=edges, directed=False)



center = min(zip(G.eccentricity(), G.vs["name"]))[1]
T2 = time.perf_counter()
print("part1 :", center)
print(f"{T2-T1}s")

T1 = time.perf_counter()
side = math.isqrt(len(G.vs))
corners = [v.index for v in G.vs if v.degree() == 2]
c0 = corners[0]
c1 = next(c for c in corners[1:] if G.distances(c0, c)[0][0] == side - 1)

targets = [G.vs.find(name=k).index for k in (1, 2, 3, 2026)]
d0, d1 = G.distances([c0, c1], targets)
pts = [(int(a + b - side + 1) // 2, int(a - b + side - 1) // 2) for a, b in zip(d0, d1)]

sub = lambda a, b: (a[0] - b[0], a[1] - b[1])
t1, t2, t3 = (47, 30), (29, 59), (56, 35)

for sw, sr, sc in product((0, 1), (1, -1), (1, -1)):
    p1, p2, p3, p2026 = [(sr * c, sc * r) if sw else (sr * r, sc * c) for r, c in pts]
    if sub(p2, p1) == sub(t2, t1) and sub(p3, p1) == sub(t3, t1):
        dx, dy = sub(t1, p1)
        T2 = time.perf_counter()
        print(f"part2 : {p2026[0] + dx},{p2026[1] + dy}")
        break
print(f"{T2-T1}s")
