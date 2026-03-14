import sys
input = sys.stdin.readline

t = int(input())
for _ in range(t):
    n, s = map(int, input().split())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))

    dp = [0] * (s + 1)
    for i in range(n):
        for j in range(s, a[i] - 1, -1):
            dp[j] = max(dp[j], dp[j - a[i]] + b[i])

    print(dp[s])
