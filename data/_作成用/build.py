"""データ分析（冬休み特別講習）の 解説スライドを 作る（数学Ⅰ・Ⅲ・C の _作成用/ とは 別もの）
使い方: python data/_作成用/build.py        … data/jugyo/ に 書く
デッキ＝deck_<名前>.js（const DECK＝{title, pages:[{name, steps:[…]}]}）。並びと 版は DECKS に 書く
"""
import os, json
B = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(B, '..', 'jugyo')
rd = lambda f: open(os.path.join(B, f), encoding='utf-8').read()
DECKS = [  # ファイル名, 番号, 題, デッキ, 版, 日付
    ('0_ガイダンス', 'はじめに', 'ガイダンス', 'deck_0.js', '1.2', '2026-12-28'),
    ('1-1_箱ひげ図', '①-1', '箱ひげ図', 'deck_1-1.js', '2.6', '2026-12-28'),
    ('1-2_分散と標準偏差', '①-2', '分散と標準偏差', 'deck_1-2.js', '2.5', '2026-12-28'),
    ('1-3_偏差値', '①-3', '偏差値', 'deck_1-3.js', '3.3', '2026-12-28'),
    ('2-1_散布図と相関', '②-1', '散布図と相関', 'deck_2-1.js', '1.4', '2026-12-28'),
    ('2-2_相関係数', '②-2', '相関係数', 'deck_2-2.js', '1.5', '2026-12-28'),
    ('3-1_確率変数と確率分布', '③-1', '確率変数と確率分布', 'deck_3-1.js', '2.5', '2026-12-28'),
    ('3-2_2項分布', '③-2', '2項分布', 'deck_3-2.js', '2.4', '2026-12-28'),
    ('4-1_正規分布', '④-1', '正規分布', 'deck_4-1.js', '1.3', '2026-12-28'),
    ('5-1_標本調査', '⑤-1', '標本調査', 'deck_5-1.js', '1.4', '2026-12-28'),
    ('5-2_推定', '⑤-2', '推定', 'deck_5-2.js', '1.5', '2026-12-28'),
    ('6-1_検定の考え方', '⑥-1', '検定の考え方', 'deck_6-1.js', '1.5', '2026-12-28'),
    ('6-2_検定の結果を読む', '⑥-2', '検定の結果を読む', 'deck_6-2.js', '1.0', '2026-12-28'),
]
head = rd('head.html').replace('{{CSS}}', rd('ui.css') + rd('slide.css'))
ser = [dict(f=f, no=n, t=t, v=v[:3] + '_' + d) for f, n, t, _, v, d in DECKS]
os.makedirs(OUT, exist_ok=True)
for f, n, t, js, v, d in DECKS:
    open(os.path.join(OUT, f + '.html'), 'w', encoding='utf-8').write(
        head.replace('{{TITLE}}', f'{n} {t}') + '<body>\n<div id="stage"></div>\n<div id="bar"></div>\n<div id="jump"></div><div id="ui"></div>\n<script>\n'
        + f'const VER = {json.dumps(f"ver {v}　{d}", ensure_ascii=False)}, SERIES = {json.dumps(ser, ensure_ascii=False)}, ME = {json.dumps(f, ensure_ascii=False)};\n'
        + '\n'.join(rd(x) for x in ('parts.js', 'coin.js', 'figs.js', 'box.js', 'norm.js', 'smp.js', 'est.js', 'tst.js', 'res.js', js, 'engine.js', 'ink.js', 'autoupdate.js')) + '\n</script>\n</body>\n</html>\n')
    print('ok', f)
import menu; menu.write(ser, os.path.join(B, '..'))   # 入口の ページ（トップ・スライドの 一覧）
