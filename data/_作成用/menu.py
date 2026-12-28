"""データ分析の 入口の ページを 作る（build.py が 最後に 呼ぶ）
data/index.html＝トップ（スライド・解答・計算ページの カード）、data/jugyo/index.html＝スライドの 一覧
スライドを 足したら SLIDES に 1行（build.py の DECKS と 番号を 合わせる。無いと 止まる）。計算ページは APPS
"""
import os
P, D, L, R = '#d2cec8', '#3a3f47', '#fff', '#b8323f'

def box(rows, c, u=1.0):   # 箱ひげ図（rows＝[(y, 5つの x)]）
    return ''.join(f'<path d="M{a} {y}H{q}M{s} {y}H{z}M{a} {y-6}v12M{z} {y-6}v12" stroke="{c}" stroke-width="2.5"/><rect x="{q}" y="{y-11}" width="{s-q}" height="22" fill="{L}" stroke="{c}" stroke-width="2.5"/><path d="M{m} {y-11}v22" stroke="{R}" stroke-width="4"/>' for y, (a, q, m, s, z) in rows)
def devs():                # 平均からの ずれ
    return ''.join(f'<path d="M120 {y}h{d}" stroke="{D}" stroke-width="2.5"/><circle cx="{120+d}" cy="{y}" r="7" fill="{D}"/>' for y, d in [(24, -62), (43, 34), (62, -24), (81, 66)]) + f'<path d="M120 10V100" stroke="{R}" stroke-width="4"/><path d="M32 102H208" stroke="{D}" stroke-width="2"/>'
def scales():              # 点の 目もり → 偏差値の 目もり
    t = lambda y: f'<path d="M32 {y}H208" stroke="{D}" stroke-width="2"/>' + ''.join(f'<path d="M{x} {y-6}v12" stroke="{D}" stroke-width="2"/>' for x in (48, 84, 120, 156, 192))
    return t(34) + t(88) + f'<path d="M174 34V88" stroke="{R}" stroke-width="4"/><circle cx="174" cy="34" r="8" fill="{D}"/><circle cx="174" cy="88" r="8" fill="{R}"/>'
def hill():                # 正規分布の 曲線（真ん中に 色）
    from math import exp
    p = lambda a, b: ' '.join(f'{x} {100-80*exp(-((x-120)/30)**2/2):.1f}' for x in range(a, b+1, 3))
    return f'<path d="M90 100L{p(90, 150)}L150 100z" fill="{R}"/><path d="M{p(33, 207)}" fill="none" stroke="{D}" stroke-width="4"/><path d="M28 101H212" stroke="{D}" stroke-width="2"/>'
def coins():               # コインの 山
    return ''.join(f'<circle cx="{120+(i-3)*20}" cy="{96-k*17}" r="7.5" fill="{R if i == 3 else P}" stroke="#fff" stroke-width="1.2"/>' for i, n in enumerate([1, 2, 4, 5, 4, 2, 1]) for k in range(n)) + f'<path d="M40 106H200" stroke="{P}" stroke-width="2"/>'
def bars(hs, hot):
    return ''.join(f'<rect x="{36+i*24}" y="{102-h}" width="17" height="{h}" fill="{R if i in hot else P}"/>' for i, h in enumerate(hs)) + f'<path d="M28 102H212" stroke="{D}" stroke-width="2"/>'
def dots(ps):
    return f'<path d="M44 14V102H208" stroke="{D}" stroke-width="2" fill="none"/><path d="M54 92L198 26" stroke="{R}" stroke-width="2.5" stroke-dasharray="6 5"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="{D}"/>' for x, y in ps)
def rpair():               # 強い 相関・弱い 相関
    q = lambda x, c, ps: f'<path d="M{x} 18V100H{x+84}" stroke="{D}" stroke-width="2"/>' + ''.join(f'<circle cx="{x+a}" cy="{y}" r="4.5" fill="{c}"/>' for a, y in ps)
    return q(26, R, [(12, 86), (24, 78), (34, 68), (46, 60), (56, 48), (70, 38), (78, 28)]) + q(132, P, [(12, 62), (20, 88), (34, 50), (44, 76), (54, 38), (64, 68), (78, 34)])
