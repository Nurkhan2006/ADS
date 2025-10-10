n, h = map(int, input().split())
bags = list(map(int, input().split()))

def can(k):
    time = 0
    for g in bags:
        time += (g + k - 1) // k
    return time <= h

l, r = 1, max(bags)
while l < r:
    mid = (l + r) // 2
    if can(mid):
        r = mid
    else:
        l = mid + 1

print(l)
