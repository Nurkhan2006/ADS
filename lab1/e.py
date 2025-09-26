from collections import deque

boris = deque(map(int, input().split()))
nursik = deque(map(int, input().split()))

def win(a, b):
    if a == 0 and b == 9:
        return True
    if a == 9 and b == 0:
        return False
    return a > b

for move in range(1, 10**6 + 1):
    if not boris:
        print("Nursik", move - 1)
        break
    if not nursik:
        print("Boris", move - 1)
        break
    a = boris.popleft()
    b = nursik.popleft()
    if win(a, b):
        boris.append(a)
        boris.append(b)
    else:
        nursik.append(a)
        nursik.append(b)
else:
    print("blin nichya")
