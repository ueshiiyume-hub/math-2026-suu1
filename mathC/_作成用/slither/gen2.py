"""スリザーリンク 問題づくり（2版、2026-12-14）
- ループは 盤の 全体を 通る：全部の マスから 始めて、外側に 面した マスを けずって いく（くねくねした 輪）
- 数字は 点対称（180°回転）の 組で 減らす。込み合った ところから 先に 消す
- 見た目の 条件：どの 3×3 の 窓にも 数字が ある、2×2 が 全部 数字の ところが ない、0 は 少なめ
答えが 1通りか・どの 考え方で 解けるかは gen.py の ソルバー（propagate・count・solve_level）"""
import random
from gen import G, count, solve_level, loop_edges

def connected(cells):
    if not cells: return False
    s = next(iter(cells)); st = [s]; seen = {s}
    while st:
        r, c = st.pop()
        for d in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            n = (r + d[0], c + d[1])
            if n in cells and n not in seen: seen.add(n); st.append(n)
    return len(seen) == len(cells)

def diag_ok(cells, r0, c0, R, C):
    for r in range(r0 - 1, r0 + 1):
        for c in range(c0 - 1, c0 + 1):
            a = (r, c) in cells; b = (r, c + 1) in cells; d = (r + 1, c) in cells; e = (r + 1, c + 1) in cells
            if (a and e and not b and not d) or (b and d and not a and not e): return False
    return True

def outside_adj(cell, cells, R, C):
    r, c = cell
    for d in ((0, 1), (1, 0), (0, -1), (-1, 0)):
        n = (r + d[0], c + d[1])
        if not (0 <= n[0] < R and 0 <= n[1] < C) or n not in cells: return True
    return False

def carve(R, C, rnd, fill):
    cells = {(r, c) for r in range(R) for c in range(C)}
    target = int(R * C * fill)
    fails = 0
    while len(cells) > target and fails < 3000:
        cand = [x for x in cells if outside_adj(x, cells, R, C)]
        x = rnd.choice(cand)
        t = cells - {x}
        if connected(t) and diag_ok(t, x[0], x[1], R, C): cells = t
        else: fails += 1
    return cells

def covers(full, R, C):
    """どの マスも、まわり 3×3 の どこかを 線が 通る（何も 来ない 空き地が ない）"""
    for r in range(R):
        for c in range(C):
            if not any(full.get((r + i, c + j), 0) > 0 for i in (-1, 0, 1) for j in (-1, 0, 1)): return False
    return True

def pretty(clues, R, C):
    if R >= 5:
        for r in range(R - 2):
            for c in range(C - 2):
                if not any((r + i, c + j) in clues for i in range(3) for j in range(3)): return False
    for r in range(R - 1):
        for c in range(C - 1):
            if all((r + i, c + j) in clues for i in range(2) for j in range(2)): return False
    z = sum(1 for v in clues.values() if v == 0)
    return z <= max(1, len(clues) * 0.15)

def dens(cell, clues):
    r, c = cell
    return sum((2 if i == 0 or j == 0 else 1) for i in (-1, 0, 1) for j in (-1, 0, 1) if (i or j) and (r + i, c + j) in clues)

def make(R, C, seed, want, fill=0.55, keep=0, sym=True):
    rnd = random.Random(seed)
    g = G(R, C)
    for _ in range(50):
        cells = carve(R, C, rnd, fill)
        sol = loop_edges(g, cells)
        full = {cell: sum(sol[e] for e in es) for cell, es in g.cellE.items()}
        if covers(full, R, C): break
    else:
        return None
    clues = dict(full)
    pairs, seen = [], set()
    for cell in full:
        if cell in seen: continue
        o = (R - 1 - cell[0], C - 1 - cell[1]) if sym else cell
        grp = tuple(sorted({cell, o})); seen |= set(grp); pairs.append(grp)
    tried = set()
    while len(clues) > keep:
        cand = [p for p in pairs if p not in tried and all(x in clues for x in p)]
        if not cand: break
        # 込み合って いる ところ、0 を 先に
        cand.sort(key=lambda p: (-sum(dens(x, clues) for x in p) - (3 if any(full[x] == 0 for x in p) else 0), rnd.random()))
        p = cand[0]; tried.add(p)
        t = dict(clues)
        for x in p: del t[x]
        if solve_level(g, t, maxlv=want) is None: continue
        n, _ = count(g, t, [-1] * len(g.E))
        if n == 1: clues = t
    lv = solve_level(g, clues, maxlv=1)
    n, s2 = count(g, clues, [-1] * len(g.E))
    assert n == 1 and s2 == sol
    return dict(R=R, C=C, clues=[[clues.get((r, c), -1) for c in range(C)] for r in range(R)],
                sol=sol, level=lv, nclue=len(clues), pretty=pretty(clues, R, C))

def hard_steps(g, clues):
    """仮定（仮に 引いて 矛盾）が 何回 要るか。0 なら 基本の ルール だけで 解ける"""
    from gen import propagate, solved
    st = [-1] * len(g.E)
    propagate(g, clues, st)
    k = 0
    while not solved(st):
        prog = False
        for e in range(len(g.E)):
            if st[e] != -1: continue
            for val in (1, 0):
                t = st[:]; t[e] = val
                if not propagate(g, clues, t):
                    st[e] = 1 - val; propagate(g, clues, st); prog = True; break
            if prog: break
        if not prog: return None
        k += 1
    return k

def spread(clues, R, C):
    """数字の 散らばり：3×3 の 窓の 数字の 個数の ばらつき（小さいほど 均一）＋ 2×2 に 3個 以上 の 数"""
    ws = [sum(1 for i in range(3) for j in range(3) if (r + i, c + j) in clues) for r in range(R - 2) for c in range(C - 2)]
    m = sum(ws) / len(ws); var = sum((w - m) ** 2 for w in ws) / len(ws)
    blk = sum(1 for r in range(R - 1) for c in range(C - 1) if sum(1 for i in (0, 1) for j in (0, 1) if (r + i, c + j) in clues) >= 3)
    run = 0  # たて・よこに 3つ 以上 続く ところ
    for r in range(R):
        for c in range(C - 2):
            if all((r, c + j) in clues for j in range(3)): run += 1
            if all((c + j, r) in clues for j in range(3)): run += 1
    return var + 0.5 * blk + 0.8 * run
