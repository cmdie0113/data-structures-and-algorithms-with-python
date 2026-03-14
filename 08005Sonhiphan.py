from collections import *
t = int(input())
for _ in range(t):
    n = int(input())
    a = deque()
    a.append("1")
    kq = []

    for i in range(n):
        s = a.popleft()
        kq.append(s)
        a.append(s + "0")
        a.append(s + "1")
    
    print(" ".join(kq))