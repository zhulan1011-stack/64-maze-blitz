import os

def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = next(n for n in os.listdir(in_dir) if n.endswith('.in'))
    raw = open(in_dir + '/' + name, 'rb').read()
    if b'\r' in raw:
        raw = raw.replace(b'\r\n', b'\n')
    lines = raw.split(b'\n')
    T = int(lines[0])
    out = []
    i = 1
    ap = out.append
    for _ in range(T):
        rc = lines[i].split(); i += 1
        R = int(rc[0]); C = int(rc[1])
        rows = lines[i:i+R]; i += R
        wall = b'#' * (C + 2)
        grid = b'\n'.join([wall] + [b'#' + r + b'#' for r in rows] + [wall])
        s = grid.find(b'S'); e = grid.find(b'E')
        ap(str(bfs(grid, C + 3, s, e, R * C)))
    open(out_dir + '/' + name[:-3] + '.out', 'w').write('\n'.join(out) + '\n')

def bfs(grid, stride, s, e, cells):
    # Threshold 0 = always bidirectional: measured faster at every size in
    # the lab suite (~25% on 62x62 mazes, ~9% on p1-practice, tied on
    # 120x120), so the plain BFS below is a never-selected fallback.
    if cells <= 0:
        seen = bytearray(len(grid))
        seen[s] = 1
        q = [s]; head = 0; dist = 0
        g = grid
        while head < len(q):
            dist += 1
            end = len(q)
            while head < end:
                u = q[head]; head += 1
                v = u - 1
                if not seen[v] and g[v] != 35:
                    if v == e: return dist
                    seen[v] = 1; q.append(v)
                v = u + 1
                if not seen[v] and g[v] != 35:
                    if v == e: return dist
                    seen[v] = 1; q.append(v)
                v = u - stride
                if not seen[v] and g[v] != 35:
                    if v == e: return dist
                    seen[v] = 1; q.append(v)
                v = u + stride
                if not seen[v] and g[v] != 35:
                    if v == e: return dist
                    seen[v] = 1; q.append(v)
        return -1
    n = len(grid)
    dS = [-1]*n; dE = [-1]*n
    dS[s] = 0; dE[e] = 0
    fS = [s]; fE = [e]
    g = grid
    while fS and fE:
        if len(fS) <= len(fE):
            d = dS[fS[0]] + 1
            nxt = []
            for u in fS:
                for v in (u-1, u+1, u-stride, u+stride):
                    if dS[v] < 0 and g[v] != 35:
                        if dE[v] >= 0: return d + dE[v]
                        dS[v] = d; nxt.append(v)
            fS = nxt
        else:
            d = dE[fE[0]] + 1
            nxt = []
            for u in fE:
                for v in (u-1, u+1, u-stride, u+stride):
                    if dE[v] < 0 and g[v] != 35:
                        if dS[v] >= 0: return d + dS[v]
                        dE[v] = d; nxt.append(v)
            fE = nxt
    return -1

if __name__ == '__main__':
    main()