def cis(rows):
    return f'<path d="M120 10V108" stroke="{D}" stroke-width="2" stroke-dasharray="5 4"/>' + ''.join(f'<path d="M{x-w} {16+i*17}H{x+w}" stroke="{c}" stroke-width="3.5"/><circle cx="{x}" cy="{16+i*17}" r="4.5" fill="{c}"/>' for i, (x, w) in enumerate(rows) for c in [D if x-w <= 120 <= x+w else R])
def pop():                 # 母集団から 選んだ 人
    S = {3, 9, 17, 22, 30, 36, 41, 47, 54}
    return ''.join(f'<circle cx="{39+(i%10)*18}" cy="{20+i//10*17}" r="{7 if i in S else 4.5}" fill="{R if i in S else P}"/>' for i in range(60))
def hills():
    h = lambda m, c: f'<path d="M{m-62} 100C{m-28} 100 {m-24} 24 {m} 24S{m+28} 100 {m+62} 100Z" fill="{c}" fill-opacity=".22" stroke="{c}" stroke-width="2.5"/>'
    return h(92, D) + h(148, R) + f'<path d="M24 100H216" stroke="{D}" stroke-width="2"/>'
def ans():
    return ''.join(f'<path d="M52 {y}h52" stroke="{P}" stroke-width="7" stroke-linecap="round"/><rect x="122" y="{y-11}" width="66" height="22" rx="4" fill="#fff" stroke="{R}" stroke-width="2.5"/><path d="M135 {y}h40" stroke="{R}" stroke-width="5" stroke-linecap="round"/>' for y in (28, 60, 92))
svg = lambda s: f'<svg viewBox="0 0 240 120" fill="none" aria-hidden="true">{s}</svg>'
BOXES = [(26, (52, 82, 112, 146, 190)), (60, (88, 110, 120, 130, 160)), (94, (62, 74, 92, 138, 172))]

