t = int(input())
while t > 0:
    n,k = map(int, input().split())
    a = [int(i) for i in input().split()]
    d=0
    for i in range(0,n-1):
        for j in range(i+1,n):
            if a[i]+a[j] == k:
                d+=1
    print(d)
    t-=1