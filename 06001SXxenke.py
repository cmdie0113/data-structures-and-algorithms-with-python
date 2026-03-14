t = int(input())
for i in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    a.sort()
    l, r = 0, n - 1
    while l <= r:
        print(a[r], end=' ')
        if l != r:
            print(a[l], end=' ')
        l += 1
        r -= 1
    print()
