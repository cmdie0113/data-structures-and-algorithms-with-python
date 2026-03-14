a = [1000, 500, 200, 100, 50, 20, 10, 5, 2, 1]
n = int(input())
while n>0:
    s = int(input())
    d = 0
    while s>0:
        for i in a:
            if s>=i:
                s-=i
                d+=1
                break
    print(d)
    n-=1