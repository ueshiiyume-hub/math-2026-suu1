# -*- coding: utf-8 -*-
"""授業動画（音声つきスライド）を サイトに 置く（2026-12-31）
  python3 douga.py <先生から もらった ◯◯_音声つき.html> <デッキ名（例：3-1_三角比の利用）> ../学年末考査/douga
音声つきの ファイルは 非公開の 声のAI/ の「音声つきスライドを書き出す」で できる（スライド・音声・再生の バーが 1つに 入って いる）。
ここで する こと：音声が 全部の 行に あるか・今の スライドと 同じかを 確かめる → 「おわり」の 並び（SERIES）を 動画 だけに して 置く。
スライドの 見た目 だけ 直した とき（ページ・クリックの 数・話す 内容は 同じ）は、いま 置いて ある 動画を 元に 最後に「スライドだけ」を 付ける と、音声は そのままで スライドだけ 今の 版に なる
書き写し用（2027-01-01、先生の 指示）：声は 同じ まま、行の 後ろに「書く時間」を 足して 見られる（はじめの 画面で「書き写しながら見る」）。
narration/<デッキ>.kaku.json に「どの クリックで 何を 書くか」→ 書く 量から 秒を 決めて KDATA.w に 入れる（w_sec）。再生の 部品は 非公開の 声のAI/koe_ai/player.js の いちばん 新しい ものに 入れかえる。
再生の 部品・書く時間 だけ 直した ときも「スライドだけ」で よい。動画を 足したら LIST・versions.json（◯◯_音声つき）・menus.py（douga/目次.html）に 1行ずつ"""
import sys, os, re, json
LIST = [('3-1_三角比の利用', '③-1', '三角比の利用')]

src, deck, out = sys.argv[1:4]; SW = sys.argv[4:] == ['スライドだけ']; out = os.path.abspath(out)
B = os.path.dirname(os.path.abspath(__file__))
V = json.load(open(os.path.join(B, 'versions.json'), encoding='utf-8'))
h = open(src, encoding='utf-8').read()
i = h.index('{', h.rindex('window.KDATA=')); d, n = json.JSONDecoder().raw_decode(h[i:])
miss = [f"{l['page']+1}-{l['step']}" for l in d['lines'] if not d['snd'].get(l['uid'])]
assert not miss, '音声の ない 行：' + ' '.join(miss)
now = open(os.path.join(os.path.dirname(out), 'jugyo', deck + '.html'), encoding='utf-8').read()
TXT = open(os.path.join(B, 'narration', deck + '.txt'), encoding='utf-8').read(); W, pg = set(), -1
for l in TXT.splitlines():
    if l.startswith('=='): pg += 1
    elif re.match(r'\d+録?:', l): W.add((pg, int(re.match(r'\d+', l)[0])))
if SW: assert W == {(l['page'], l['step']) for l in d['lines']}, 'スライドの クリックが 録音の ときと 変わって いる → 先生に 書き出し直して もらう'   # 2027-01-01（③-1 v2.6）
if SW: h = now[:now.rindex('</body>')] + h[h.rindex('<script>window.KDATA='):]
elif h[:h.rindex('<script>window.KDATA=')].rstrip() != now[:now.rindex('</body>')].rstrip(): print('注意：スライドが 今の 版と ちがいます')
f = lambda k: k + '_音声つき'
S = [dict(f=f(k), no=no, t=t, v=V[f(k)]['v'] + '_' + V[f(k)]['date']) for k, no, t in LIST]
h, c = re.subn(r'const SERIES = \[.*?\], ME = "[^"]*";', lambda m: f'const SERIES = {json.dumps(S, ensure_ascii=False)}, ME = {json.dumps(f(deck), ensure_ascii=False)};', h, count=1); assert c == 1
# 書く時間：2秒 ＋ 1文字 1.1秒 から、話して いる 間に 書ける 分（声の 長さの 半分）を ひく。少なくとも 2秒
K = os.path.join(B, 'narration', deck + '.kaku.json')
i = h.rindex('<script>window.KDATA='); q = h.index('{', i); d, n = json.JSONDecoder().raw_decode(h[q:]); d.pop('w', None)
if os.path.exists(K):
    K = json.load(open(K, encoding='utf-8')); L = {f"{l['page']}-{l['step']}": len(d['snd'][l['uid']]) * .75 / 8000 for l in d['lines']}; w = {}   # mp3 は 64kbps
    def w_sec(t, sec): c = len(re.sub(r'[\s○/=.°]', '', t)) + .5 * len(re.findall(r'[=.°/]', t)); v = max(2, 2 + 1.1 * c - sec / 2); return round(max(2, v / 2) if t[0] == '○' else v, 1)
    for k, t in K.items():
        if not re.fullmatch(r'\d+-\d+', k): continue
        assert k in L, '台本に ない 番：' + k
        w[k] = t if not isinstance(t, str) or t.startswith('stop') else w_sec(t, L[k])
    for k, v in K.get('足す', {}).items(): w[k] = round(max(0, w.get(k, 0) + v), 1)
    d['w'] = w; print('書く時間', round(sum(v for v in w.values() if not isinstance(v, str))), '秒', w)
PL = os.path.join(B, '../../2026_mathc_private/声のAI/koe_ai/player.js')
tail = '<script>' + open(PL, encoding='utf-8').read() + '</script>' if os.path.exists(PL) else h[h.index('<script>', q + n):h.rindex('</body>')]
h = h[:i] + '<script>window.KDATA=' + json.dumps(d, ensure_ascii=False).replace('</', '<\\/') + '</script>' + tail + h[h.rindex('</body>'):]
os.makedirs(out, exist_ok=True); p = os.path.join(out, f(deck) + '.html'); open(p, 'w', encoding='utf-8').write(h)
print('ok', p, len(d['lines']), '行', os.path.getsize(p) // 1024, 'KB')
