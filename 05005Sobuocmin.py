t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    b = [1] * n
    ans = 0
    for i in range(n):
        for j in range(i):
            if a[i] >= a[j]:
                b[i] = max(b[i], b[j] + 1)
        ans = max(ans, b[i])
    print(n - ans)

