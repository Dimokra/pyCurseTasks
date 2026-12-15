import ast

def findShortage(listPapers: list, k: int) -> int:
    s = sum(listPapers)
    k %= s
    for i, need in enumerate(listPapers):
        if k < need:
            return i
        k -= need
    return -1


listPapers = ast.literal_eval(input())
k = int(input())
print(findShortage(listPapers, k))