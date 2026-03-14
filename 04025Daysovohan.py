from math import *
modulo = 10**9 + 7
t = int(input())
while(t>0):
    n = int(input())
    if n==0:
        print(0)
    elif n==1:
        print(1)
    else:
        a,b = 0,1
        for i in range(2,n+1):
            tmp = b
            b = (a+b) % modulo
            a = tmp
        print(b)
    t-=1