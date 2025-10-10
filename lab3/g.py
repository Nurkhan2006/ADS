import sys
input = sys.stdin.readline

n, f = map(int, input().split())
c = list(map(int, input().split()))

def can(cap):
    flights = 0
    for x in c:
        flights += (x + cap - 1) // cap
        if flights > f:
            return False
    return True

l, r = 1, max(c)
while l < r:
    mid = (l + r) // 2
    if can(mid):
        r = mid
    else:
        l = mid + 1
print(l)
