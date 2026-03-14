T = int(input())
a = [0] * 51
a[1], a[2], a[3] = 1, 2, 4
for i in range(4, 51):
    a[i] = a[i - 1] + a[i - 2] + a[i - 3]
for _ in range(T):
    n = int(input())
    print(a[n])
