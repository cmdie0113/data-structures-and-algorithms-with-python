t = int(input())
for i in range(t):
    n = int(input())
    nums = list(map(int, input().split()))
    
    from collections import Counter
    b = Counter(nums)

    # Chuyển về danh sách các cặp (giá trị, tần suất)
    c = list(b.items())

    # Sắp xếp: tần suất giảm dần, nếu bằng nhau thì giá trị tăng dần
    c.sort(key=lambda item: (-item[1], item[0]))

    # In kết quả
    for value, freq in c:
        print((str(value) + ' ') * freq, end='')
    print()
