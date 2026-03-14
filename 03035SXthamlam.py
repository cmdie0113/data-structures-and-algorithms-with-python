n = int(input())
a = list(map(int, input().split()))

b = [0] * (n + 2)
for i in a:
    b[i] = b[i - 1] + 1

print(n - max(b[1:n + 1]))