import sys
input = sys.stdin.readline

n, k = map(int, input().split())
sheep = [tuple(map(int, input().split())) for _ in range(n)]

def can(c):
    cnt = 0
    for x1, y1, x2, y2 in sheep:
        if x2 <= c and y2 <= c:
            cnt += 1
            if cnt >= k:
                return True
    return False

l, r = 0, 10**9
while l < r:
    mid = (l + r) // 2
    if can(mid):
        r = mid
    else:
        l = mid + 1
print(l)