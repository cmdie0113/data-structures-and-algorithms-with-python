from collections import deque

t = int(input())
for _ in range(t):
    n = int(input())
    a = deque()
    a.append(1)
    ans = 0

    while a:
        x = a.popleft()
        if x > n:
            continue
        ans += 1
        a.append(x * 2)
        a.append(x * 2 + 1)

    print(ans)

