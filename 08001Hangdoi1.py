from collections import deque
t = int(input())
for _ in range(t):
    n = int(input())
    q = deque()
    for _ in range(n):
        cmd = input().split()
        x = int(cmd[0])
        
        if x == 1:
            print(len(q))
        elif x == 2:
            print("YES" if not q else "NO")
        elif x == 3:
            y = int(cmd[1])
            q.append(y)
        elif x == 4:
            if q:
                q.popleft()
        elif x == 5:
            print(-1 if not q else q[0])
        elif x == 6:
            print(-1 if not q else q[-1])
