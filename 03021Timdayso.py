def res(x,a):
    for i in a:
        if i//x == i//(x+1):
            return False
    return True
n = int(input())
a = list(map(int, input().split()))
mina = min(a)
for i in range(mina, 0, -1):
    if res(i,a):
        kq = sum(j // (i+1) + 1 for j in a)
        break
print(kq)