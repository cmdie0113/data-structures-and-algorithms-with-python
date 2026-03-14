import sys
input = sys.stdin.read
data = input().split()

idx = 0
T = int(data[idx])
idx += 1

for _ in range(T):
    N = int(data[idx])
    M = int(data[idx + 1])
    idx += 2

    A = []
    for _ in range(N):
        row = list(map(int, data[idx:idx + M]))
        A.append(row)
        idx += M

    # Khởi tạo dp
    dp = [[float('inf')] * M for _ in range(N)]
    dp[0][0] = A[0][0]

    for i in range(N):
        for j in range(M):
            if i > 0:
                dp[i][j] = min(dp[i][j], dp[i - 1][j] + A[i][j])
            if j > 0:
                dp[i][j] = min(dp[i][j], dp[i][j - 1] + A[i][j])
            if i > 0 and j > 0:
                dp[i][j] = min(dp[i][j], dp[i - 1][j - 1] + A[i][j])

    print(dp[N - 1][M - 1])
