def sx(pair):
    return(pair[1], pair[0])
t  = int(input())
for _ in range(t):
    n = int(input())
    a = [tuple(map(int, input().split())) for j in range(n)] #Pair
    a.sort(key=sx)
    kq = 0
    tmp = 0
    for i in range(n):
        if a[i][0] >= tmp:
            kq+=1
            tmp = a[i][1]
    print(kq)