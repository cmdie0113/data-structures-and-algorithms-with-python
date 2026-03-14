def is_valid(s, k):
    count = 0
    found = False
    for ch in s:
        count = count + 1 if ch == 'A' else 0
        if count == k:
            if found:
                return False
            found = True
        if count > k:
            return False
    return found
def generate(n, k, s='', result=None):
    if result is None:
        result = []
    if len(s) == n:
        if is_valid(s, k):
            result.append(s)
        return result
    generate(n, k, s + 'A', result)
    generate(n, k, s + 'B', result)
    return result
n, k = map(int, input().split())
result = generate(n, k)
print(len(result))
print('\n'.join(result))
