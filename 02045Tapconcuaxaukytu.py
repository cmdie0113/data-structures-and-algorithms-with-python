def tried(i, n, s, s1):
    for j in range(i, n):
        s1 += s[j]
        if len(s1) <= n:
            print(s1, end=' ')
        if j < n - 1:
            tried(j + 1, n, s, s1)
        s1 = s1[:-1]  # pop_back tương đương

t = int(input())
for _ in range(t):
    n = int(input())
    s = input()
    s = ''.join(sorted(s))  # sắp xếp chuỗi tăng dần
    tried(0, n, s, "")
    print()
