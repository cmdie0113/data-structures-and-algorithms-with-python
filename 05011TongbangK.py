MOD = 10**9 + 7
T = int(input())
for _ in range(T):
    n, k = map(int, input().split())
    a = [[0] * (k + 1) for _ in range(n + 1)]
    for i in range(1, 10):  # chữ số đầu tiên từ 1 đến 9
        if i <= k:
            a[1][i] = 1

    for i in range(2, n + 1):  # số chữ số
        for j in range(k, -1, -1):  # tổng các chữ số
            for z in range(10):  # thử thêm chữ số z
                if j >= z:
                    a[i][j] = (a[i][j] + a[i - 1][j - z]) % MOD

    print(a[n][k])
