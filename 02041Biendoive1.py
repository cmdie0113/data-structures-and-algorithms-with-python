MAX = 100001
dp = [0] * MAX

for i in range(2, MAX):
    dp[i] = dp[i - 1] + 1
    if i % 2 == 0:
        dp[i] = min(dp[i], dp[i // 2] + 1)
    if i % 3 == 0:
        dp[i] = min(dp[i], dp[i // 3] + 1)

T = int(input())
for _ in range(T):
    n = int(input())
    print(dp[n])
