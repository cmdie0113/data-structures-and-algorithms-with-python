t = int(input())
while t>0:
    n = int(input())
    a = [int(i) for i in input().split()]
    d = 0
    for i in a:
        if i == 0:
            d+=1
    print(d)
    t-=1