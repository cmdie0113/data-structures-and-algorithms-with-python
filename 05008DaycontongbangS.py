import sys
input = sys.stdin.readline

t = int(input())
for _ in range(t):
    n, s = map(int, input().split())
    a = list(map(int, input().split()))
    possible = {0}
    for num in a:
        new_possible = set()
        for x in possible:
            if x + num <= s:
                new_possible.add(x + num)
        possible |= new_possible  # cập nhật tập tổng có thể đạt
        if s in possible:
            break  # thoát sớm nếu đã có tổng s
    print("YES" if s in possible else "NO")
