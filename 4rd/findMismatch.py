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


def isSymmetric(tree: list) -> bool:
    return findMismatch(tree) is None


tree = ast.literal_eval(input())
print(isSymmetric(tree))