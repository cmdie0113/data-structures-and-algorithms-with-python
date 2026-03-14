def tried(i,j):
    global kq,s
    for k in range(j,n):
        s -= a[k]
        if s==0:
            kq=i
            return
        elif s>0:
            tried(i+1, j+1)
        if kq > -1:
            return
        s+=a[k]
n,s = map(int, input().split())
a = list(map(int, input().split()))
a.sort(reverse=True)
kq = -1
tried(1,0)
print(kq)