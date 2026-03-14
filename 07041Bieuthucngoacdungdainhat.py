t = int(input())
for i in range(t):
    s = input()
    s1 = []
    kq = 0
    for x in s:
        if x == '(':
            s1.append(x)
        else:
            if not s1:
                s1.append(x)
            elif s1[-1] == '(':
                kq+=2
                s1.pop()
    print(kq)