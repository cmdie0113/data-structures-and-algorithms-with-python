from math import factorial
t = int(input())
for i in range(t):
    n = int(input())
    perm = list(map(int, input().split()))
    
    used = [False] * (n + 1)
    rank = 1  # Bắt đầu từ 1
    for i in range(n):
        d = 0
        for j in range(1, perm[i]):
            if not used[j]:
                d += 1
        rank += d * factorial(n - i - 1)
        used[perm[i]] = True
    print(rank)
