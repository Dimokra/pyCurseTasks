import ast

def groupAnagrams(words: list) -> list:
    groups = {}
    for w in words:
        key = "".join(sorted(w.lower()))
        groups.setdefault(key, []).append(w)
    result = [sorted(group) for group in groups.values()]
    return sorted(result, key=len)


words = ast.literal_eval(input())
print(groupAnagrams(words))