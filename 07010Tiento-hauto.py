t = int(input())
for _ in range(t):
    s = input()
    a = []
    for i in reversed(range(len(s))):
        if s[i] in '+-*/':
            s1 = a.pop()
            s2 = a.pop()
            a.append(s1 + s2 + s[i])
        else:
            a.append(s[i])
    print(a[-1])