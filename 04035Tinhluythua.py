modulo = 10**9+7
while True:
    a, b = map(int, input().split())
    if a == 0 and b == 0:
        break
    print(pow(a, b,modulo))