from collections import deque

def collect_coins(coins: list[int], edges: list[list[int]]) -> int:
    n = len(coins)
    adj = [set() for _ in range(n)]
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)

    deg = [len(adj[i]) for i in range(n)]
    alive = [True] * n

    q = deque(i for i in range(n) if deg[i] <= 1 and coins[i] == 0)
    while q:
        u = q.popleft()
        if not alive[u]:
            continue
        alive[u] = False
        for v in adj[u]:
            if alive[v]:
                deg[v] -= 1
                if deg[v] <= 1 and coins[v] == 0:
                    q.append(v)

    for _ in range(2):
        leaves = [i for i in range(n) if alive[i] and deg[i] <= 1]
        for u in leaves:
            alive[u] = False
            for v in adj[u]:
                if alive[v]:
                    deg[v] -= 1

    m = sum(alive)
    return 2 * (m - 1) if m > 0 else 0

print(collect_coins([1, 0, 0, 0, 0, 1], [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]]))  # 2
print(collect_coins([0, 0, 0, 1, 1, 0, 0, 1], [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5], [5, 6], [5, 7]]))  # 2