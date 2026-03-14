t = int(input())
for _ in range(t):
    s = input()
    a = []
    for x in s:
        if not a:
            a.append(x)
        elif a[-1] == '(' and x == ')':
            a.pop()
        else:
            a.append(x)
    n = len(a)
    m = 0
    while a and a[-1] == '(':
        m ^= 1
        a.pop()
    print(n//2 + m)