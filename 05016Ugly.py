def generate_ugly_numbers(n):
    ugly = [0] * n
    ugly[0] = 1
    i2 = i3 = i5 = 0
    next2, next3, next5 = 2, 3, 5

    for i in range(1, n):
        ugly[i] = min(next2, next3, next5)
        if ugly[i] == next2:
            i2 += 1
            next2 = ugly[i2] * 2
        if ugly[i] == next3:
            i3 += 1
            next3 = ugly[i3] * 3
        if ugly[i] == next5:
            i5 += 1
            next5 = ugly[i5] * 5
    return ugly

# Đọc input và xử lý test
T = int(input())
ns = [int(input()) for _ in range(T)]

max_n = max(ns)
ugly_numbers = generate_ugly_numbers(max_n)

for n in ns:
    print(ugly_numbers[n - 1])

