t = int(input())
for _ in range(t):
    s = input()
    a = []
    for i in s:
        if i in '+-*/':
            s1 = a.pop()
            s2 = a.pop()
            a.append(i + s2 + s1)
        else:
            a.append(i)
    print(a[-1])