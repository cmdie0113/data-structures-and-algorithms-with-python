def dfs(u, v, n, count, a, b, M):
    b[u] = True
    for i in range(1, n + 1):
        if not b[i] and a[u][i]:
            if i == v and count + 1 > M[0]:
                M[0] = count + 1
            dfs(i, v, n, count + 1, a, b, M)
    b[u] = False

def graphFunction(n, e, u, v):
    a = [[False] * (n + 1) for _ in range(n + 1)]
    for edge in e:
        a[edge[0]][edge[1]] = True
        a[edge[1]][edge[0]] = True

    b = [False] * (n + 1)
    M = [-1]  # Dùng list để truyền tham chiếu giống biến toàn cục

    dfs(u, v, n, 0, a, b, M)

    return M[0]
