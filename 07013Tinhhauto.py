t = int(input())
for _ in range(t):
    s = input().strip()
    a = []
    for i in s:
        if i in '+-*/':
            b = a.pop()
            c = a.pop()
            if i == '+':
                c+=b
            elif i == '-':
                c-=b
            elif i == '*':
                c*=b
            else:
                c//=b
            a.append(c)
        else:
            a.append(int(i)) 
    print(a[0])