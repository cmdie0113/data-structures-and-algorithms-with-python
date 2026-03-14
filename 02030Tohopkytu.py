from itertools import *
a,k = input().split()
k = int(k)
start = ord('A')
end = ord(a)
char_list= []
for i in range(start, end+1):
    char_list.append(chr(i))
s = ''.join(char_list)
for i in combinations_with_replacement(s,k):
    print(''.join(map(str,i)))