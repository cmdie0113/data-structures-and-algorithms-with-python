t = int(input())
while t>0:
    n = int(input())
    a = [int(i) for i in input().split()]
    a.sort()
    s1=0
    s2=0
    for i in range(0,len(a),2):
        s1 = s1*10 + a[i]
    for i in range(1,len(a),2):
        s2 = s2*10 + a[i]
    print(s1+s2)
    t-=1