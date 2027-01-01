import sys, os
import pymupdf as fz

# 使い方: python kaitou.py <1-6 または 7-9> <プリントの pdf（非公開リポジトリの 数学Ⅰ/）> ../期末考査/kaitou ページの名前 バージョン [解答pdfの 保存先（非公開リポジトリ）]
# 答えは プリントの まとまりごとに kaitou_no1-6.py・kaitou_no7-9.py に 書く（まとまりを 足すときは kaitou_no◯-◯.py を 足す）
PART = sys.argv.pop(1)
SRC, OUT = sys.argv[1], sys.argv[2]   # プリントの pdf、出力の フォルダ
RED = (0.63, 0.11, 0.11)
PALE = (0.80, 0.52, 0.52)   # 小さな メモ（b² の 値 など）は 薄い 赤
COL = [RED]
FONTS = {
    'R': '/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf',
    'I': '/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf',
    'G': '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf',
}
FO = {k: fz.Font(fontfile=v) for k, v in FONTS.items()}


# ---------- mini math layout ----------
class Frac:
    def __init__(s, n, d): s.n, s.d = n, d
class Sqrt:
    def __init__(s, a): s.a = a
class Sup:
    def __init__(s, a): s.a = a
class Strike:
    """斜線で 消す（ルートの中が 0 の とき の「± 0」。板書と 同じ、2026-10-30）"""
    def __init__(s, a): s.a = a
ORANGE = (0.94, 0.48, 0.07)
YAKU = [(0.05, 0.36, 0.80), (0.05, 0.52, 0.20), (0.55, 0.20, 0.70)]   # 約分の 組の 色（青・緑・紫）
class K:
    """約分：a を 斜めの 線で 消して、約分した あとの 数 n を 小さく 添える（up＝True は 分子で 上に、False は 分母で 下に）。
    約分する 相手と 同じ 番号 c に すると、数・線・小さい 数が 同じ 色に なる。n を K に すると もう一度 約分（右に 並べる）。先生の 指示 2026-12-30"""
    def __init__(s, a, n, c, up): s.a, s.n, s.c, s.up = a, n, c, up
def KU(a, n, c=0): return K(a, n, c, True)
def KD(a, n, c=0): return K(a, n, c, False)

class Rm(str):
    """立体の 文字（sin・cos・tan など。ふつうの 文字列の 英字は 斜体）2026-12-10"""

def runs(text):
    out = []
    up = isinstance(text, Rm)
    for c in text:
        if c.isascii() and c.isalpha() and not up:
            k = 'I'
        elif FO['R'].has_glyph(ord(c)) and not ('　' <= c):
            k = 'R'
        else:
            k = 'G'
        if out and out[-1][0] == k:
            out[-1][1] += c
        else:
            out.append([k, c])
    return out

def items(e):
    return e if isinstance(e, list) else [e]

def measure(e, s):
    """returns (width, ascent, descent) ascent/descent positive."""
    w, a, d = 0, 0, 0
    for it in items(e):
        if isinstance(it, str):
            for k, t in runs(it):
                w += FO[k].text_length(t, s) + (0.08 * s if k == 'I' else 0)
            a, d = max(a, 0.72 * s), max(d, 0.22 * s)
        elif isinstance(it, Frac):
            fs = s * 0.9
            nw, na, nd = measure(it.n, fs)
            dw, da, dd = measure(it.d, fs)
            w += max(nw, dw) + 0.4 * s
            ax = 0.3 * s
            a = max(a, ax + 0.12 * s + nd + na)
            d = max(d, -ax + 0.12 * s + da + dd)
        elif isinstance(it, Sqrt):
            iw, ia, idd = measure(it.a, s)
            w += iw + 0.62 * s
            a, d = max(a, ia + 0.14 * s), max(d, idd + 0.04 * s)
        elif isinstance(it, Strike):
            sw, sa, sd = measure(it.a, s)
            w += sw; a, d = max(a, sa), max(d, sd)
        elif isinstance(it, K):
            sw, sa, sd = measure(it.a, s)
            two = isinstance(it.n, K)
            nw, na, nd = measure(it.n.a if two else it.n, s * 0.66)
            if two: nw += 0.18 * s + measure(it.n.n, s * 0.66)[0]
            w += max(sw, nw) + 0.12 * s
            h = 0.08 * s + na
            a, d = max(a, sa + (h if it.up else 0)), max(d, sd + (0 if it.up else h))
        elif isinstance(it, Sup):
            sw, sa, sd = measure(it.a, s * 0.62)
            w += sw + 0.05 * s
            a = max(a, 0.42 * s + sa)
    return w, a, d

