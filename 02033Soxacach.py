from itertools import *
t = int(input())
for _ in range(t):
    n = int(input())
    a = list(range(1, n+1))
    for p in permutations(a):
        valid = True
        for i in range(n-1):
            if abs(p[i] - p[i+1]) == 1:
                valid = False
                break
        if valid:
            print(''.join(map(str, p)))
    print()
