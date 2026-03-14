t = int(input())
while t>0:
    n = int(input())
    a = [int(i) for i in input().split()]
    a.sort()
    kq = 10**9
    for i in range(0,n-1):
        if (a[i+1]-a[i]) < kq:
            kq = a[i+1] - a[i]
    print(kq)
    t-=1