"""問題を まとめて 作る（2版）→ puzzles.json
python batch2.py  （10×10 が あるので 数分 かかる）"""
import json, sys
from gen import G
from gen2 import make, hard_steps, spread
SPEC = [  # (段, 大きさ, want, 点対称, 数, 候補の 数)。入門は 仮定が 3回 まで
  ('入門', 5, 1, False, 12, 10),
  ('初級', 6, 1, True, 12, 6),
  ('中級', 7, 1, True, 8, 5),
  ('上級', 8, 1, True, 8, 4),
  ('挑戦', 10, 1, True, 4, 3),
]
ONLY = sys.argv[1:]
old = json.load(open('puzzles.json')) if ONLY else []
out = []
for name, N, want, sym, k, cand in SPEC:
    if ONLY and name not in ONLY:
        out += [p for p in old if p['name'] == name]; continue
    got = []; seed = 1000 * N
    while len(got) < k:
        best = None
        for _ in range(cand):
            seed += 1
            p = make(N, N, seed, want, sym=sym)
            if p is None or not p['pretty'] or p['level'] is None: continue
            if want == 0 and p['level'] != 0: continue
            cl = {(r, c) for r in range(N) for c in range(N) if p['clues'][r][c] >= 0}
            p['spread'] = spread(cl, N, N); p['seed'] = seed
            if N <= 6:  # 小さい 盤は やさしさ（仮定の 回数）も 見て 選ぶ
                p['spread'] += 0.15 * (hard_steps(G(N, N), {x: p['clues'][x[0]][x[1]] for x in cl}) or 99)
            if best is None or p['spread'] < best['spread']: best = p
        if best is None: continue
        if any(q['clues'] == best['clues'] for q in got): continue
        g = G(N, N)
        best['hard'] = hard_steps(g, {(r, c): best['clues'][r][c] for r in range(N) for c in range(N) if best['clues'][r][c] >= 0})
        best['name'] = name; got.append(best)
        print(name, len(got), 'seed', best['seed'], 'clue', best['nclue'], 'hard', best['hard'], 'spread', round(best['spread'], 2), file=sys.stderr, flush=True)
    got.sort(key=lambda p: (p['hard'], -p['nclue']))  # やさしい 順
    out += got
json.dump(out, open('puzzles.json', 'w'))
print('ok', len(out))
