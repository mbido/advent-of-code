import os
import sys
sys.path.append(os.path.abspath(os.path.join(__file__, '..', '..', '..')))
import aoc_tools as aoct
from utils import *

YEAR = 2026
DAY = 5

data = aoct.get_input(YEAR, DAY)
buttons = [b[1:-1] for b in data.split()]

def apply_button(screen: str, b: str) -> str:
    if b == "oct":
        return f"{int(screen):o}"
    if b == "bksp":
        return screen[:-1] or "0"
    if b[0] == "*":
        return str(int(screen) * int(b[1:]))
    if b[0] == "/":
        return str(int(screen) // int(b[1:]))
    if "->" in b:
        return screen.replace(*b.split("->"))
    return b if screen == "0" else screen + b

poss = {"0"}
for _ in range(3):
    poss |= {apply_button(s, b) for s in poss for b in buttons}
print(sum(map(int, poss)))

seen = {"0"}
queue = deque(["0"])
while queue:
    screen = queue.popleft()
    for b in buttons:
        nxt = apply_button(screen, b)
        if len(nxt) <= 4 and nxt not in seen:
            seen.add(nxt)
            queue.append(nxt)
print(sum(map(int, seen)))