def draw(pg, e, x, y, s):
    """draw expression with baseline y starting at x; returns end x."""
    for it in items(e):
        if isinstance(it, str):
            for k, t in runs(it):
                pg.insert_text((x, y), t, fontsize=s, fontname='F' + k, color=COL[0])
                x += FO[k].text_length(t, s) + (0.08 * s if k == 'I' else 0)
        elif isinstance(it, Frac):
            fs = s * 0.9
            nw, na, nd = measure(it.n, fs)
            dw, da, dd = measure(it.d, fs)
            W = max(nw, dw) + 0.4 * s
            ax = y - 0.3 * s
            pg.draw_line((x + 0.05 * s, ax), (x + W - 0.05 * s, ax), color=COL[0], width=0.06 * s)
            draw(pg, it.n, x + (W - nw) / 2, ax - 0.12 * s - nd, fs)
            draw(pg, it.d, x + (W - dw) / 2, ax + 0.12 * s + da, fs)
            x += W
        elif isinstance(it, Sqrt):
            iw, ia, idd = measure(it.a, s)
            top = y - ia - 0.08 * s
            bot = y + idd * 0.6
            lw = 0.055 * s
            p = [(x + 0.04 * s, y - 0.3 * s), (x + 0.16 * s, y - 0.36 * s),
                 (x + 0.3 * s, bot), (x + 0.5 * s, top), (x + 0.62 * s + iw, top)]
            for a_, b_ in zip(p, p[1:]):
                pg.draw_line(a_, b_, color=COL[0], width=lw)
            draw(pg, it.a, x + 0.58 * s, y, s)
            x += iw + 0.62 * s
        elif isinstance(it, Strike):
            x1 = draw(pg, it.a, x, y, s)
            pg.draw_line((x - 0.1 * s, y + 0.12 * s), (x1 + 0.1 * s, y - 0.62 * s), color=ORANGE, width=0.09 * s)
            x = x1
        elif isinstance(it, K):
            W = measure(it, s)[0]; sw, sa, sd = measure(it.a, s)
            q, keep = s * 0.66, COL[0]
            def cut(e, x_, y_, z, c):          # 数と 斜めの 線
                COL[0] = c; ww, aa, dd = measure(e, z); draw(pg, e, x_, y_, z)
                pg.draw_line((x_ - 0.10 * z, y_ + 0.12 * z), (x_ + ww + 0.10 * z, y_ - aa - 0.06 * z), color=c, width=0.065 * z)
                return x_ + ww
            c1 = YAKU[it.c]
            cut(it.a, x + (W - sw) / 2, y, s, c1)
            two = isinstance(it.n, K); e = it.n.a if two else it.n
            nw, na, nd = measure(e, q)
            yy = y - sa - 0.1 * s if it.up else y + sd + 0.08 * s + na
            if two:
                x2 = x + 0.06 * s + nw; COL[0] = c1; draw(pg, e, x + 0.06 * s, yy, q)
                c2 = YAKU[it.n.c]
                pg.draw_line((x + 0.06 * s - 0.1 * q, yy + 0.12 * q), (x2 + 0.1 * q, yy - 0.78 * q), color=c2, width=0.1 * q)
                COL[0] = c2; draw(pg, it.n.n, x2 + 0.18 * s, yy, q)
            else:
                COL[0] = c1; draw(pg, e, x + (W - nw) / 2, yy, q)
            COL[0] = keep; x += W
        elif isinstance(it, Sup):
            x = draw(pg, it.a, x + 0.03 * s, y - 0.42 * s, s * 0.62) + 0.02 * s
    return x

def piece(r):
    """答えを かくす ときの 枠（1つずつ タップで 見せる）"""
    pen.pieces.append([round(v, 1) for v in r])


def put(pg, e, x, y, s=13):
    w, a, d = measure(e, s)
    piece([x, y - a, x + w, y + d])
    return draw(pg, e, x, y, s)

