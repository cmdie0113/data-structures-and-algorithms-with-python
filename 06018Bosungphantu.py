t = int(input())
while t>0:
    n = int(input())
    a = [int(i) for i in input().split()]
    x = max(a)
    y = min(a)
    hieu = x-y+1
    kq = hieu-n
    print(kq)
    t-=1