import ast

def longestCommonPrefix(strs: list) -> str:
    if not strs:
        return ""
    prefix = strs[0].lower()
    for s in strs[1:]:
        while not s.lower().startswith(prefix):
            prefix = prefix[:-1]
        if not prefix:
            break
    return strs[0][:len(prefix)]


strs = ast.literal_eval(input())
print(f'"{longestCommonPrefix(strs)}"')