def center(pg, e, r, s=13, rec=True):
    """center e in rect r=[x0,y0,x1,y1]; shrink if needed."""
    if rec:
        piece(r)
    x0, y0, x1, y1 = r
    while True:
        w, a, d = measure(e, s)
        if (w <= x1 - x0 - 4 and a + d <= y1 - y0 - 2) or s < 7:
            break
        s -= 0.5
    draw(pg, e, (x0 + x1 - w) / 2, (y0 + y1) / 2 + (a - d) / 2, s)

def stack(pg, es, r, s=12):
    """several lines centered in rect r."""
    piece(r)
    x0, y0, x1, y1 = r
    while True:
        ms = [measure(e, s) for e in es]
        H = sum(a + d for _, a, d in ms) + 2 * (len(es) - 1)
        if (H <= y1 - y0 - 2 and max(w for w, _, _ in ms) <= x1 - x0 - 4) or s < 7:
            break
        s -= 0.5
    y = (y0 + y1) / 2 - H / 2
    for e, (w, a, d) in zip(es, ms):
        draw(pg, e, (x0 + x1 - w) / 2, y + a, s)
        y += a + d + 2

def memo(pg, e, cx, y, s=7.5):
    """枠の 近くに 小さく 薄い 字で 書く メモ（cx を 中心、y が 下の 端）"""
    w, a, d = measure(e, s)
    piece([cx - w / 2, y - a - d, cx + w / 2, y])
    COL[0] = PALE
    draw(pg, e, cx - w / 2, y - d, s)
    COL[0] = RED


