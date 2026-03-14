t = int(input())
for _ in range(t):
    n,m,k = map(int, input().split())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    c = []
    for i in a:
        c.append(i)
    for i in b:
        c.append(i)
    c.sort()
    print(c[k-1])