def tree_values(node):
    res, stack = [], [node]
    while stack:
        cur = stack.pop()
        if cur:
            res.append(cur.val)
            stack.append(cur.left)
            stack.append(cur.right)
    return res