t = int(input())
modulo = 10**9 + 7
for i in range(t):
    a, b = map(int, input().split())
    print(pow(a,b,modulo))