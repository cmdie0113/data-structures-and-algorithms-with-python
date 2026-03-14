t = int(input())
for i in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    s1 = s2 = 0
    for j in a:
        s2 += j
        s1 = max(s1, s2)
        if s2 < 0:
            s2 = 0
    print(s1)
