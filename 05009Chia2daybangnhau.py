def kt(a):
    tong = sum(a)
    if tong%2!=0:
        return "NO"
    tmp = tong//2
    dp = [False] * (tmp+1)
    dp[0] = True
    for i in a:
        for j in range(tmp, i-1, -1):
            if dp[j-i]:
                dp[j] = True
    if dp[tmp]:
        return "YES"
    else:
        return "NO"
t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    print(kt(a))