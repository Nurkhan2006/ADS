import sys
data = sys.stdin.read().split()
if not data:
    sys.exit(0)
it = iter(data)
n = int(next(it)); m = int(next(it))
arr = [int(next(it)) for _ in range(n)]
paths = [next(it) for _ in range(m)]

pairs = sorted([(val, idx) for idx, val in enumerate(arr)], key=lambda x: x[0])
k = len(pairs)
prio = [0]*k
for i, (_, idx) in enumerate(pairs):
    prio[i] = idx

left = [-1]*k
right = [-1]*k
stack = []
for i in range(k):
    last = -1
    while stack and prio[stack[-1]] > prio[i]:
        last = stack.pop()
    if stack:
        right[stack[-1]] = i
    if last != -1:
        left[i] = last
    stack.append(i)

root = stack[0] if stack else -1

out = []
for p in paths:
    cur = root
    ok = cur != -1
    for c in p:
        if not ok:
            break
        if c == 'L':
            cur = left[cur]
        else:
            cur = right[cur]
        if cur == -1:
            ok = False
            break
    out.append("YES" if ok else "NO")
sys.stdout.write("\n".join(out))
