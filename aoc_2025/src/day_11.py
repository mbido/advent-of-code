import os
import sys

sys.path.append(os.path.abspath(os.path.join(__file__, "..", "..", "..")))
import aoc_tools as aoct
from utils import *

YEAR = 2025
DAY = 11

data = aoct.get_input(YEAR, DAY)

res = 0

# graphs

# data = """aaa: you hhh
# you: bbb ccc
# bbb: ddd eee
# ccc: ddd eee fff
# ddd: ggg
# eee: out
# fff: out
# ggg: out
# hhh: ccc fff iii
# iii: out"""

# data = """you: bbb ccc
# svr: aaa bbb
# aaa: fft
# fft: ccc
# bbb: tty
# tty: ccc
# ccc: ddd eee
# ddd: hub
# hub: fff
# eee: dac
# dac: fff
# fff: ggg hhh
# ggg: out
# hhh: out"""

node_patern = r"([a-z]+)"

V = list(set(re.findall(node_patern, data)))
V_T = {V[i]: i for i in range(len(V))}

edges = []
for l in data.split("\n"):
    a = l.split(":")[0]
    for n in l.split(" ")[1:]:
        edges.append((V_T[a], V_T[n]))

G = ig.Graph(edges=edges, directed=True)

print(len(G.get_all_simple_paths(V_T["you"], V_T["out"])))

memo = {}


def count_paths(graph, start_idx, end_idx):
    key = (start_idx, end_idx)
    if key in memo:
        return memo[key]

    if start_idx == end_idx:
        return 1

    count = 0
    for neighbor in graph.neighbors(start_idx, mode="out"):
        count += count_paths(graph, neighbor, end_idx)

    memo[key] = count
    return count


# svr -> fft -> dac -> out
c1 = count_paths(G, V_T["svr"], V_T["fft"])
c2 = count_paths(G, V_T["fft"], V_T["dac"])
c3 = count_paths(G, V_T["dac"], V_T["out"])

# svr -> dac -> fft -> out
c4 = count_paths(G, V_T["svr"], V_T["dac"])
c5 = count_paths(G, V_T["dac"], V_T["fft"])
c6 = count_paths(G, V_T["fft"], V_T["out"])

print(c1 * c2 * c3 + c4 * c5 * c6)
