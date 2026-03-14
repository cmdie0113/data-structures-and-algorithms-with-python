def res(s):
    n = len(s)
    num = int(s,2)
    if num == 0:
        return '1' * n
    num-=1
    return format(num, f'0{n}b')
t = int(input())
while t>0:
    s = input()
    print(res(s))
    t-=1