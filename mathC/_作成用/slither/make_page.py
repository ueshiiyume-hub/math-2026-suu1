"""スリザーリンクの ページを 作る（数学C）
使い方: python mathC/_作成用/slither/make_page.py
問題を 作り直す ときは 先に python batch.py（puzzles.json を 書く。答えが 1通りに 決まる ものだけ）"""
import json, os
B = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(os.path.join(B, 'puzzles.json'), encoding='utf-8'))
data = [dict(name=p['name'], R=p['R'], C=p['C'], clues=p['clues'], sol=p['sol']) for p in P]
h = open(os.path.join(B, 'page.html'), encoding='utf-8').read().replace('{{DATA}}', json.dumps(data, separators=(',', ':'), ensure_ascii=False))
out = os.path.join(B, '..', '..', 'slither', 'index.html')
open(out, 'w', encoding='utf-8').write(h)
print('ok', os.path.normpath(out), len(data), '問')
