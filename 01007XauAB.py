from itertools import *
def res(n):
    kq = [''.join(p) for p in product('ABCD', repeat=n)]
    return '\n'.join(kq)
t = int(input())
while t>0:
    n = int(input())
    print(res(n))
    t-=1