t = int(input())
for _ in range(t):
    s = input()
    a = []
    for i in reversed(range(len(s))):
        if s[i] in '+-*/':
            s1 = a.pop()
            s2 = a.pop()
            a.append(f"({s1}{s[i]}{s2})")
        else:
            a.append(s[i])
    print(a[-1])
