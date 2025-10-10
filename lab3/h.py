from bisect import bisect_left

n, m = map(int, input().split())
a = list(map(int, input().split()))
b = [int(input()) for _ in range(m)]

pref = [0]
for x in a:
    pref.append(pref[-1] + x)

for x in b:
    print(bisect_left(pref, x))
