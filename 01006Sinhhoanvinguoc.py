from itertools import permutations
t = int(input())
while t>0:
    n = int(input())
    s = ""
    for i in range(1,n+1):
        s = str(i) + s
    for i in permutations(s):
        print(''.join(map(str, i)), end = ' ')
    print()
    t-=1
