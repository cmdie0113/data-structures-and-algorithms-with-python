from itertools import product
def kt(s):
    return s==s[::-1]
n = int(input())
for i in product('01', repeat=n):
    s = ' '.join(i)
    if kt(s):
        print(s)