# 番号: (プリント, ひとこと, 絵)
SLIDES = {
    'はじめに': ('', 'この講座で培う力、数学の授業の統計とのちがい、学ぶことの全体を1枚ずつ見わたす', ''.join(f'<rect x="{24+i*68}" y="16" width="56" height="88" rx="7" fill="{R if i == 0 else P}"/>' + ''.join(f'<path d="M{34+i*68} {y}h36" stroke="#fff" stroke-width="5" stroke-linecap="round"/>' for y in (36, 60, 84)) for i in range(3))),
    '①-1': ('No.1・2', '平均だけではわからない「散らばり」を、箱ひげ図で見る', box(BOXES, P)),
    '①-2': ('No.3・4', '散らばりを、1つの数で表す。偏差 → 分散 → 標準偏差', devs()),
    '①-3': ('No.5', '平均も散らばりもちがうテストの成績を、同じ基準でくらべる', scales()),
    '②-1': ('No.6・7', '勉強時間が長い人ほど、点数は高いか。2つの量の関係を、点の並び方で見る', dots([(60, 84), (78, 90), (92, 68), (110, 76), (124, 54), (142, 60), (156, 38), (174, 46), (190, 24)])),
    '②-2': ('No.8〜11', '相関の強さを、−1 から 1 の数で表す。共分散 → 相関係数', rpair()),
    '③-1': ('No.12〜18', 'コインやサイコロを投げて「出やすさ」を見る。P(X＝k)・E(X)・σ(X) の意味', coins()),
    '③-2': ('No.19〜21', '同じことをくり返したときの、起こる回数の分布。記号 B(n, p) と山の形', bars([10, 28, 56, 80, 56, 28, 10], [2])),
    '④-1': ('No.22〜27', '身長にもお菓子の重さにも出てくる、山の形の分布。記号 N(μ, σ²) と、68％・95％の割合', hill()),
    '⑤-1': ('No.28〜30', '100人に聞いた結果から、10万人のことがどこまでわかるか。母集団と標本、ずれの目安', pop()),
    '⑤-2': ('No.31〜34', '調査の結果に幅をつけて、全体の割合を考える。95％信頼区間の意味と、区間のくらべ方', cis([(112, 30), (126, 30), (118, 30), (164, 30), (108, 30)])),
    '⑥-1': ('No.35〜38', 'コインを20回投げて表が15回。それは「たまたま」と言えるか。p値の意味と、5％とのくらべ方', bars([6, 20, 48, 78, 48, 20, 8], [6])),
    '⑥-2': ('No.39〜42', '広告の「有意差があった（p＝0.03）」から、何がわかる？ p値だけでなく、差の大きさと人数も見る', cis([(166, 32), (136, 9), (128, 62)])),
}
# フォルダ, 題, プリント, ひとこと, 絵, [(#, 画面の 名前)]
APPS = [
    ('1', 'データをまとめる', 'プリント ①', '箱ひげ図・標準偏差・偏差値を求める', box(BOXES, D), [('box', '箱ひげ図'), ('sd', '標準偏差'), ('cmp', '2つを比べる'), ('dev', '偏差値')]),
    ('2', '2つの量の関係', 'プリント ②', '散布図をかく。相関係数を求める', dots([(60, 84), (78, 90), (92, 68), (110, 76), (124, 54), (142, 60), (156, 38), (174, 46), (190, 24)]), [('plot', '散布図'), ('r', '相関係数'), ('move', '点を動かす'), ('quiz', 'rを当てる')]),
    ('3', '確率分布を見る', 'プリント ③・④・付録', 'コインやサイコロを何回も投げる。グラフの形を見る', bars([10, 28, 56, 80, 56, 28, 10], [3]), [('toss', '実験'), ('bin', '2項分布'), ('sum', 'なぜ山の形'), ('norm', '正規分布'), ('shape', '平均と標準偏差を動かす'), ('table', '確率の表'), ('calc', '平均の計算')]),
    ('5', '推定と検定', 'プリント ⑤・⑥', '調査や実験を何回もくり返して、信頼区間とp値の意味をたしかめる', cis([(112, 34), (130, 34), (122, 34), (166, 34), (106, 34), (126, 34)]), [('ci', '信頼区間'), ('pv', 'p値'), ('diff', '差と人数')]),
    ('6', 'いろいろな検定', 'プリント ⑥-3', '調べたいことに合う検定を選び、データを入れてp値を出す', hills(), [('pick', '検定を選ぶ'), ('t', 't検定'), ('a', '分散分析'), ('x', 'カイ2乗検定'), ('c', '相関の検定')]),
]
CSS = '''
:root{color-scheme:light;--ink:#2b2f36;--char:#3a3f47;--acc:#b8323f;--pink:#f8edee;--light:#efeeec;--line:#cfcbc5;--sub:#66635e}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:#fff;color:var(--ink);font:16px/1.65 "Hiragino Sans","BIZ UDPGothic","Yu Gothic",YuGothic,Meiryo,sans-serif}
a{color:inherit;text-decoration:none}:focus-visible{outline:3px solid #e3a3a9;outline-offset:2px}
.w{max-width:1080px;margin:auto;padding-inline:16px}
header{background:var(--char);color:#fff;padding:26px 0 24px}h1{font-size:32px;line-height:1.3;margin:0}header p{margin:4px 0 0;font-size:15px;color:#dedbd6}
.back{display:inline-block;padding:8px 0;margin:-14px 0 4px;font-size:15px;text-decoration:underline;text-underline-offset:4px}
main{padding-block:8px 56px}h2{font-size:21px;line-height:1.4;margin:30px 0 12px;padding-left:12px;border-left:6px solid var(--acc)}h2 small{font-size:14px;font-weight:400;color:var(--sub);display:block}
.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,310px),1fr));gap:18px}.g.two{grid-template-columns:repeat(auto-fit,minmax(min(100%,400px),1fr))}
.c{position:relative;display:flex;flex-direction:column;border:1.5px solid var(--line);border-radius:12px;overflow:hidden;background:#fff;transition:border-color .15s,box-shadow .15s}
.c:hover,.c:focus-within{border-color:var(--char);box-shadow:0 4px 14px rgba(0,0,0,.12)}
.pic{background:var(--light);padding:12px}.pic.d{background:var(--char)}.pic svg{display:block;width:100%;height:132px}
.b{padding:14px 18px 18px;display:flex;flex-direction:column;flex:1}.no{font-size:14px;color:var(--sub)}.no b{background:var(--acc);color:#fff;border-radius:4px;padding:2px 9px;margin-right:8px;font-size:15px}
.c h3{margin:4px 0;font-size:21px;line-height:1.4}.c h3 a::after{content:"";position:absolute;inset:0}.c p{margin:0;font-size:15px;color:#4a4d52}
.ch{display:flex;flex-wrap:wrap;gap:8px;margin-top:auto;padding-top:14px}.ch a{position:relative;z-index:1;display:flex;align-items:center;min-height:44px;padding:4px 13px;border:1px solid var(--line);border-radius:6px;background:#fff;font-size:14px;font-weight:700}.ch a:hover{border-color:var(--acc);color:var(--acc)}
'''
def page(title, sub, body, back=''):
    return f'''<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<title>{title}</title>
<!-- data/_作成用/menu.py が 作る（直接 直さない） -->
<style>{CSS}</style>
</head>
<body>
<header><div class="w">{back}<h1>{title}</h1><p>{sub}</p></div></header>
<main class="w">
{body}
</main>
</body>
</html>
'''
def card(href, no, t, d, pic, chips=(), dark=False):
    if dark: pic = pic.replace(D, '#f3f1ee')   # 背景が 濃い カードは、濃い 線を 明るく
    ch = '<div class="ch">' + ''.join(f'<a href="{h}">{n}</a>' for h, n in chips) + '</div>' if chips else ''
    return f'<div class="c"><div class="pic{" d" if dark else ""}">{svg(pic)}</div><div class="b"><span class="no">{no}</span><h3><a href="{href}">{t}</a></h3><p>{d}</p>{ch}</div></div>'

