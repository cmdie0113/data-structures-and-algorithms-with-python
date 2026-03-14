import sys
a = []
for i in sys.stdin:
    s = i.strip().split()
    if not s:
        continue
    if s[0] == "push":
        a.append(int(s[1]))
    elif s[0] == "pop":
        if a:
            a.pop()
    elif s[0] == "show":
        if not a:
            print("empty")
        else:
            print(' '.join(map(str,a)))