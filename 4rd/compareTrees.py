# 5.1, 5.2

import ast


def compareTrees(t1: list, t2: list):
    diffs = []

    def val(t, i):
        return t[i] if i < len(t) else None

    def walk(i):
        va, vb = val(t1, i), val(t2, i)
        if va is None and vb is None:
            return True
        if va != vb:
            diffs.append((i, va, vb))
            return False
        left = walk(2 * i + 1)
        right = walk(2 * i + 2)
        return left and right

    same = walk(0)
    return same, diffs


t1 = ast.literal_eval(input())
t2 = ast.literal_eval(input())
same, diffs = compareTrees(t1, t2)
print(same)
if not same:
    for i, va, vb in diffs:
        print(f"Узел с индексом {i}: в первом дереве {va}, во втором {vb}")