def dfs(u, v, n, a, b, kt):
    b[u] = False
    for i in range(1, n + 1):
        if a[u][i] and b[i]:
            if i == v:
                kt[0] = True
            dfs(i, v, n, a, b, kt)
            b[i] = True

def check(n, e, u, v):
    b = [True] * (n + 1)
    a = [[False] * (n + 1) for i in range(n + 1)]
    
    for edge in e:
        a[edge[0]][edge[1]] = True
    
    kt = [False] 
    dfs(u, v, n, a, b, kt)
    return kt[0]