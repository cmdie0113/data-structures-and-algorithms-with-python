t = int(input())
a = []
for _ in range(t):
    s = input().strip()
    if s.startswith("PUSH"):
        x,y = s.split()
        a.append(int(y))
    elif s == "POP":
        if a:
            a.pop()
    elif s == "PRINT":
        if a:
            print(a[-1])
        else:
            print("NONE")