t = int(input())
for _ in range(t):
    s = input().strip()
    a = [-1]
    kq = 0
    for i in range(len(s)):
        if s[i] == '(':
            a.append(i)
        else:
            a.pop()
            if a:
                kq = max(kq, i-a[-1])
            else:
                a.append(i)
    print(kq)