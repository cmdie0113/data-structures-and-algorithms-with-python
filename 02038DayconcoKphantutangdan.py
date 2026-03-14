def print_combination(a):
    print(' '.join(map(str, a)))
def tried(i, n, k, a, b):
    for j in range(i, n):
        b.append(a[j])
        if len(b) == k:
            print_combination(b)
        else:
            tried(j+1, n, k, a, b)
        b.pop()
t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    a.sort()
    b = []
    tried(0, n, k, a, b)