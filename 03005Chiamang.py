t = int(input())
while t>0:
    n,k = map(int, input().split())
    a = [int(i) for i in input().split()]
    a.sort()
    x = max(abs(sum(a[:k]) - sum(a[k:])), abs(sum(a[:n - k]) - sum(a[n - k:])))
    print(x)
    t-=1