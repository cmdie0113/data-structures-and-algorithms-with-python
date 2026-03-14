def res(s):
    n = len(s)
    num = int(s,2) + 1
    num %= 2 ** n
    return format(num, f'0{n}b')
t = int(input())
while t>0:
    s = input()
    print(res(s))
    t-=1