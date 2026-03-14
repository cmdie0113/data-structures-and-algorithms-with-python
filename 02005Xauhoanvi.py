from itertools import *
n = int(input())
while n>0:
    a = input()
    s = permutations(a)
    for i in s:
        print("".join(i), end = " ")
    print()
    n-=1