def sudare(pg, n, x, y, s=7.5):
    """すだれ算（素因数分解）を 薄い 字で：2 ) 44 → 2 ) 22 → 11、その 下に √44 ＝ 2√11（板書、2026-10-30）。
    x, y：左上。2つ そろった 数は 赤い 丸、のこりは オレンジの 四角"""
    m, rows = n, []
    p = 2
    while p * p <= m:
        if m % p == 0:
            rows.append((p, m)); m //= p
        else:
            p += 1
    ps = [r[0] for r in rows] + ([m] if m > 1 else [])
    cnt = {}
    for q in ps:
        cnt[q] = cnt.get(q, 0) + 1
    out = inn = 1
    for q, c in cnt.items():
        out *= q ** (c // 2)
        inn *= q ** (c % 2)
    used = {}
    def mark(q, cx, cy):
        used[q] = used.get(q, 0) + 1
        if used[q] <= 2 * (cnt[q] // 2):
            pg.draw_circle((cx, cy), s * 0.62, color=(0.88, 0.45, 0.5), width=0.5)
        else:
            pg.draw_rect(fz.Rect(cx - s * 0.6, cy - s * 0.62, cx + s * 0.6, cy + s * 0.62), color=(0.94, 0.6, 0.3), width=0.5)
    h = s * 1.35
    COL[0] = PALE
    for i, (q, v) in enumerate(rows):
        yb = y + (i + 1) * h
        draw(pg, str(q), x, yb - s * 0.25, s)
        mark(q, x + s * 0.25, yb - s * 0.55)
        draw(pg, str(v), x + s * 1.5, yb - s * 0.25, s)
        bx, top = x + s * 0.98, yb - h + s * 0.1      # 割り算の「)」：丸く 曲げて、下の 横線に つなぐ
        pg.draw_bezier((bx, top), (bx + s * 0.38, top + h * 0.25), (bx + s * 0.38, yb - h * 0.25), (bx + s * 0.08, yb), color=PALE, width=0.45)
        pg.draw_line((bx + s * 0.08, yb), (x + s * 3.5, yb), color=PALE, width=0.4)
    yb = y + (len(rows) + 1) * h
    if m > 1:
        draw(pg, str(m), x + s * 1.5, yb - s * 0.25, s)
        mark(m, x + s * 1.5 + measure(str(m), s)[0] / 2, yb - s * 0.55)
    res = [R(str(n)), ' = ' + (str(out) if out > 1 else '')] + ([R(str(inn))] if inn > 1 else [])
    draw(pg, res, x - s * 0.2, yb + s * 1.3, s)
    COL[0] = RED
    w = max(s * 3.4, measure(res, s)[0])
    piece([x - s * 0.4, y, x + w, yb + s * 1.6])


def parab(pg, xv, yv, q, ay, top, roots=(), labs=(), s=7, box=None):
    """グラフの 概形：下に凸の 放物線 y ＝ yv − q (x − xv)²（pt）。roots の x に 点、その 下に labs。
    点が 2つ の ときは、数を 放物線の 外がわ（左の 点は 左、右の 点は 右）に 置いて 線に 重ねない（2026-11-01）"""
    hw = ((yv - top) / q) ** 0.5
    pts = [(xv - hw + 2 * hw * i / 60, yv - q * (2 * hw * i / 60 - hw) ** 2) for i in range(61)]
    pg.draw_polyline(pts, color=RED, width=1.2)
    for x in roots:
        pg.draw_circle((x, ay), 1.9, color=RED, fill=RED)
    for x, e in zip(roots, labs):
        w, a, d = measure(e, s)
        lx = x - w / 2 if len(roots) == 1 else (x - w - 3 if x < xv else x + 3)
        draw(pg, e, lx, ay + 4 + a, s)
    piece(box or [xv - hw - 2, top - 2, xv + hw + 2, ay + 16])


def fracbox(pg, n, d, r, s=13):
    """box with a printed fraction bar in the middle."""
    x0, y0, x1, y1 = r
    m = (y0 + y1) / 2
    piece(r)
    center(pg, n, [x0, y0 + 1, x1, m - 1], s, False)
    center(pg, d, [x0, m + 1, x1, y1 - 1], s, False)

def lines(pg, ls, x, y, s=12, gap=6):
    """free writing: list of lines from top y."""
    for e in ls:
        w, a, d = measure(e, s)
        piece([x, y, x + w, y + a + d])
        draw(pg, e, x, y + a, s)
        y += a + d + gap
    return y

F, R, P = Frac, Sqrt, Sup
M = '−'

# 答えは 問題ごとに 白紙の ページへ 書く（あとで 1問ずつ SVG に する）
src = fz.open(SRC)
ans = fz.open()
NO0 = 0              # pdf の 1ページ目の 前に ある No. の 数（丸番号ごとの pdf の とき。kaitou_no◯.py で 上書き）
GROUPS = []          # [ページ番号, 見出し, 白紙ページの 番号]


class Pen:
    """今の 問題の 白紙ページへ 書く（draw の pg として 渡す）"""
    def page(self, i):
        self.no = i

    def insert_text(self, *a, **k):
        self.cur.insert_text(*a, **k)

    def draw_line(self, *a, **k):
        self.cur.draw_line(*a, **k)

    def draw_circle(self, *a, **k):
        self.cur.draw_circle(*a, **k)

    def draw_rect(self, *a, **k):
        self.cur.draw_rect(*a, **k)

    def draw_bezier(self, *a, **k):
        self.cur.draw_bezier(*a, **k)

    def draw_polyline(self, *a, **k):
        self.cur.draw_polyline(*a, **k)


pen = Pen()
pg = pen


def G(label):
    r = src[pen.no].rect
    pen.cur = ans.new_page(width=r.width, height=r.height)
    for k, v in FONTS.items():
        pen.cur.insert_font(fontname='F' + k, fontfile=v)
    pen.pieces = []
    GROUPS.append([pen.no, label, pen.cur.number, pen.pieces])

# ---------- 三角比（学年末）の 部品。kaitou_nogk◯.py で 使う ----------
S2 = P('2')
def T(f, ang='A'):
    return [Rm(f + ' '), ang]
def col3(x, ys, vals, s=12):
    """「sin A ＝」「cos A ＝」「tan A ＝」の 右に 3つ"""
    for y, v in zip(ys, vals):
        put(pg, v, x, y, s)
def trio(x, y, ang, vals, s=12, gap=36):
    """sin・cos・tan の 行を まるごと 書く（書く 欄が ない ところ）"""
    for k, (f, v) in enumerate(zip(('sin', 'cos', 'tan'), vals)):
        put(pg, T(f, ang) + [' = '] + (v if isinstance(v, list) else [v]), x, y + k * gap, s)


import math
def rtri(x0, y0, w, h, sha, tat, yok, s=8.5, cap='向きを そろえる', v='AB'):
    """向きを そろえた 図（着目する 角 A を 左下・直角 C を 右下）を 答えの 横に 小さく。x0,y0＝B の 上の 高さ の 左上、w＝横、h＝縦（pt）"""
    A, C, B = (x0, y0 + h), (x0 + w, y0 + h), (x0 + w, y0)
    lw = 0.8
    for p, q in ((A, B), (B, C), (C, A)):
        pg.draw_line(p, q, color=COL[0], width=lw)
    k = 5                                                    # 直角の 印
    pg.draw_polyline([(C[0] - k, C[1]), (C[0] - k, C[1] - k), (C[0], C[1] - k)], color=COL[0], width=0.6)
    th = math.atan2(h, w); r = 9                             # 角 A の 印
    pg.draw_polyline([(A[0] + r * math.cos(-th * i / 8), A[1] + r * math.sin(-th * i / 8)) for i in range(9)], color=COL[0], width=0.6)
    for t, (x, y) in ((Rm(v[0]), (A[0] - 9, A[1] + 3)), (Rm(v[1]), (B[0] + 2, B[1] - 2)), (Rm('C'), (C[0] + 2, C[1] + 7))):
        draw(pg, t, x, y, s)
    def lab(e, cx, cy):
        ww, a, d = measure(e, s); draw(pg, e, cx - ww / 2, cy + (a - d) / 2, s)
    n = (-h, -w); L = math.hypot(*n); n = (n[0] / L, n[1] / L)   # 斜辺の 外向き
    lab(sha, (A[0] + B[0]) / 2 + n[0] * 9, (A[1] + B[1]) / 2 + n[1] * 9)
    lab(tat, C[0] + 9, (B[1] + C[1]) / 2)
    lab(yok, (A[0] + C[0]) / 2, C[1] + 8)
    piece([x0 - 12, y0 - 18, x0 + w + 16, y0 + h + 14])
    if cap: memo(pg, cap, x0 + w / 2, y0 - 7, 7)

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f'kaitou_no{PART}.py'), encoding='utf-8').read())


