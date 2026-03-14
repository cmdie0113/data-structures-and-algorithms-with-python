t = int(input())
for _ in range(t):
    a,b = map(int, input().split())
    kq = []
    while b%a != 0:
        c = b//a + 1
        kq.append(f"1/{c}")
        a = a*c - b
        b = b * c
    kq.append(f"1/{b//a}")
    print(" + ".join(kq))
