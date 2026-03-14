from collections import deque
t = int(input())
for _ in range(t):
    n = int(input())

    visited = [False] * (n + 1)
    a = deque()
    a.append(("1", 1 % n))
    visited[1 % n] = True

    while a:
        s, r = a.popleft()
        if r == 0:
            print(s)
            break

        r0 = (r * 10) % n
        if not visited[r0]:
            visited[r0] = True
            a.append((s + "0", r0))

        r1 = (r * 10 + 1) % n
        if not visited[r1]:
            visited[r1] = True
            a.append((s + "1", r1))
