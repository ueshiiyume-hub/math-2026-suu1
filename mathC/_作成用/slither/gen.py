"""スリザーリンク：ループを作る → 数字 → 唯一解を保ったまま数字を減らす。
難易度：L0＝となりの点・数字のルールだけで解ける、L1＝「仮に置いて矛盾」が1段 要る。"""
import random, json, sys

class G:
    def __init__(s, R, C):
        s.R, s.C = R, C
        s.E = []  # (kind, r, c)  h: (r,c)-(r,c+1) 点, v: (r,c)-(r+1,c)
        s.idx = {}
        for r in range(R + 1):
            for c in range(C):
                s.idx[('h', r, c)] = len(s.E); s.E.append(('h', r, c))
        for r in range(R):
            for c in range(C + 1):
                s.idx[('v', r, c)] = len(s.E); s.E.append(('v', r, c))
        s.cellE = {}
        for r in range(R):
            for c in range(C):
                s.cellE[(r, c)] = [s.idx[('h', r, c)], s.idx[('h', r + 1, c)], s.idx[('v', r, c)], s.idx[('v', r, c + 1)]]
        s.vertE = {}
        for r in range(R + 1):
            for c in range(C + 1):
                L = []
                if c > 0: L.append(s.idx[('h', r, c - 1)])
                if c < C: L.append(s.idx[('h', r, c)])
                if r > 0: L.append(s.idx[('v', r - 1, c)])
                if r < R: L.append(s.idx[('v', r, c)])
                s.vertE[(r, c)] = L
        s.ends = []
        for k, r, c in s.E:
            s.ends.append(((r, c), (r, c + 1)) if k == 'h' else ((r, c), (r + 1, c)))
        s.edgeCells = [[] for _ in s.E]
        for cell, es in s.cellE.items():
            for e in es: s.edgeCells[e].append(cell)

def propagate(g, clues, st):
    """st: list of -1/0/1。矛盾なら False。"""
    changed = True
    while changed:
        changed = False
        for v, es in g.vertE.items():
            y = sum(1 for e in es if st[e] == 1); u = [e for e in es if st[e] == -1]
            if y > 2 or (y == 1 and not u): return False
            if y == 2 and u:
                for e in u: st[e] = 0
                changed = True
            elif y == 1 and len(u) == 1:
                st[u[0]] = 1; changed = True
            elif y == 0 and len(u) == 1:
                st[u[0]] = 0; changed = True
        for cell, n in clues.items():
            es = g.cellE[cell]
            y = sum(1 for e in es if st[e] == 1); u = [e for e in es if st[e] == -1]
            if y > n or y + len(u) < n: return False
            if u and y == n:
                for e in u: st[e] = 0
                changed = True
            elif u and y + len(u) == n:
                for e in u: st[e] = 1
                changed = True
        if not changed:
            r = loopcheck(g, clues, st)
            if r is False: return False
            if r == 'changed': changed = True
    return True

def loopcheck(g, clues, st):
    # 線の つながりを 調べる：閉じた 輪が あれば それで 全部でないと だめ。
    # 端どうしを つなぐと 輪が 閉じて しまう 線（ほかに 線が 残る とき）は 引けない。
    par = {}
    def f(x):
        while par.get(x, x) != x:
            par[x] = par.get(par[x], par[x]); x = par[x]
        return x
    ys = [e for e in range(len(g.E)) if st[e] == 1]
    if not ys: return True
    cyc = False
    for e in ys:
        a, b = g.ends[e]; ra, rb = f(a), f(b)
        if ra == rb: cyc = True
        else: par[ra] = rb
    roots = set(f(g.ends[e][0]) for e in ys)
    if cyc:
        if len(roots) > 1: return False
        ch = False
        for e in range(len(g.E)):
            if st[e] == -1: st[e] = 0; ch = True
        for cell, n in clues.items():
            if sum(st[e] for e in g.cellE[cell]) != n: return False
        return 'changed' if ch else True
    # 小さな 輪を 作る 線は 引けない
    ch = False
    for e in range(len(g.E)):
        if st[e] != -1: continue
        a, b = g.ends[e]
        if a in par or any(st[x] == 1 for x in g.vertE[a]):
            if f(a) == f(b) and (any(st[x] == 1 for x in g.vertE[a]) and any(st[x] == 1 for x in g.vertE[b])):
                # 閉じると 1つの 輪。これで 全部の 線 かつ 数字が 合う 場合 だけ よい
                if len(roots) > 1:
                    st[e] = 0; ch = True
                else:
                    t = st[:]; t[e] = 1
                    for x in range(len(t)):
                        if t[x] == -1: t[x] = 0
                    ok = all(sum(t[x] for x in g.cellE[cell]) == n for cell, n in clues.items())
                    if not ok: st[e] = 0; ch = True
    return 'changed' if ch else True

