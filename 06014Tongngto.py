from math import *
def ngto(n):
    end = int(sqrt(n))
    for i in range(2,end+1):
        if n%i==0:
            return False
    return n>1
t = int(input())
kt = False
while t>0:
    n = int(input())
    for i in range(1,n-1):
        revn = n-i
        if ngto(i) and ngto(revn):
            kt = True
            kq1 = i
            kq2 = n-i
            break
    if kt:
        print(f"{kq1} {kq2}")
    else:
        print(-1)
    t-=1