"""学年末考査まで（三角比）：授業プリントの 解説スライドを作る（2026-12-10）
使い方: python build_gakunen.py <出力フォルダ（学年末考査/jugyo）>
目次（学年末考査/jugyo/目次.html）は menus.py で 作る。
２学期期末（build_kimatsu.py）と デッキ番号（①-1 など）が かさなる ので、プリントの No.（PNO_OVERRIDE）・終わりの パネルの 並び（SERIES_LIST）は ここで 別に 持つ"""
import os, sys, json
B = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
rd = lambda f: open(os.path.join(B, f), encoding='utf-8').read()
head = rd('head.html').replace('</style>', rd('extra.css') + '\n' + rd('kimatsu.css') + '\n' + rd('gakunen.css') + '\n' + rd('ink.css') + '\n</style>')
head = head[:head.index('</head>')] + '</head>\n'
head = head.replace('</head>', rd('theme.html') + '\n</head>')
core = rd('core.js') + '\n' + rd('kimatsu.js') + '\n' + rd('gakunen.js')
engine = rd('engine.js') + '\n' + rd('ink.js') + '\n' + rd('autoupdate.js')
TAIL_BODY = '''<body>
<div id="bg"></div>
<div id="stage"></div>
<div id="bar"></div>
<div class="ui" id="ui"></div>
<div id="jump"></div>
<script>
'''
# 学年末の プリントの No.（プリント右上の No. と 同じ。デッキ番号は DECK.title の はじめ）
PNO = {'①-1': '1・2', '①-2': '3', '①-3・①-4': '4', '②-1': '5', '③-1': '6・7', '③-2': '8', '④-1': '9', '⑤-1・⑤-2': '10・11・12', '⑤-3・⑤-4': '13・14', '⑤-5': '15', '⑥-1': '16', '⑥-2': '17', '⑥-3': '18', '⑥-4': '19', '⑥-5': '20', '⑥-6': '21'}
def page(title, deck_js):
    h = head.replace('<title>2次関数のグラフ</title>', f'<title>{title}</title>')
    return h + TAIL_BODY + core + f'\nconst PNO_OVERRIDE = {json.dumps(PNO, ensure_ascii=False)};\n/* ====== このプリントのスライド ====== */\n' + deck_js + '\n' + engine + '\n</script>\n</body>\n</html>\n'

decks = {}
sys.path.insert(0, B)
import decks_gk1; decks_gk1.add(decks)      # ① 三角比（No.1〜4）
import decks_gk2; decks_gk2.add(decks)      # ② 三角比の表（No.5）
import decks_gk3; decks_gk3.add(decks)      # ③ 三角比の利用（No.6〜8）
import decks_gk4; decks_gk4.add(decks)      # ④ 三角比の相互関係（No.9）
import decks_gk5; decks_gk5.add(decks)      # ⑤ 三角比の拡張（No.10〜15）
import decks_gk6; decks_gk6.add(decks)      # ⑥ 正弦定理と余弦定理（No.16〜21）

VERS = json.load(open(os.path.join(B, 'versions.json'), encoding='utf-8'))
os.makedirs(OUT, exist_ok=True)
SERIES_LIST = [('1-1_三角比', '①-1', '三角比'), ('1-2_三平方の定理', '①-2', '三平方の定理'), ('1-3_特別角の三角比', '①-3・①-4', '特別角の 三角比'), ('2-1_三角比の表', '②-1', '三角比の表'), ('3-1_三角比の利用', '③-1', '三角比の利用'), ('3-2_角度を求める', '③-2', '角度を 求める'), ('4-1_三角比の相互関係', '④-1', '三角比の 相互関係'), ('5-1_三角比の拡張', '⑤-1・⑤-2', '三角比の 拡張'), ('5-3_三角比の値', '⑤-3・⑤-4', '三角比の 値'), ('5-5_三角比の相互関係', '⑤-5', '三角比の 相互関係'), ('6-1_三角形の面積', '⑥-1', '三角形の 面積'), ('6-2_正弦定理', '⑥-2', '正弦定理'), ('6-3_正弦定理_外接円', '⑥-3', '正弦定理（外接円の 半径）'), ('6-4_余弦定理_辺', '⑥-4', '余弦定理（辺を 求める）'), ('6-5_余弦定理_角', '⑥-5', '余弦定理（角を 求める）'), ('6-6_使い分け', '⑥-6', '使い分け')]
SER = [dict(f=f, no=no, t=tt, v=VERS.get(f, {}).get('v', '') + '_' + VERS.get(f, {}).get('date', '')) for f, no, tt in SERIES_LIST if f in decks]
for fn, (title, js) in decks.items():
    vv = VERS.get(fn, {'v': '1.0', 'date': ''})
    js = "const VER = '<i class=\"nv\">ver</i> " + vv['v'] + "　" + vv['date'] + "';\n" + js
    js = f"const SERIES = {json.dumps(SER, ensure_ascii=False)}, ME = {json.dumps(fn, ensure_ascii=False)};\n" + js
    open(os.path.join(OUT, fn + '.html'), 'w', encoding='utf-8').write(page(title, js))
print('ok', len(decks), 'files')
# 録音の 画面で「何が 変わったか」を 見せる 記録。台本の ある スライドの 版を 上げたら narration/changes.json にも 書く（v と log。page＝台本の「== 番号 題 ==」の 題）
CH = json.load(open(os.path.join(B, 'narration/changes.json'), encoding='utf-8'))
for x in json.load(open(os.path.join(B, 'narration/studio.json'), encoding='utf-8')):
    n = x['name']; c = CH.get(n, {'v': None, 'log': []}); T = [l.strip('= \n').split(' ', 1)[1] for l in open(os.path.join(B, 'narration', n + '.txt'), encoding='utf-8') if l.startswith('==')]
    if c['v'] != VERS[n]['v']: print('★ changes.json に', n, VERS[n]['v'], 'の 変更を 書く（今は', c['v'], '）')
    for l in c['log']:
        if l['v'] == c['v'] and l['page'] not in T: print('★ changes.json の 題が 台本に ない：', n, l['page'])
