from collections import deque
import sys

dq = deque()
tokens = sys.stdin.read().split()
i = 0
while i < len(tokens):
    t = tokens[i]
    if t == '+':
        i += 1
        if i < len(tokens):
            dq.appendleft(int(tokens[i]))
    elif t == '-':
        i += 1
        if i < len(tokens):
            dq.append(int(tokens[i]))
    elif t == '*':
        if not dq:
            print("error")
        elif len(dq) == 1:
            val = dq.pop()
            print(val + val)
        else:
            print(dq[0] + dq[-1])
            dq.popleft()
            dq.pop()
    i += 1
