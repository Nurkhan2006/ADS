from collections import deque, defaultdict

n = int(input())
g = defaultdict(lambda: [None, None])
for _ in range(n - 1):
    x, y, z = map(int, input().split())
    g[x][z] = y

q = deque([(1, 1)])
cnt = defaultdict(int)
while q:
    node, lvl = q.popleft()
    cnt[lvl] += 1
    if g[node][0]:
        q.append((g[node][0], lvl + 1))
    if g[node][1]:
        q.append((g[node][1], lvl + 1))

print(max(cnt.values()))
