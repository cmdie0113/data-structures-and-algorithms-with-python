n = int(input())
a = list(map(int, input().split()))
b = set()
kt = []
for i in a:
    if i not in b:
        b.add(i)
        kt.append(i)
for i in kt:
    print(i, end = " ")