t = int(input())
for _ in range(t):
    n = int(input())
    a = [0] + list(map(int, input().split()))  # để chỉ số bắt đầu từ 1 giống C++
    b = [0] * (n + 1)
    s = []

    for i in range(1, n + 1):
        while s and a[i] >= a[s[-1]]:
            s.pop()
        if not s:
            b[i] = i
        else:
            b[i] = i - s[-1]
        s.append(i)

    print(' '.join(map(str, b[1:])))
