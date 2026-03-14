def so6(n):
    s = str(n)
    s = s.replace('5','6')
    return (int(s))
def so5(n):
    s = str(n)
    s = s.replace('6','5')
    return (int(s))
n,m = map(int, input().split())
a = so5(n)
b = so5(m)
c = so6(m)
d = so6(n)
print(f"{a+b} {c+d}")