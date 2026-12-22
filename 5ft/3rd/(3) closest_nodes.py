from bisect import bisect_left, bisect_right

def closest_nodes(root: list, queries: list[int]) -> list[list[int]]:
    values = sorted(set(x for x in root if x is not None))
    answer = []

    for q in queries:
        i = bisect_right(values, q)
        mn = values[i - 1] if i > 0 else -1
        j = bisect_left(values, q)
        mx = values[j] if j < len(values) else -1
        answer.append([mn, mx])
    return answer

print(closest_nodes([6, 2, 13, 1, 4, 9, 15, None, None, None, None, None, None, None, 14], [2, 5, 16]))
print(closest_nodes([4, None, 9], [3]))