# ---------- 書き出し ----------
# 背景＝プリントの ページ（そのまま）、その上に 問題ごとの 答えの SVG を 同じ 位置で 重ねる
import os, json
os.makedirs(os.path.join(OUT, 'svg'), exist_ok=True)
# 答えの ある ページだけ 出す（No.7〜 の 解答を 足しても、ページ番号＝プリントの No. の まま）
USED = sorted({g[0] for g in GROUPS})
pages = {}
for i in USED:
    p = src[i]
    open(os.path.join(OUT, 'svg', f'p{i + 1 + NO0}.svg'), 'w', encoding='utf-8').write(p.get_svg_image())
    pages[i] = {'no': i + 1 + NO0, 'w': p.rect.width, 'h': p.rect.height, 'g': []}
for n, (i, label, k, pcs) in enumerate(GROUPS):
    a = ans[k]
    name = f'p{i + 1 + NO0}_{n + 1:02d}.svg'
    open(os.path.join(OUT, 'svg', name), 'w', encoding='utf-8').write(a.get_svg_image())
    pages[i]['g'].append({'f': name, 'label': label, 'p': pcs})
    src[i].show_pdf_page(src[i].rect, ans, k)        # 答えを 書きこんだ pdf も 作る
pages = [pages[i] for i in USED]
src.select(USED)
src.subset_fonts()
if len(sys.argv) > 5:      # 答えを 書きこんだ pdf は 非公開リポジトリへ（公開リポジトリに プリントの pdf は 置かない）
    src.save(sys.argv[5], garbage=3, deflate=True)

B = os.path.dirname(os.path.abspath(__file__))
TITLE = sys.argv[3] if len(sys.argv) > 3 else '解答'
VER = sys.argv[4] if len(sys.argv) > 4 else ''
h = open(os.path.join(B, 'kaitou.html'), encoding='utf-8').read()
h = h.replace('{{TITLE}}', TITLE).replace('{{VER}}', VER)
h = h.replace('{{PAGES}}', json.dumps(pages, ensure_ascii=False))
h = h.replace('<!--THEME-->', open(os.path.join(B, 'theme.html'), encoding='utf-8').read())
open(os.path.join(OUT, TITLE + '.html'), 'w', encoding='utf-8').write(h)
print('ok', len(GROUPS), 'groups')
