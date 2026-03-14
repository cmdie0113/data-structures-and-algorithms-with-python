def quaylui(start, path):
    for i in range(start, n):
        if not path or a[i] > path[-1]:
            new_path = path + [a[i]]
            if len(new_path) > 1:
                kq.append(new_path)
            quaylui(i+1, new_path)
def sx(x):
    return ' '.join(map(str, x))
n = int(input())
a = list(map(int, input().split()))
kq = []
quaylui(0, [])
kq_sorted = sorted(kq, key=sx)
for i in kq_sorted:
    s = ' '.join(map(str, i))
    print(s)
