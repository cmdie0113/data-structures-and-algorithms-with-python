t = int(input())
for _ in range(t):
    s = input()
    a = []
    for x in s:
        if x in '+-/*':
            s1 = a.pop()
            s2 = a.pop()
            a.append(f"({s2}{x}{s1})")
        else:
            a.append(x)
    print(a[-1])