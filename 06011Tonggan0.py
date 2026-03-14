from math import *
t = int(input())
while t>0:
    n = int(input())
    a = [int(i) for i in input().split()]
    tong = 10**9
    gan0 = 0
    for i in range(0, n-1):
        for j in range(i+1, n):
            if (abs(a[i] + a[j]) < tong):
                tong = abs(a[i] + a[j])
                gan0 = a[j] + a[i]
    print(gan0)
    t-=1