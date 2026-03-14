from itertools import product
def res(n, k):
    kq = []
    for p in product('01', repeat=n):
        s = ''.join(p)
        if s.count('1') >= k:
            kq.append(s)
    return '\n'.join(kq)
t = int(input())
while t > 0:
    n, k = map(int, input().split())
    print(res(n, k))
    t -= 1

