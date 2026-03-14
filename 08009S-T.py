def min_steps(a, b):
    steps = 0
    while b > a:
        if b % 2 == 0:
            b //= 2
        else:
            b += 1
        steps += 1
    return steps + (a - b)

t = int(input())
for _ in range(t):
    a, b = map(int, input().split())
    print(min_steps(a, b))
