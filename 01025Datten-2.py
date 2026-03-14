from itertools import combinations

t = int(input())
for i in range(t):
    n, k = map(int, input().split())
    alphabet = [chr(ord('A') + i) for i in range(n)]
    for comb in combinations(alphabet, k):
        print(''.join(comb))
