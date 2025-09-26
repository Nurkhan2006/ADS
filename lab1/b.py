n = int(input())
a = list(map(int, input().split()))

for i in range(n):
    ok = False
    for j in range(i - 1, -1, -1):
        if a[j] <= a[i]:
            ok = True
            print(a[j], end=' ')
            break
    if not ok:
        print(-1, end=' ')
