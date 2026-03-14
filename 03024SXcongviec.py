t = int(input())
for i in range(t):
    n = int(input())
    a = [tuple(map(int, input().split())) for i in range(n)]

    # Sắp xếp theo điểm kết thúc, nếu bằng nhau thì theo điểm bắt đầu
    a.sort(key=lambda x: (x[1], x[0]))

    ans = 0
    tmp = 0
    for start, end in a:
        if start >= tmp:
            ans += 1
            tmp = end
    print(ans)
