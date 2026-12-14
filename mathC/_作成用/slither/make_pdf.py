"""スリザーリンクの 印刷用 PDF（A4）を 作る
使い方: python mathC/_作成用/slither/make_pdf.py
→ mathC/slither/slither_mondai.pdf（ルール・例題・コツ・問題）と slither_kaitou.pdf（解答）
盤の 部品・例題・コツは page.html の 中の JS を そのまま 使う（ウェブと 同じ 図）"""
import json, os, subprocess, tempfile
B = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(B, '..', '..', 'slither'))
LEVELS = [  # per＝1枚の 問題数、cols＝列、cell＝マスの 大きさ（px）、acell＝解答の マス
  dict(id='入門', stars=1, per=6, cols=2, cell=50, acell=22, acols=4, note='5×5。0 と「点は 0本か 2本」、コツの形から始めましょう。'),
  dict(id='初級', stars=2, per=6, cols=2, cell=46, acell=20, acols=4, note='6×6。コツの形（角の 3、3 と 3 など）を探しましょう。'),
  dict(id='中級', stars=3, per=4, cols=2, cell=44, acell=19, acols=4, note='7×7。「仮に線を引いてみて、うまくいかなければ ×」と考える場面があります。'),
  dict(id='上級', stars=4, per=4, cols=2, cell=39, acell=17, acols=4, note='8×8。'),
  dict(id='挑戦', stars=5, per=2, cols=1, cell=44, acell=21, acols=3, note='10×10。じっくり取り組みましょう。'),
]
page = open(os.path.join(B, 'page.html'), encoding='utf-8').read()
a = page.index('/* ---------- 盤の部品'); b = page.index('/* ---------- 5 問題')
common = page[a:b]
P = json.load(open(os.path.join(B, 'puzzles.json'), encoding='utf-8'))
data = json.dumps([dict(name=p['name'], R=p['R'], C=p['C'], clues=p['clues'], sol=p['sol']) for p in P], separators=(',', ':'), ensure_ascii=False)
tpl = open(os.path.join(B, 'print.html'), encoding='utf-8').read()
pj = open(os.path.join(B, 'print.js'), encoding='utf-8').read()
tmp = tempfile.mkdtemp(prefix='slither_')
for mode, title in (('mondai', 'スリザーリンク 問題'), ('kaitou', 'スリザーリンク 解答')):
    h = (tpl.replace('{{TITLE}}', title).replace('{{MODE}}', mode).replace('{{LEVELS}}', json.dumps(LEVELS, ensure_ascii=False))
            .replace('{{DATA}}', data).replace('{{COMMON}}', common).replace('{{PRINT}}', pj))
    open(os.path.join(tmp, mode + '.html'), 'w', encoding='utf-8').write(h)
js = r"""
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const [m,o] of JSON.parse(process.argv[2])){
  await p.goto('file://'+m,{waitUntil:'networkidle'});
  await p.waitForSelector('body[data-ready="1"]');
  await p.evaluate(()=>document.fonts.ready);
  await p.pdf({path:o,format:'A4',printBackground:true,preferCSSPageSize:true});
  console.log('pdf',o);
}
await b.close();})();
"""
open(os.path.join(tmp, 'pdf.js'), 'w').write(js)
jobs = [[os.path.join(tmp, m + '.html'), os.path.join(OUT, 'slither_' + m + '.pdf')] for m in ('mondai', 'kaitou')]
subprocess.run(['node', os.path.join(tmp, 'pdf.js'), json.dumps(jobs)], check=True, cwd=tmp,
               env=dict(os.environ, NODE_PATH=subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip()))
