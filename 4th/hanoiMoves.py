def hanoiMoves(n_disks: int, D: list) -> int:
    frm, to, tmp = 1, 2, 3
    offset = 0
    for n in range(n_disks, 0, -1):
        pos = D[n - 1]
        if pos == frm:
            frm, to, tmp = frm, tmp, to
        elif pos == to:
            offset += 2 ** (n - 1)
            frm, to, tmp = tmp, to, frm
        else:
            return -1
    return offset


n = int(input())
D = []
while len(D) < n:
    D += list(map(int, input().split()))

print(hanoiMoves(n, D))