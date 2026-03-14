from itertools import permutations
n = int(input())
s = ""
for i in range(1,n+1):
    s+= str(i)
d=1
for p in permutations(s):
    print(f"{d}: {' '.join(map(str,p))}")
    d+=1