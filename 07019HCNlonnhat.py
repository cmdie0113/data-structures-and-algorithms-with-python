t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    l = [0] * n
    r = [0] * n
    s = []

    # Tính l[i]: chỉ số trái gần nhất có chiều cao nhỏ hơn
    for i in range(n):
        while s and a[i] <= a[s[-1]]:
            s.pop()
        if not s:
            l[i] = 0
        else:
            l[i] = s[-1] + 1
        s.append(i)

    s = []
    # Tính r[i]: chỉ số phải gần nhất có chiều cao nhỏ hơn
    for i in range(n-1, -1, -1):
        while s and a[i] <= a[s[-1]]:
            s.pop()
        if not s:
            r[i] = n - 1
        else:
            r[i] = s[-1] - 1
        s.append(i)

    ans = float('-inf')
    for i in range(n):
        width = r[i] - l[i] + 1
        area = a[i] * width
        ans = max(ans, area)

    print(ans)
