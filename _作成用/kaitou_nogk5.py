# 学年末考査まで ⑤（No.10〜14：⑤-1 三角比の拡張〜⑤-4 三角比の相互関係）の 答え（kaitou.py が 読みこむ。2026-12-30）
# 図には ＋・− を つけて 書く。sin・cos＝「斜辺の 数 分の」、tan＝横分の縦。値は RATIO と 角の 向きから 自動（最後に assert で 検算）
NO0 = 9
RATIO = {30: ('1', R('3'), '2'), 45: ('1', '1', R('2')), 60: (R('3'), '1', '2')}   # 縦, 横, 斜
NUM = lambda e: math.sqrt(int(e.a)) if isinstance(e, Sqrt) else int(e)
def sgn(v, e): return [M, e] if v < 0 else [e]
def info(d):
    """角 d → (直角三角形の 角, 縦, 横, 斜, sin, cos, tan)"""
    a = d % 180; ref = min(a, 180 - a); t, y, s = RATIO[ref]
    st, ct = math.sin(math.radians(d)), math.cos(math.radians(d))
    q = lambda v, n, k: sgn(v, F(n, k) if k != '1' else n)
    tn = '1' if ref == 45 else None
    out = (ref, sgn(st, t), sgn(ct, y), s, q(st, t, s), q(ct, y, s), sgn(st * ct, tn) if tn else q(st * ct, t, y))
    assert abs(NUM(t) / NUM(s) - abs(st)) < 1e-9 and abs(NUM(y) / NUM(s) - abs(ct)) < 1e-9 and abs(NUM(t) / NUM(y) - abs(st / ct)) < 1e-9
    return out
def lab(e, cx, cy, s=10): w, a, d = measure(e, s); draw(pg, e, cx - w / 2, cy + (a - d) / 2, s)
def three(x, ys, d, s=12):
    for y, v in zip(ys, info(d)[4:]): put(pg, v, x, y, s)
def zu(cx, cy, r, deg, tate, yoko, sha, ref=None, op=True, arc=True, name=None):
    """単位円に 直角三角形を かく。deg＝動径の 向き"""
    c, s_ = math.cos(math.radians(deg)), math.sin(math.radians(deg)); sx, sy = (1 if c > 0 else -1), (1 if s_ > 0 else -1)
    px, py = cx + r * c, cy - r * s_
    if op:
        pg.draw_line((cx, cy), (px, py), color=RED, width=1.3); pg.draw_circle((px, py), 1.9, color=RED, fill=RED)
        lab(Rm('P'), px + 9 * c, py - 9 * s_, 9)
    pg.draw_line((px, py), (px, cy), color=RED, width=1.1); pg.draw_line((px, cy), (cx, cy), color=RED, width=1.6)
    k = 5; pg.draw_polyline([(px - sx * k, cy), (px - sx * k, cy - sy * k), (px, cy - sy * k)], color=RED, width=0.6)
    if arc:
        pg.draw_polyline([(cx + 9 * math.cos(math.radians(deg * i / 40)), cy - 9 * math.sin(math.radians(deg * i / 40))) for i in range(41)], color=RED, width=0.7)
        if name: h = math.radians(deg / 2 if deg > 90 else 0); lab(name, cx + 24 * math.cos(h), cy - 20 * math.sin(h) if deg > 90 else cy + 8, 8)
    if ref: lab(f'{ref}°', cx + sx * (r * abs(c) * .5 if abs(c) > .6 else 16), cy - sy * 7, 7.5 if abs(c) > .6 else 6.5)
    n = (-s_ * sx * sy, -c * sx * sy)                       # 斜辺の 外がわ（縦の 辺と 反対）
    lab(sha, cx + r * c * .55 + n[0] * 9, cy - r * s_ * .55 + n[1] * 9)
    lab(tate, px + sx * (4 + measure(tate, 10)[0] / 2), (py + cy) / 2); lab(yoko, (px + cx) / 2, cy + sy * 9)
    piece([cx - r - 6, cy - r - 8, cx + r + 6, cy + r + 8])
# ===== No.10 ⑤-1 =====
pen.page(0)
G('⑤-1 これまでの三角比')
for x, (a, b) in zip((291.1, 388.1, 485.1), (('縦', '斜'), ('横', '斜'), ('縦', '横'))):
    center(pg, a, [x, 119.8, x + 38, 144.8], 14); center(pg, b, [x, 149.8, x + 38, 174.8], 14)
