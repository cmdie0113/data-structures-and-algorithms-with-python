t = int(input())
for _ in range(t):
    n = int(input())
    a = [0] + list(map(int, input().split()))  # thêm phần tử 0 để chỉ số bắt đầu từ 1
    b = [0] * (n + 1)
    st = []

    for i in range(n, 0, -1):
        while st and st[-1] <= a[i]:
            st.pop()
        if not st:
            b[i] = -1
        else:
            b[i] = st[-1]
        st.append(a[i])

    print(' '.join(map(str, b[1:])))
