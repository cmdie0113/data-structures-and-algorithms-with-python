t = int(input())
while t>0:
    n,m = map(int, input().split())
    a = list(set(map(int, input().split())))
    b = list(set(map(int, input().split())))
    c = []
    for i in a:
        c.append(i)
    for i in b:
        c.append(i)
    c = sorted(list(set(c)))
    for i in c:
        print(i, end = " ")
    print()
    for i in a:
        if i in b:
            print(i, end = " ")
    t-=1