# ===== No.11 ⑤-2 =====
pen.page(1)
NASI = 'なし'
XS = [(169.9, 195.9), (257.9, 283.9), (360.1, 386.1), (432.1, 457.1), (494.1, 519.2)]
for f, y, xs, vs in [('sin', 159.3, XS, ['+', M, '0', '1', M + '1']), ('cos', 264.8, XS, ['+', M, '0', '1', M + '1']),
                     ('tan', 370.3, [(184.1, 210.1), (272.1, 298.1), (350.6, 376.6), (459.6, 491.6)], ['+', M, '0', NASI])]:
    G(f'⑤-2 {f} θ')
    for (a, b), v in zip(xs, vs): center(pg, v, [a, y, b, y + 20], 14)
BX = [64.1, 184.4, 304.8, 425.1]
for i, d in enumerate((60, 150, 210, 315)):
    G('プリント問題⑤-2A ' + '⑴⑵⑶⑷'[i]); s_, c = math.sin(math.radians(d)), math.cos(math.radians(d))
    for j, v in enumerate((s_, c, s_ * c)): center(pg, '+' if v > 0 else M, [BX[i] + 37 * j, 555.3, BX[i] + 37 * j + 32, 577.3], 16)
for i, vs in enumerate((['0', '1', '0'], ['1', '0', NASI], ['0', M + '1', '0'], [M + '1', '0', NASI])):
    G('プリント問題⑤-2B ' + '⑴⑵⑶⑷'[i])
    for j, v in enumerate(vs): center(pg, v, [BX[i] + 37 * j, 742.3, BX[i] + 37 * j + 32, 764.3], 14)
# ===== No.12 ⑤-3 =====
pen.page(2)
I = info(150)
G('⑤-3 例 ① 角を書く'); center(pg, '30°', [169.1, 153.6, 189.1, 166.6], 10)
G('⑤-3 例 ② ＋・−を書く'); center(pg, '+', [375.2, 143.8, 394.2, 162.8], 14); center(pg, M, [414.2, 172.8, 433.2, 191.8], 14)
G('⑤-3 例 ③ 比を書く')
for r, v in [([139.2, 287.8, 158.2, 306.8], I[1]), ([173.2, 316.8, 201.2, 336.8], I[2]), ([181.1, 266.8, 200.1, 285.8], I[3])]: center(pg, v, r, 13)
G('⑤-3 例 ④「2分の」をつける')
for r in ([377.7, 295.8, 393.7, 311.8], [416.2, 333.8, 432.2, 349.8], [420.6, 274.8, 436.6, 290.8]): center(pg, '2', r, 13)
G('⑤-3 例 答え')
for x, v in zip((141.1, 295.1, 449.1), I[4:]): center(pg, v, [x, 386.8, x + 48, 428.8], 14)
for n, d, x, ys, ref, t, y, h in [
    ('⑴', 120, 262, (501.5, 546.5, 591), [104.7, 519.3, 121.7, 532.3], [76.7, 503.1, 101.7, 523.1], [100.7, 543.3, 128.7, 563.3], [119.5, 493.3, 135.5, 511.3]),
    ('⑵', 210, 502, (501.5, 546.5, 591), [328.4, 540.5, 348.4, 553.5], [296.9, 545.3, 321.9, 565.3], [331.1, 515.3, 359.1, 535.3], [342.3, 559.8, 358.3, 577.8]),
    ('⑶', 315, 262, (649.5, 694.5, 739), [148.7, 688.5, 167.2, 702.5], [175.3, 699.1, 200.3, 719.1], [142.5, 663.3, 170.5, 683.3], [139.4, 712.8, 155.4, 730.8]),
    ('⑷', 60, 502, (649.5, 694.5, 739), None, [404.4, 651.1, 429.4, 671.1], [377.4, 691.3, 405.4, 711.3], [370.6, 641.3, 386.6, 659.3])]:
    G('プリント問題⑤-3A ' + n); I = info(d)
    if ref: center(pg, f'{I[0]}°', ref, 10)
    center(pg, I[1], t, 12); center(pg, I[2], y, 12); center(pg, I[3], h, 12); three(x, ys, d)
