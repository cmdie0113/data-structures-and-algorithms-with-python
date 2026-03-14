from collections import deque

t = int(input())
for _ in range(t):
    n = int(input())
    q = deque()
    q.append("9")
    while True:
        s = q.popleft()
        if int(s) % n == 0:
            print(s)
            break
        q.append(s + "0")
        q.append(s + "9")
