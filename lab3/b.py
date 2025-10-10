import sys
data = list(map(int, sys.stdin.read().split()))
if not data:
    sys.exit()
it = iter(data)
n = next(it)
k = next(it)
a = [next(it) for _ in range(n)]
l = max(a)
r = sum(a)
def ok(mid):
    cnt = 1
    cur = 0
    for x in a:
        if cur + x > mid:
            cnt += 1
            cur = x
        else:
            cur += x
    return cnt <= k
while l < r:
    m = (l + r) // 2
    if ok(m):
        r = m
    else:
        l = m + 1
print(l)
