from itertools import permutations

n = int(input())
a = list(map(int, input().split()))
a.sort()  # Sắp xếp trước để đảm bảo đúng thứ tự yêu cầu

for p in sorted(set(permutations(a))):
    print(*p)
