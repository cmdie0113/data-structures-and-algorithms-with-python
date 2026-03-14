def tcs(n):
    s = str(n)
    s1 = 0
    for i in s:
        s1+=int(i)
    return s1
t = int(input())
while t>0:
    s,d = map(int, input().split())
    left = 10**(d-1)
    right = 10**d - 1
    kq = 0
    for i in range(left, right, 1):
        if tcs(i)==s:
            kq=i
            break
    if kq==0:
        kq=-1
    print(kq)
    t-=1