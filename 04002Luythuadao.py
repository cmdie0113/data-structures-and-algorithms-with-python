def reverse_number(s):
    return int(s[::-1].lstrip('0') or '0')

MOD = 10**9 + 7
t = int(input())
for _ in range(t):
    s = input().strip()
    n = int(s)
    r = reverse_number(s)
    print(pow(n, r, MOD))


