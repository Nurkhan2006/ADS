from collections import deque

n = int(input())
s = input().strip()

qS = deque()
qK = deque()
for i, ch in enumerate(s):
    if ch == 'S':
        qS.append(i)
    else:
        qK.append(i)

while qS and qK:
    if qS[0] < qK[0]:
        qS.append(qS[0] + n)
    else:
        qK.append(qK[0] + n)
    qS.popleft()
    qK.popleft()

if qS:
    print("SAKAYANAGI")
else:
    print("KATSURAGI")
