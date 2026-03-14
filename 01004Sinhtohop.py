from itertools import combinations
t = int(input())
while t>0:
    n, k = map(int, input().split())
    a = list(range(1,n+1))
    for i in combinations(a,k):
        print(''.join(map(str, i)), end = ' ')
    print()
    t-=1
    