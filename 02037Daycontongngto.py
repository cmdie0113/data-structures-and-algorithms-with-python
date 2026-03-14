from math import *
def ngto(n):
    end = int(sqrt(n))
    for i in range(2, end+1):
        if n%i==0:
            return False
    return n>1
def tried(i, n, a, b, c, s):
    for j in range(i, n):
        s+=a[j]
        b.append(a[j])
        if ngto(s):
            c.append(b[:])
        if j < n-1:
            tried(j+1, n, a, b, c, s)
        s-=a[j]
        b.pop()
t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    a.sort(reverse=True)
    b = []
    c = []
    s = 0
    tried(0, n, a, b, c, s)
    c.sort()
    for x in c:
        print(*x)