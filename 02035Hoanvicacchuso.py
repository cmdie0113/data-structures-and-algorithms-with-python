from itertools import *
n,k = map(int, input().split())
a = []
for _ in range(n):
    s = input()
    a.append(s)
min_diff = float('inf')
for p in permutations(range(k)):
    nums = []
    for s in a:
        chars = []
        for i in p:
            chars.append(s[i])
        tmp = ''.join(chars)
        nums.append(int(tmp))
    min_diff = min(min_diff, max(nums) - min(nums))
print(min_diff)