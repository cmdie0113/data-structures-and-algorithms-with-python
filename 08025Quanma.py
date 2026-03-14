from collections import *
dx = [-2, -1, 1, 2, 2, 1, -1, -2]
dy = [1, 2, 2, 1, -1, -2, -2, -1]
def quanma(start, end):
    board = [[False] * 9 for _ in range(9)]
    q = deque()
    a = ord(start[0]) - ord('a') + 1
    b = int(start[1])
    c = ord(end[0]) - ord('a') + 1
    d = int(end[1])

    q.append((a,b,0))
    board[a][b] = True
    
    while q:
        x,y,steps = q.popleft()
        if x == c and y == d:
            return steps
        for i in range(8):
            u = x + dx[i]
            v = y + dy[i]
            if 1<=u<=8 and 1<=v<=8 and not board[u][v]:
                q.append((u,v,steps+1))
                board[u][v] = True
t = int(input())

for _ in range(t):
    start, end = input().split()
    print(quanma(start, end))