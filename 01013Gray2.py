def binary_to_gray(s):
    return s[0] + ''.join(str(int(s[i - 1]) ^ int(s[i])) for i in range(1, len(s)))

for _ in range(int(input())):
    print(binary_to_gray(input().strip()))
