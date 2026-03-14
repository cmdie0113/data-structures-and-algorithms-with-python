t = int(input())
while t>0:
    n = int(input())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    a.sort()
    b = sorted(b, reverse=True)
    tong = 0
    for i in range(len(a)):
        tong+=(a[i]*b[i])
    print(tong)
    t-=1