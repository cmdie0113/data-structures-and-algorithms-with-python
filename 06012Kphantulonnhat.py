t = int(input())
while t>0:
    n,k = map(int, input().split())
    a = [int(i) for i in input().split()]
    a.sort(reverse=True)
    for i in range(0,k):
        print(a[i], end = " ")
    print()
    t-=1