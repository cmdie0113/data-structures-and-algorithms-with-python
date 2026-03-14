t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    if n == 0:
        print(0)
        continue

    b = [0] * n
    b[0] = a[0]

    for i in range(1, n):
        b[i] = max(a[i], b[i - 1])
        if i > 1:
            b[i] = max(b[i], b[i - 2] + a[i])

    print(b[n - 1])
