def process_case(n, k, old):
    old_set = set(old)
    a = old[:]
    
    i = k - 1
    while i >= 0 and a[i] == n - k + i + 1:
        i -= 1

    if i < 0:
        return k  # Tổ hợp cuối cùng → tất cả phần tử mới

    a[i] += 1
    for j in range(i + 1, k):
        a[j] = a[j - 1] + 1

    return sum(x not in old_set for x in a)

for _ in range(int(input())):
    n, k = map(int, input().split())
    old = list(map(int, input().split()))
    print(process_case(n, k, old))
