n, k = map(int, input().split())
a = list(map(int, input().split()))
ans = 0
b = [0] * n
def check():
    return sum(a[i] for i in range(n) if b[i]) == k
def print_subset():
    for i in range(n):
        if b[i]:
            print(a[i], end=" ")
    print()
def tried(i):
    global ans
    for j in [0, 1]:
        b[i - 1] = j
        if i == n:
            if check():
                ans += 1
                print_subset()
        else:
            tried(i + 1)
tried(1)
print(ans)

