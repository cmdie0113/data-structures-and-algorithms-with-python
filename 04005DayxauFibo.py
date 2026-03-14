fib = [0] * 93
fib[1] = 1
fib[2] = 1
for i in range(3,93):
    fib[i] = fib[i-1] + fib[i-2]
def solve(n,i):
    while n>2:
        if i<=fib[n-2]:
            n-=2
        else:
            i-=fib[n-2]
            n-=1
    return 'A' if n==1 else 'B'
t= int(input())
for _ in range(t):
    n,i = map(int, input().split())
    print(solve(n,i))