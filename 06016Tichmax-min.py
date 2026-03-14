t = int(input())
while t>0:
    n,m = map(int, input().split())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    c = max(a)
    d = min(b)
    print(c*d)
    t-=1