t = int(input())
for _ in range(t):
    n,s,m = map(int, input().split())
    if (s - s//7) * n < s * m:
        print(-1)
    else:
        print((s*m) // n + ((s*m) % n > 0)) 