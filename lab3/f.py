import sys, bisect
input = sys.stdin.readline

n = int(input())
a = list(map(int, input().split()))
a.sort()
prefix = [0]
for x in a:
    prefix.append(prefix[-1] + x)

p = int(input())
for _ in range(p):
    m = int(input())
    idx = bisect.bisect_right(a, m)
    print(idx, prefix[idx])
