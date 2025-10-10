import sys
input = sys.stdin.readline

n, q = map(int, input().split())
a = list(map(int, input().split()))
a.sort()

def count_in_range(l, r):
    from bisect import bisect_left, bisect_right
    return bisect_right(a, r) - bisect_left(a, l)

for _ in range(q):
    l1, r1, l2, r2 = map(int, input().split())
    c = count_in_range(l1, r1) + count_in_range(l2, r2)
    overlap_l = max(l1, l2)
    overlap_r = min(r1, r2)
    if overlap_l <= overlap_r:
        c -= count_in_range(overlap_l, overlap_r)
    print(c)
