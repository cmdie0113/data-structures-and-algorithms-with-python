modulo = 10**9+7
t = int(input())
while t>0:
    n = int(input())
    a = [int(i) for i in input().split()]
    a.sort()
    tong = 0
    for i in range(len(a)):
        tong += (a[i]*i) 
        tong = tong % modulo
    print(tong)
    t-=1