t = int(input())
for i in range(t):
    n, x = map(int, input().split())
    a = list(map(int, input().split()))
    
    # Tạo danh sách chứa giá trị và chỉ số ban đầu
    indexed_a = [(a[i], i) for i in range(n)]

    # Sắp xếp theo khoảng cách với x, nếu bằng nhau thì theo chỉ số ban đầu
    indexed_a.sort(key=lambda item: (abs(item[0] - x), item[1]))

    # In ra kết quả
    for value, i in indexed_a:
        print(value, end=" ")
    print()
