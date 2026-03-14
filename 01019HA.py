def generate_ha(n, s):
    if len(s) == n:
        if s[-1] == 'A':
            print(s)
        return
    for ch in ['A', 'H']:
        if ch == 'H' and s[-1] == 'H':
            continue
        generate_ha(n, s + ch)

t = int(input())
for i in range(t):
    n = int(input())
    generate_ha(n, 'H')
