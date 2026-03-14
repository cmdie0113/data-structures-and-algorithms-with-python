a = [0,1]
for i in range(2,93):
    a.append(a[i-2] + a[i-1])
t = int(input())
print(a[t])