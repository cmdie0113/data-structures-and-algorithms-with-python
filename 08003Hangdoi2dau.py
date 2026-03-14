from collections import *
t = int(input())
a = deque()
for _ in range(t):
    s = input().strip().split()
    i = s[0]
    if i == "PUSHBACK":
        x = int(s[1])
        a.append(x)
    elif i == "PUSHFRONT":
        x = int(s[1])
        a.appendleft(x)
    elif i == "PRINTFRONT":
        print(a[0] if a else "NONE")
    elif i == "PRINTBACK":
        print(a[-1] if a else "NONE")
    elif i == "POPFRONT":
        if a:
            a.popleft()
    elif i == "POPBACK":
        if a:
            a.pop()
