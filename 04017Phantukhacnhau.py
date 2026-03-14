t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    b.append(0)
    kq =0
    for i in range(n):
        if a[i] != b[i]:
            kq = i+1
            break
    print(kq)