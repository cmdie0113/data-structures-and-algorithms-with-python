from itertools import combinations

t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    given = list(map(int, input().split()))

    all_combs = list(combinations(range(1, n + 1), k))
    position = all_combs.index(tuple(given)) + 1
    print(position)
