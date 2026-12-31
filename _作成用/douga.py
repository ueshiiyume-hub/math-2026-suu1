# -*- coding: utf-8 -*-
"""授業動画（音声つきスライド）を サイトに 置く（2026-12-31）
  python3 douga.py <先生から もらった ◯◯_音声つき.html> <デッキ名（例：3-1_三角比の利用）> ../学年末考査/douga
音声つきの ファイルは 非公開の 声のAI/ の「音声つきスライドを書き出す」で できる（スライド・音声・再生の バーが 1つに 入って いる）。
ここで する こと：音声が 全部の 行に あるか・今の スライドと 同じかを 確かめる → 「おわり」の 並び（SERIES）を 動画 だけに して 置く。
スライドの 見た目 だけ 直した とき（ページ・クリックの 数・話す 内容は 同じ）は、いま 置いて ある 動画を 元に 最後に「スライドだけ」を 付ける と、音声は そのままで スライドだけ 今の 版に なる
動画を 足したら LIST・versions.json（◯◯_音声つき）・menus.py（douga/目次.html）に 1行ずつ"""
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
if SW: h = now[:now.rindex('</body>')] + h[h.rindex('<script>window.KDATA='):]
elif h[:h.rindex('<script>window.KDATA=')].rstrip() != now[:now.rindex('</body>')].rstrip(): print('注意：スライドが 今の 版と ちがいます')
f = lambda k: k + '_音声つき'
S = [dict(f=f(k), no=no, t=t, v=V[f(k)]['v'] + '_' + V[f(k)]['date']) for k, no, t in LIST]
h, c = re.subn(r'const SERIES = \[.*?\], ME = "[^"]*";', lambda m: f'const SERIES = {json.dumps(S, ensure_ascii=False)}, ME = {json.dumps(f(deck), ensure_ascii=False)};', h, count=1); assert c == 1
os.makedirs(out, exist_ok=True); p = os.path.join(out, f(deck) + '.html'); open(p, 'w', encoding='utf-8').write(h)
print('ok', p, len(d['lines']), '行', os.path.getsize(p) // 1024, 'KB')
