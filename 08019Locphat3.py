from collections import deque

t = int(input())
for _ in range(t):
    n = int(input())
    a = deque()
    kq = []

    a.append("6")
    a.append("8")

    d = 0

    while True:
        s = a.popleft()
        if len(s) > n:
            break
        kq.append(s)
        a.append(s + "6")
        a.append(s + "8")
        d+=1
    print(d)
    # In ra theo thứ tự ngược (giảm dần)
    while kq:
        print(kq.pop(), end=' ')
    print()