# ===== No.13 =====
pen.page(3)
for n, d, cx, cy, op in [('B ⑴', 135, 126.7, 151.3, 0), ('B ⑵', 240, 367.4, 151.3, 0), ('C ⑴', 45, 126.7, 322.3, 1), ('C ⑵', 120, 367.4, 322.3, 1), ('C ⑶', 330, 126.7, 472.3, 1), ('C ⑷', 225, 367.4, 472.3, 1)]:
    G('プリント問題⑤-3' + n); I = info(d)
    zu(cx, cy, 58, d, I[1], I[2], I[3], ref=I[0], op=op, arc=op, name=f'{d}°' if d > 90 else None)
    three(258 if cx < 200 else 499, [cy - 38, cy + 7.5, cy + 53], d)
G('プリント問題⑤-3D')
CX = [101, 149.5, 198, 246.7, 295.3, 343.9, 392.5, 441.1, 489.7, 538.3]; RY = [588.7, 634.7, 680.7, 726.7]
for j, d in enumerate((0, 30, 45, 60, 90, 120, 135, 150, 180)):
    vs = {0: ['0', '1', '0'], 90: ['1', '0', NASI], 180: ['0', M + '1', '0']}.get(d) or info(d)[4:]
    for i, v in enumerate(vs): center(pg, v, [CX[j], RY[i], CX[j + 1], RY[i + 1]], 13)
# ===== No.14 ⑤-4 =====
pen.page(4)
G('⑤-4 例 図')
center(pg, '縦', [212.1, 103.8, 242.1, 126.8], 13); center(pg, '斜', [212.1, 128.8, 242.1, 151.8], 13)
center(pg, '3', [147.8, 201.8, 167.8, 221.8], 13); center(pg, '2', [94.4, 215.8, 121.4, 235.8], 13); center(pg, [M, R('5')], [127.8, 250.8, 163.8, 271.8], 13)
G('⑤-4 例 三平方の定理')
center(pg, ['3', S2, ' = x', S2, ' + 2', S2], [324.1, 153.8, 494.1, 181.8], 13); center(pg, ['9 = x', S2, ' + 4'], [324.1, 189.8, 494.1, 217.8], 13)
center(pg, '9 − 4', [370.1, 225.8, 494.1, 253.8], 13); center(pg, '5', [370.1, 261.8, 494.1, 289.8], 13); center(pg, R('5'), [370.1, 310.8, 494.1, 338.8], 13)
G('⑤-4 例 答え')
center(pg, [M, F(R('5'), '3')], [117.2, 337.8, 165.1, 373.8], 13); center(pg, [M, F('2', R('5'))], [223.1, 337.8, 271.1, 373.8], 13)
G('プリント問題⑤-4A ⑴')
zu(140.7, 503.3, 58, 180 - math.degrees(math.asin(3 / 4)), '3', [M, R('7')], '4', arc=False)
lines(pg, [['4', S2, ' = x', S2, ' + 3', S2], ['16 = x', S2, ' + 9'], ['x', S2, ' = 7'], ['x > 0 より　x = ', R('7')]], 240, 462, 12, 7)
put(pg, [M, F(R('7'), '4')], 435, 486, 12.5); put(pg, [M, F('3', R('7'))], 435, 534, 12.5)
G('プリント問題⑤-4A ⑵')
cx, cy = 140.7, 675
pg.draw_circle((cx, cy), 58, color=PALE, width=0.6)
pg.draw_line((cx - 65, cy), (cx + 65, cy), color=PALE, width=0.7); pg.draw_line((cx, cy - 65), (cx, cy + 65), color=PALE, width=0.7)
zu(cx, cy, 58, 180 - math.degrees(math.acos(3 / 5)), '4', M + '3', '5', arc=False)
lines(pg, [['5', S2, ' = 3', S2, ' + x', S2], ['25 = 9 + x', S2], ['x', S2, ' = 16'], 'x > 0 より　x = 4'], 240, 634, 12, 7)
put(pg, [Rm('sin '), 'θ = ', F('4', '5')], 387, 658, 12.5); put(pg, [Rm('tan '), 'θ = ' + M, F('4', '3')], 387, 706, 12.5)
