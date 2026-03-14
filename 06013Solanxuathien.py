t = int(input())
while t>0:
    n,k = map(int, input().split())
    d=0
    a = [int(i) for i in input().split()]
    for i in a:
        if i == k:
            d+=1
    if d==0:
        print(-1)
    else:
        print(d)
    t-=1