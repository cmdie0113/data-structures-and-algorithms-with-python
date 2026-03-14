from itertools import product
def is_valid(s):
    if s[0] != '8' or s[-1] != '6':
        return False
    if '88' in s:
        return False
    if '6666' in s:
        return False
    return True
def generate(n):
    chars = ['6', '8']
    results = []
    for comb in product(chars, repeat=n):
        s = ''.join(comb)
        if is_valid(s):
            results.append(s)
    return results
n = int(input())
for s in generate(n):
    print(s)
