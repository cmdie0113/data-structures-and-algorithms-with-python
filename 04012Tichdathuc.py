t = int(input())
for _ in range(t):
    n, m = map(int, input().split())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    c = [0] * (m+n-1)
    for i in range(n):
        for j in range(m):
            c[i+j] += a[i] * b[j]
    print(*c)