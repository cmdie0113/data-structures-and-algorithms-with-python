t = int(input())
for _ in range(t):
    n,x = map(int, input().split())
    a = list(map(int, input().split()))
    kq = -1
    for i in a:
        if i>=kq and i<=x:
            kq = i
    if kq == -1:
        print(kq)
    else:
        print(a.index(kq)+1)