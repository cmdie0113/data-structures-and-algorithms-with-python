t = int(input())
for _ in range(t):
    d = int(input())
    s = input()
    a = [0] * 256
    maxa = 0
    for x in s:
        a[ord(x)] += 1
        maxa = max(maxa, a[ord(x)])
    if maxa > (len(s) + 1) // d:
        print(-1)
    else: 
        print(1)