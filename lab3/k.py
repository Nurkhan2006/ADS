n, k = map(int, input().split())
a = list(map(int, input().split()))

s = 0
l = 0
ans = n + 1

for r in range(n):
    s += a[r]
    while s >= k:
        ans = min(ans, r - l + 1)
        s -= a[l]
        l += 1

print(ans)
