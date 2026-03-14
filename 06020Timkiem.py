t = int(input())
while(t>0):
    kt = False
    n,m = map(int, input().split())
    a = (int(i) for i in input().split())
    for i in a:
        if i==m:
            kt = True
            print(1)
            break
    if kt==False:
        print(-1)
    t-=1