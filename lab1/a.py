import sys
from collections import deque

data = list(map(int, sys.stdin.read().split()))
if not data:
    sys.exit(0)
if len(data) >= 2 and 1 <= data[0] < 100:
    t = data[0]
    ns = data[1:1+t]
    if len(ns) < t:
        ns += [0] * (t - len(ns))
else:
    t = 1
    ns = [data[0]]

out_lines = []
for n in ns:
    if n <= 0:
        out_lines.append("")
        continue
    posq = deque(range(n))
    res = [0] * n
    for card in range(1, n + 1):
        l = len(posq)
        if l == 0:
            break
        k = card % l
        if k:
            posq.rotate(-k)
        p = posq.popleft()
        res[p] = card
    out_lines.append(" ".join(map(str, res)))

sys.stdout.write("\n".join(out_lines))