def write(ser, data):
    wr = lambda f, s: open(os.path.join(data, f), 'w', encoding='utf-8').write(s)
    cs = []
    for d in ser:
        no, txt, pic = SLIDES[d['no']]
        cs.append(card(f"{d['f']}.html?v={d['v']}", f"<b>{d['no']}</b>" + (f'プリント {no}' if no else ''), d['t'], txt, pic, [(f"../kaitou/index.html#{ord(d['no'][0])-0x245F}{d['no'][1:]}", 'プリントの解答')] if no else (), True))
    wr('jugyo/index.html', page('解説スライド', '大学で使うデータ分析', '<div class="g" style="margin-top:24px">' + '\n'.join(cs) + '</div>', '<a class="back" href="../index.html">← データ分析トップ</a>'))
    wr('index.html', page('大学で使うデータ分析', '冬休み特別講習', '<h2>授業とプリント</h2>\n<div class="g two">'
        + card('jugyo/index.html', '授業で使うスライド', '解説スライド', '図と動きで、プリントの内容を見る', box(BOXES, P), dark=True)
        + card('kaitou/index.html', 'プリント No.1〜60', 'プリントの解答', '灰色の所を押すと、答えと理由が出る', ans())
        + '</div>\n<h2>計算・実験ページ<small>データを入れて計算したり、実験をくり返したりできる</small></h2>\n<div class="g">'
        + '\n'.join(card(f'{f}/index.html', no, t, d, pic, [(f'{f}/index.html#{h}', n) for h, n in tabs]) for f, t, no, d, pic, tabs in APPS) + '</div>'))
    print('ok 入口 2ページ')
