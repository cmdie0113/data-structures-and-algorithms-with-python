from itertools import *
def kt(ch):
    return ch in ('A', 'E')
a = input().strip().upper()
start = ord('A')
end = ord(a)
char_list = []
for i in range(start, end+1):
    char_list.append(chr(i))
s = ''.join(char_list)
for i in sorted(permutations(s)):
    perm_str = ''.join(i)
    valid = True
    for j in range(1, len(perm_str)-1):
        if kt(perm_str[j]) and not kt(perm_str[j-1]) and not kt(perm_str[j+1]):
            valid = False
            break
    if valid:
        print(perm_str)
