t = int(input())
while t>0:
    n,k = map(int, input().split())
    a = [int(i) for i in input().split()]
    a.sort()
    s1=0
    s2=0
    for i in range(0,k-1):
        s1+=a[i]
    for i in range(k,n-1):
        s2+=a[i]
    print(abs(s1-s2))
    t-=1