def solved(st): return all(x != -1 for x in st)

def count(g, clues, st, lim=2):
    st = st[:]
    if not propagate(g, clues, st): return 0, None
    if solved(st): return 1, st
    # 分岐：数字のまわり・端に近い 未定の 辺
    best = None
    for v, es in g.vertE.items():
        y = sum(1 for e in es if st[e] == 1)
        if y == 1:
            u = [e for e in es if st[e] == -1]
            if u: best = u[0]; break
    if best is None: best = st.index(-1)
    tot, sol = 0, None
    for val in (1, 0):
        t = st[:]; t[best] = val
        n, s2 = count(g, clues, t, lim - tot)
        if n: sol = sol or s2
        tot += n
        if tot >= lim: break
    return tot, sol

def solve_level(g, clues, maxlv=1):
    """0: 伝播だけ, 1: 1段の 仮定, None: それ以上"""
    st = [-1] * len(g.E)
    if not propagate(g, clues, st): return None
    if solved(st): return 0
    if maxlv < 1: return None
    while True:
        prog = False
        for e in range(len(g.E)):
            if st[e] != -1: continue
            for val in (1, 0):
                t = st[:]; t[e] = val
                if not propagate(g, clues, t):
                    st[e] = 1 - val
                    if not propagate(g, clues, st): return None
                    prog = True; break
            if solved(st): return 1
        if not prog: return None

def make_loop(R, C, rnd, fill=0.5):
    for _ in range(2000):
        cells = {(rnd.randrange(R), rnd.randrange(C))}
        target = max(2, int(R * C * fill))
        tries = 0
        while len(cells) < target and tries < 4000:
            tries += 1
            r, c = rnd.choice(list(cells))
            dr, dc = rnd.choice([(0, 1), (1, 0), (0, -1), (-1, 0)])
            n = (r + dr, c + dc)
            if not (0 <= n[0] < R and 0 <= n[1] < C) or n in cells: continue
            t = cells | {n}
            if ok_region(t, R, C): cells = t
        if len(cells) >= target * 0.8 and ok_region(cells, R, C): return cells
    raise RuntimeError

def ok_region(cells, R, C):
    # 角だけで 接する ところが ない
    for r in range(-1, R):
        for c in range(-1, C):
            a = (r, c) in cells; b = (r, c + 1) in cells; d = (r + 1, c) in cells; e = (r + 1, c + 1) in cells
            if (a and e and not b and not d) or (b and d and not a and not e): return False
    # 外側が つながっている（穴が ない）
    out = {(r, c) for r in range(-1, R + 1) for c in range(-1, C + 1)} - cells
    st = [(-1, -1)]; seen = {(-1, -1)}
    while st:
        r, c = st.pop()
        for dr, dc in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            n = (r + dr, c + dc)
            if n in out and n not in seen: seen.add(n); st.append(n)
    return len(seen) == len(out)

def loop_edges(g, cells):
    st = [0] * len(g.E)
    for (r, c), es in g.cellE.items():
        pass
    for e, (k, r, c) in enumerate(g.E):
        if k == 'h': a, b = (r - 1, c), (r, c)
        else: a, b = (r, c - 1), (r, c)
        st[e] = 1 if ((a in cells) != (b in cells)) else 0
    return st

def make_puzzle(R, C, seed, want, keep_min=0, fill=0.5):
    """want: 0 → 伝播だけで解ける, 1 → 1段の 仮定が 要る（伝播だけでは 解けない）"""
    rnd = random.Random(seed)
    g = G(R, C)
    cells = make_loop(R, C, rnd, fill)
    sol = loop_edges(g, cells)
    full = {cell: sum(sol[e] for e in es) for cell, es in g.cellE.items()}
    clues = dict(full)
    order = list(clues); rnd.shuffle(order)
    order.sort(key=lambda c: 0 if full[c] == 0 else 1)  # 0 から 先に 消す
    for cell in order:
        if len(clues) <= keep_min: break
        t = dict(clues); del t[cell]
        lv = solve_level(g, t, maxlv=want)
        if lv is None: continue
        n, _ = count(g, t, [-1] * len(g.E))
        if n != 1: continue
        clues = t
    lv = solve_level(g, clues, maxlv=1)
    n, s2 = count(g, clues, [-1] * len(g.E))
    assert n == 1 and s2 == sol
    return dict(R=R, C=C, clues=[[clues.get((r, c), -1) for c in range(C)] for r in range(R)],
                sol=sol, level=lv, nclue=len(clues))

if __name__ == '__main__':
    R, C, want, seed = map(int, sys.argv[1:5])
    p = make_puzzle(R, C, seed, want)
    print(p['level'], p['nclue'])
    for row in p['clues']: print(' '.join('.' if x < 0 else str(x) for x in row))
