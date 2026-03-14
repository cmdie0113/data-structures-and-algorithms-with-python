from itertools import combinations

n, k = map(int, input().split())
a = list(map(int, input().split()))
a = sorted(set(a))  # Loại phần tử trùng và sắp xếp tăng dần

for comb in combinations(a, k):
    print(*comb)
