def hn(n, a, b, c):
    if n==1:
        print(f"{a} -> {c}")
        return
    hn(n-1, a,c,b)
    hn(1, a,b,c)
    hn(n-1, b,a,c)
n = int(input())
hn(n, 'A', 'B', 'C')