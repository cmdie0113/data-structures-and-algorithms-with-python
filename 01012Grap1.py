t = int(input())
for i in range(t):
    n = int(input())
    gray = ['0', '1']
    for j in range(2, n + 1):
        gray = ['0' + x for x in gray] + ['1' + x for x in reversed(gray)]
    print(' '.join(gray))
