n = int(input())
a = list(map(int, input().split()))
b = []
m = int(input())
for i in a:
    if i!=m:
        b.append(i)
for i in b:
    print(i, end = " ")