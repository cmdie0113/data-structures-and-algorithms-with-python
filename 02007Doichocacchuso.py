def sx(s):
    return(''.join(sorted(s, reverse=True)))
t = int(input())
for _ in range(t):
    n = int(input())
    a = input()
    print(sx(a))