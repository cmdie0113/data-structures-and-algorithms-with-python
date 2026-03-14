from itertools import product
def kt(s):
    return s==s[::-1]
t = int(input())
while t>0:
    n = int(input())
    for i in product('01', repeat = n):
        s = ''.join(i)
        print(s, end = " ")
    print()
    t-=1