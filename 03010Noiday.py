import heapq
t = int(input())
for i in range(t):
    n = int(input())
    b = list(map(int, input().split()))
    heapq.heapify(b)
    kq = 0
    while len(b) > 1:
        a1 = heapq.heappop(b)
        a2 = heapq.heappop(b)
        kq += a1 + a2
        heapq.heappush(b, a1 + a2)
    print(kq)
