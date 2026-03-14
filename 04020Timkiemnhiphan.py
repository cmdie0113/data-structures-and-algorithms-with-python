t = int(input())
for _ in range(t):
    n,k = map(int, input().split())
    a = list(map(int, input().split()))
    kq = -1
    for i in range(n):
        if a[i]==k:
            kq = i+1
            break
    if kq==-1:
        print("NO")
    else:
        print(kq)