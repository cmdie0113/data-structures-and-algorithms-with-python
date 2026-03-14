from math import *
t = int(input())
for _ in range(t):
    n,k = map(int, input().split())
    a = list(map(int, input().split()))
    d=0
    for i in range(n-1):
        for j in range(i,n):
            if abs(a[i]-a[j]) < k:
                d+=1
    print(d)