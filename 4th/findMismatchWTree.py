import ast


def findMismatch(tree: list):
    def val(i):
        return tree[i] if i < len(tree) else None

    def mirror(a, b):
        va, vb = val(a), val(b)
        if va is None and vb is None:
            return None
        if va != vb:
            return (a, b)
        return mirror(2 * a + 1, 2 * b + 2) or mirror(2 * a + 2, 2 * b + 1)

    return mirror(1, 2)


def printTree(tree: list) -> None:
    levels = len(tree).bit_length()
    width = 4 * 2 ** (levels - 1)
    for d in range(levels):
        span = width // 2 ** d
        line = [" "] * width
        for k in range(2 ** d):
            idx = 2 ** d - 1 + k
            v = tree[idx] if idx < len(tree) else None
            text = "." if v is None else str(v)
            start = k * span + (span - len(text)) // 2
            line[start:start + len(text)] = text
        print("".join(line).rstrip())


tree = ast.literal_eval(input())
mismatch = findMismatch(tree)

if mismatch is None:
    print(True)
else:
    a, _ = mismatch
    parent = (a - 1) // 2 + 1
    va = tree[a] if a < len(tree) else None
    vb = tree[mismatch[1]] if mismatch[1] < len(tree) else None
    printTree(tree)
    print(f"Данные расходятся в узле {parent} (несовпадающие значения: {va}, {vb})")
    print("Результат: False")
