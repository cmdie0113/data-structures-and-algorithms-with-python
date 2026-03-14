def next_combination(comb, n, k):
    comb = comb[:]  # sao chép để không làm thay đổi bản gốc
    for i in range(k - 1, -1, -1):
        if comb[i] < n - k + i + 1:
            comb[i] += 1
            for j in range(i + 1, k):
                comb[j] = comb[j - 1] + 1
            return comb
    return None  # nếu không tồn tại tổ hợp tiếp theo

def solve():
    t = int(input())
    for _ in range(t):
        n, k = map(int, input().split())
        current = list(map(int, input().split()))
        next_comb = next_combination(current, n, k)

        if not next_comb:
            print(k)
        else:
            new_elements = set(next_comb) - set(current)
            print(len(new_elements))

solve()
