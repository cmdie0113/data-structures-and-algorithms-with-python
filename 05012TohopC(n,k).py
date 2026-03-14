MOD = 10**9 + 7
N = 1005

a = [[0]*N for _ in range(N)]
for i in range(N):
    a[i][0] = a[i][i] = 1
    for j in range(1, i):
        a[i][j] = (a[i-1][j] + a[i-1][j-1]) % MOD

t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    print(a[n][k])
