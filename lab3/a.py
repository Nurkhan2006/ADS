t=int(input())
a=list(map(int,input().split()))
n,m=map(int,input().split())
b=[list(map(int,input().split())) for _ in range(n)]
d={}
for i in range(n):
    for j in range(m):
        d[b[i][j]]=(i,j)
for x in a:
    if x in d:print(d[x][0],d[x][1])
    else:print(-1)
