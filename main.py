"""64-maze shortest path: big-int bitboard BFS, one integer per grid."""


def solve(data, TAB):
    out = []
    toks = data.split()
    pos = 1
    T = int(toks[0])
    for _ in range(T):
        R = int(toks[pos])
        C = int(toks[pos + 1])
        pos += 2
        W = C + 2
        open_m = 0
        sbit = ebit = -1
        for r in range(R):
            row = toks[pos]
            pos += 1
            i = row.find(b'S')
            if i >= 0:
                sbit = r * W + 1 + i
            i = row.find(b'E')
            if i >= 0:
                ebit = r * W + 1 + i
            open_m |= int(row.translate(TAB)[::-1], 2) << (r * W + 1)
        f = 1 << sbit
        seen = f
        steps = 0
        ans = -1
        goal = 1 << ebit
        while f:
            if f & goal:
                ans = steps
                break
            steps += 1
            f = ((f << 1) | (f >> 1) | (f << W) | (f >> W)) & open_m & ~seen
            seen |= f
        out.append(str(ans).encode())
    return out


TAB = bytes.maketrans(b'.#SE', b'1011')


def main():
    import os

    ind = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    outd = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = os.listdir(ind)[0]
    with open(os.path.join(ind, name), 'rb') as fh:
        data = fh.read()
    res = solve(data, TAB)
    os.makedirs(outd, exist_ok=True)
    with open(os.path.join(outd, name[:-3] + '.out'), 'wb') as fh:
        fh.write(b'\n'.join(res) + b'\n')


main()
