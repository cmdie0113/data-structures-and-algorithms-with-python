t = int(input())
for _ in range(t):
    s = input().strip()
    a = []
    kq = ""
    for i in range(len(s) + 1):
        a.append(i+1)
        if i==len(s) or s[i] == 'I':
            while a:
                kq+=str(a.pop())
    print(kq)