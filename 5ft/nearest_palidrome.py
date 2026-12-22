def nearest_palindrome(n: str) -> str:
    num = int(n)
    L = len(n)

    cands = {10**L + 1, 10**(L - 1) - 1}
    prefix = int(n[:(L + 1) // 2])

    for p in (prefix - 1, prefix, prefix + 1):
        if p < 0:
            continue
        s = str(p)
        if L % 2 == 0:
            cands.add(int(s + s[::-1]))
        else:
            cands.add(int(s + s[-2::-1]))

    cands.discard(num)
    return str(min(cands, key=lambda c: (abs(c - num), c)))


print(nearest_palindrome("123"))
print(nearest_palindrome("1"))
print(nearest_palindrome("0"))