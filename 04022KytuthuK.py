t = int(input())
while t>0:
    n,k = map(int, input().split())
    kq = 1
    while k%2==0:
        kq+=1
        k/=2
    print(chr(ord('A')+kq-1))
    t-=1