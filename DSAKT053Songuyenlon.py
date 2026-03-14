t = int(input())
for _ in range(t):
    s1 = input()
    s2 = input()
    n1 = len(s1)
    n2 = len(s2)

    # Tạo mảng 2 chiều a[n1+1][n2+1] khởi tạo bằng 0
    a = [[0] * (n2 + 1) for _ in range(n1 + 1)]

    # Quy hoạch động LCS
    for i in range(1, n1 + 1):
        for j in range(1, n2 + 1):
            if s1[i - 1] == s2[j - 1]:
                a[i][j] = a[i - 1][j - 1] + 1
            else:
                a[i][j] = max(a[i - 1][j], a[i][j - 1])

    print(a[n1][n2])
