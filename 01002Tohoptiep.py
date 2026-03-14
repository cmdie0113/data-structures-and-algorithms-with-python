def next_combination(comb, n, k):
    i = k - 1
    while i >= 0 and comb[i] == n - k + i + 1:
        i -= 1
    if i < 0:
        return False  # Không còn tổ hợp tiếp theo
    comb[i] += 1
    for j in range(i + 1, k):
        comb[j] = comb[j - 1] + 1
    return True
t = int(input())
while t > 0:
    n, k = map(int, input().split())
    comb = list(map(int, input().split()))
    if next_combination(comb, n, k):
        print(*comb)
    else:
        for i in range(1, k + 1):
            print(i, end=' ')
        print()
    t -= 1
