t = int(input())
for _ in range(t):
    s = input()
    s1 = []
    ans = tmp = 0
    for x in s:
        if not s1:
            s1.append(x)
        elif s1[-1] == '[' and x == ']':
            s1.pop()
            tmp += 2
        elif s1[-1] == ']' and x == '[':
            ans += len(s1) + tmp
            s1.pop()
        else:
            s1.append(x)
        if not s1:
            tmp = 0
    print(ans)
