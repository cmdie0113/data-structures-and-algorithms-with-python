def sx(pair):
    return(pair[1], pair[0])
t = int(input())
for _ in range(t):
    n = int(input())
    start = list(map(int, input().split()))
    end = list(map(int, input().split()))

    a = [(start[i], end[i]) for i in range(n)]
    a.sort(key=sx)
    kq = 1
    tmp = a[0][1]
    for i in range(1,n):
        if a[i][0] >= tmp:
            kq+=1
            tmp = a[i][1]
    print(kq)