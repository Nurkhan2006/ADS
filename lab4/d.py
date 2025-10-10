class Node:
    def __init__(self, v):
        self.v = v
        self.l = None
        self.r = None

def ins(r, v):
    if not r:
        return Node(v)
    if v < r.v:
        r.l = ins(r.l, v)
    else:
        r.r = ins(r.r, v)
    return r

from collections import deque
n = int(input())
a = list(map(int, input().split()))
root = None
for x in a:
    root = ins(root, x)

q = deque([(root, 1)])
s = {}
while q:
    node, lvl = q.popleft()
    s[lvl] = s.get(lvl, 0) + node.v
    if node.l:
        q.append((node.l, lvl + 1))
    if node.r:
        q.append((node.r, lvl + 1))

print(len(s))
print(*[s[i] for i in range(1, len(s) + 1)])

