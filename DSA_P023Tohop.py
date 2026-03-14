from itertools import combinations
from math import *
def ngto(n):
    end = int(sqrt(n))
    for i in range(2, end+1):
        if n%i==0:
            return False
    return n>1
n,k = map(int, input().split())
a = list(range(1,n+1))
tohop = list(combinations(a,k))
d = 1
for i in tohop:
    if ngto(d):
        print(f"{d}: {' '.join(map(str, i))}")
    d+=1
