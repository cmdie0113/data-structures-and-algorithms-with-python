t = int(input())
for i in range(t):
    n, m, k = map(int, input().split())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    c = list(map(int, input().split()))

    d = []
    i = j = z = 0
    while i < n and j < m and z < k:
        if a[i] == b[j] and a[i] == c[z]:
            d.append(a[i])
            i += 1
            j += 1
            z += 1
        elif a[i] < b[j]:
            i += 1
        elif b[j] < c[z]:
            j += 1
        else:
            z += 1

    if not d:
        print("NO")
    else:
        print(*d)
