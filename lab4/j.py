def build_balanced(arr):
    arr.sort()  
    res = []

    def build(l, r):
        if l > r:
            return
        mid = (l + r) // 2
        res.append(arr[mid])
        build(l, mid - 1)
        build(mid + 1, r)

    build(0, len(arr) - 1)
    return res


n, *nums = map(int, input().split())
if len(nums) != 2 * n - 1:
    nums = list(map(int, input().split()))
    
print(*build_balanced(nums))
