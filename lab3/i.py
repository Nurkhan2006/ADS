n = int(input())
a = list(map(int, input().split()))
x = int(input())

l, r = 0, n - 1
found = False
while l <= r:
    m = (l + r) // 2
    if a[m] == x:
        found = True
        break
    elif a[m] < x:
        l = m + 1
    else:
        r = m - 1

print("Yes" if found else "No")

