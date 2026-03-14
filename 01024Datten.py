from itertools import combinations

n, k = map(int, input().split())
names = input().split()

names = sorted(set(names)) 

for combo in combinations(names, k):
    print(' '.join(map(str,combo)))
