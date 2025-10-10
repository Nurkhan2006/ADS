class Node:
    def __init__(self, val):
        self.v = val
        self.l = None
        self.r = None

def insert(root, val):
    if root is None:
        return Node(val)
    if val < root.v:
        root.l = insert(root.l, val)
    else:
        root.r = insert(root.r, val)
    return root

def count_triangles(node):
    if node is None:
        return 0
    cnt = 0
    if node.l and node.r:
        cnt += 1
    cnt += count_triangles(node.l)
    cnt += count_triangles(node.r)
    return cnt

n = int(input())
a = list(map(int, input().split()))

root = None
for x in a:
    root = insert(root, x)

print(count_triangles(root))
