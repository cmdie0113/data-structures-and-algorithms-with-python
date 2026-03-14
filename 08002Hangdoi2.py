from collections import deque

t = int(input())
q = deque()

for _ in range(t):
    parts = input().split()
    cmd = parts[0]
    
    if cmd == "PUSH":
        x = int(parts[1])
        q.append(x)
    elif cmd == "PRINTFRONT":
        print("NONE" if not q else q[0])
    elif cmd == "POP":
        if q:
            q.popleft()
