def solve(a,n):
    for i in range(n//2):
        if a[i][1] + a[n-i-1][1] != n-1:
            return False
        return True
t = int(input())
for _ in range(t):
    n= int(input())
    a = list(map(int, input().split()))
    index_a = [(a[i],i) for i in range(n)]
    index_a.sort()
    if solve(index_a,n):
        print("Yes")
    else:
        print("No")