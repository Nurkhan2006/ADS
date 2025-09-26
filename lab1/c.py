s1, s2 = input().split()

def build(s):
    stack = []
    for ch in s:
        if ch == '#':
            if stack:
                stack.pop()
        else:
            stack.append(ch)
    return ''.join(stack)

print("Yes" if build(s1) == build(s2) else "No")
