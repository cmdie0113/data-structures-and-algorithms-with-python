t = int(input())
for _ in range(t):
    s = input().strip() + " "
    a = []
    s1 = ""
    for x in s:
        if x == " ":
            a.append(s1)
            s1 = ""
        else:
            s1 += x
    while a:
        print(a.pop(), end = " ")
    print()