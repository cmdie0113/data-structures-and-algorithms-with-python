t = int(input())
for _ in range(t):
    s = input().strip()
    a = []
    for i in range(len(s) -1, -1, -1):
        if s[i] in '+-*/':
            b = a.pop()
            c = a.pop()
            if s[i] == '+':
                a.append(b+c)
            elif s[i] == '-':
                a.append(b-c)
            elif s[i] == '*':
                a.append(b*c)
            else:
                a.append(int(b/c))
        else:
            a.append(int(s[i]))
    print(a[0])