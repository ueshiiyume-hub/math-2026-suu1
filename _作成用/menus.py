"""目次ページ（期末考査の入口・授業プリント・対策プリント）を作る
使い方: python menus.py <リポジトリのルート>
カードを足すときは、下の PAGES の items に足して もう一度 実行する
"""
import os, sys, json
B = os.path.dirname(os.path.abspath(__file__))
ROOT = sys.argv[1]
tpl = open(os.path.join(B, 'menu.html'), encoding='utf-8').read()

EMPTY_CSS = '.empty{grid-column:1/-1;background:var(--paper);border:2px dashed var(--r-bd);border-radius:6px;padding:28px 20px;text-align:center;color:var(--muted);font-size:17px}\n</style>'
INFO_CSS = ('.card.info{background:repeating-linear-gradient(var(--paper) 0 29px,var(--r-bg) 29px 30px);border:2.5px dashed var(--accent);padding-top:34px}\n'
  '.card.info .tape{display:none}\n'
  '.card.info::before{content:"📌";position:absolute;top:-18px;left:50%;transform:translateX(-50%) rotate(12deg);font-size:30px;filter:drop-shadow(0 2px 2px rgba(0,0,0,.18))}\n'
  '.card.info .date{display:inline-block;background:var(--accent);color:#fff;border-radius:999px;padding:1px 12px;font-weight:900}\n'
  '.card.info .title::before{content:"📅 ";font-size:.85em}\n</style>')
# 解答の カードの「要更新」マーク（2026-12-30、先生の 指示）：カードに 'src':['①'] と 書くと、解答を 作った あとに その プリントが 変わった とき だけ マークが 出る
# 状態は kaitou_state.json（非公開の 数学Ⅰ/学年末考査まで/check_kaitou.py が 書く。手で 直さない）
OLD_CSS = ('.card.old{outline:3px solid #d9302c;outline-offset:3px}\n'
  '.card .oldmk{position:absolute;top:-16px;right:-10px;z-index:3;background:#d9302c;color:#fff;font-weight:900;font-size:16px;line-height:1;padding:9px 14px;border-radius:999px;transform:rotate(4deg);box-shadow:0 3px 8px rgba(0,0,0,.25)}\n'
  '.card .oldtx{margin-top:10px;color:#b3211d;font-size:14px;font-weight:700;line-height:1.5}\n</style>')
try: KSTATE = json.load(open(os.path.join(B, 'kaitou_state.json'), encoding='utf-8'))
except FileNotFoundError: KSTATE = {}
def oldmark(it):
    it = dict(it); src = it.pop('src', [])
    old = [k for k in src if KSTATE.get(k, {}).get('st') == 'old']
    if old:
        d = max(KSTATE[k]['changed'] for k in old).split('-')
        it['cls'] = (it.get('cls', '') + ' old').strip()
        it['old'] = f"{int(d[1])}/{int(d[2])} に プリントが 変わりました。この 解答は 前の プリントの ものです"
    return it
EMPTY_JS = "document.getElementById('list').innerHTML = ITEMS.length ? ITEMS.map("

def make(path, title, back_href, back_label, kicker, h1, lead, items):
    h = tpl
    h = h.replace('<title>２学期中間考査対策 目次</title>', f'<title>{title}</title>')
    h = h.replace('<a class="toplink" href="../index.html">← トップへ</a>', f'<a class="toplink" href="{back_href}">← {back_label}</a>')
    h = h.replace('<span class="kicker">数学Ⅰ　２学期中間考査対策プリント</span>', f'<span class="kicker">{kicker}</span>')
    h = h.replace('<h1><span class="mk">解説</span>スライド</h1>', f'<h1>{h1}</h1>')
    h = h.replace('<p class="lead">見たい 大問の カードを クリックしてね</p>', f'<p class="lead">{lead}</p>')
    h = h.replace('/* 大問の一覧（build.py が書きこむ） */', '/* カードの一覧（menus.py が書きこむ） */')
    # スマホが 古い スライドを 覚えて いても、新しい 版が 出るように リンクに ?v=バージョン を つける
    try: VERS = json.load(open(os.path.join(B, 'versions.json'), encoding='utf-8'))
    except Exception: VERS = {}
    items = [oldmark(it) for it in items]
    items = [dict(it, href=it['href'] + ('?v=' + VERS[it['href'][:-5]]['v'] + '_' + VERS[it['href'][:-5]]['date'] if it['href'].endswith('.html') and it['href'][:-5] in VERS else '')) for it in items]
    h = h.replace('{{ITEMS}}', json.dumps(items, ensure_ascii=False, indent=1))
    # カードが まだ無いときは「準備中」を出す
    h = h.replace('</style>', EMPTY_CSS)
    # cls の ある カード（お知らせ＝info）は 教材の カードと ちがう デザイン：テープの かわりに ピン、点線の ふち、罫線の 紙、塗った ラベル
    h = h.replace('<a class="card" href="${it.href}"', '<a class="card ${it.cls||\'\'}" href="${it.href}"')
    h = h.replace('</style>', INFO_CSS, 1)
    if any('old' in it for it in items):   # マークが いる ページ だけ
        h = h.replace('</style>', OLD_CSS, 1)
        h = h.replace('<div class="date">${it.no}</div>', '${it.old?\'<span class="oldmk">🔄 要更新</span>\':\'\'}<div class="date">${it.no}</div>')
        h = h.replace('<p class="desc">${it.desc}</p>', '<p class="desc">${it.desc}</p>${it.old?`<div class="oldtx">${it.old}</div>`:\'\'}'); assert 'oldmk">' in h and 'class="oldtx"' in h
    h = h.replace("document.getElementById('list').innerHTML = ITEMS.map(", EMPTY_JS)
    h = h.replace("</a>`).join('');", "</a>`).join('') : '<div class=\"empty\">これから 追加していくよ。お楽しみに！</div>';")
    p = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(h)
    print('ok', path)

# ２学期期末考査の入口
make('期末考査/目次.html', '２学期期末考査 目次', '../index.html', 'トップへ',
     '数学Ⅰ　２学期期末考査', '<span class="mk">期末考査</span>まで',
     '見たい 教材の カードを クリックしてね', [
  {'href':'jugyo/目次.html', 'no':'授業プリント', 'title':'授業プリントの 解説スライド',
   'desc':'2次方程式、x軸との共有点、2次不等式'},
  {'href':'kaitou/目次.html', 'no':'解答', 'title':'授業プリントの 解答',
   'desc':'プリントと 同じ 場所に 答え。かくして 答え合わせも できる'},
  {'href':'taisaku/目次.html', 'no':'考査対策', 'title':'期末考査対策プリント',
   'desc':'練習プリント ①〜⑪ の 問題（PDF）と 解答'},   # 2026-12-21 先生の 指示で「解説スライド」→ 対策プリントの ページ
  # お知らせの カード（教材と ちがう デザイン＝cls:'info'、いちばん 後ろ。先生の 指示 11/17）
  {'href':'試験範囲.html?v=1.1', 'no':'お知らせ', 'title':'試験範囲・提出物',
   'desc':'教科書・問題集の ページ、提出物（ファイル・問題集・自分の 勉強成果）の 提出日、寺子屋スペシャル', 'cls':'info'},   # 2026-11-17（build しない 1枚の HTML、試験範囲.png も）
])

# 学年末考査（三角比）の入口（2026-12-10、先生の 指示。作りは ２学期期末と 同じ）
make('学年末考査/目次.html', '学年末考査 目次', '../index.html', 'トップへ',
     '数学Ⅰ　学年末考査', '<span class="mk">学年末考査</span>まで',
     '見たい 教材の カードを クリックしてね', [
  {'href':'kaitou/目次.html', 'no':'解答', 'title':'授業プリントの 解答',
   'desc':'①〜⑥。プリントと 同じ 場所に 答え。かくして 答え合わせも できる'},
  {'href':'jugyo/目次.html', 'no':'授業プリント', 'title':'授業プリントの 解説スライド',
   'desc':'三角比、三平方の定理、特別角の 三角比'},
  {'href':'douga/目次.html', 'no':'授業動画', 'title':'授業動画（音声つき）',
   'desc':'先生の 説明を 聞きながら 見る。止める・もどすも できる'},   # 2026-12-31 先生の 指示（douga.py）
  {'href':'renshu/enshu_kaitou.html?v=1.6_2027-01-01', 'no':'演習', 'title':'演習プリント の 解答',
   'desc':'演習 1〜19。「？」を タップで 途中式と 答え'},   # 2026-12-30（非公開の 学年末考査まで/make_enshu_kaitou.py が 書く。演習用プリントの QR の 行き先）
  {'href':'renshu/fuyu_kaitou.html?v=2026-12-23', 'no':'冬休みの宿題', 'title':'冬休みの宿題 の 解答',
   'desc':'三角比・表・三平方の定理・小数の かけ算。回収は ３学期 最初の 授業（課題テストも）'},   # 2026-12-23（非公開の 冬休みの宿題/make_fuyu.js が 書く。宿題の 表紙の QR の 行き先）
  {'href':'アンケート.html', 'no':'お知らせ', 'title':'授業アンケート（2学期 数学Ⅰ）',
   'desc':'QR コードを 読みとって 答えてね', 'cls':'info'},   # 2026-12-15〜2027-01-15 ごろ（消す ときは この カードと アンケート.html・anketo_qr.png）
])
# 学年末の 授業プリントの 解答（授業プリントの 下の QR の 行き先。名前・場所を 変えない）。作ったら ここに足す
make('学年末考査/kaitou/目次.html', '授業プリント 解答 目次', '../目次.html', '学年末考査へ',
     '数学Ⅰ　学年末考査まで　授業プリント', '<span class="mk">解答</span>',
     '答え合わせを したい プリントの カードを クリックしてね', [
  {'href':'学年末考査まで%20No.1〜4%20解答.html?v=1.3_2027-01-01', 'no':'No.1〜4', 'title':'① 三角比 の 解答',
   'desc':'①-1〜①-4　三角比の 定義、三平方の定理、特別角の 三角比', 'src':['①']},   # 2026-12-10（kaitou.py gk1、答えは kaitou_nogk1.py）
  {'href':'学年末考査まで%20No.5%20解答.html?v=1.0_2026-12-30', 'no':'No.5', 'title':'② 三角比の表 の 解答',
   'desc':'②-1　表から 三角比の 値・角を 読む', 'src':['②']},   # 2026-12-30（kaitou_nogk2.py）
  {'href':'学年末考査まで%20No.6〜8%20解答.html?v=1.5_2027-01-02', 'no':'No.6〜8', 'title':'③ 三角比の利用 の 解答',
   'desc':'③-1・③-2　辺の 長さ・角度を 求める、四捨五入', 'src':['③']},   # kaitou_nogk3.py
  {'href':'学年末考査まで%20No.9%20解答.html?v=1.0_2026-12-30', 'no':'No.9', 'title':'④ 三角比の相互関係 の 解答',
   'desc':'④-1　1つの 三角比から 残りの 2つを 求める', 'src':['④']},   # kaitou_nogk4.py
  {'href':'学年末考査まで%20No.10〜14%20解答.html?v=1.1_2026-12-30', 'no':'No.10〜14', 'title':'⑤ 三角比の拡張 の 解答',
   'desc':'⑤-1〜⑤-4　90°を 超える 角、＋・−、三角比の 値、相互関係', 'src':['⑤']},   # kaitou_nogk5.py
  {'href':'学年末考査まで%20No.15〜19%20解答.html?v=1.1_2026-12-30', 'no':'No.15〜19', 'title':'⑥ 正弦定理と余弦定理 の 解答',
   'desc':'⑥-1〜⑥-5　三角形の 面積、正弦定理、余弦定理', 'src':['⑥']},   # kaitou_nogk6.py
])
# 学年末の 授業プリントの 解説スライド（できたら ここに足す）
make('学年末考査/jugyo/目次.html', '授業プリント 解説 目次', '../目次.html', '学年末考査へ',
     '数学Ⅰ　学年末考査まで　授業プリント', '<span class="mk">解説</span>スライド',
     '見たい 単元の カードを クリックしてね', [
  {'href':'1-1_三角比.html', 'no':'①-1', 'title':'三角比', 'desc':'sin・cos・tan、向きを そろえて 読む'},   # 2026-12-10（build_gakunen.py、decks_gk1.py）
  {'href':'1-2_三平方の定理.html', 'no':'①-2', 'title':'三平方の定理', 'desc':'斜² ＝ 縦² ＋ 横²、足りない 辺を 求める'},
  {'href':'1-3_特別角の三角比.html', 'no':'①-3・①-4', 'title':'特別角の 三角比', 'desc':'1：2：√3、1：1：√2 と 三角比の 表'},
  {'href':'2-1_三角比の表.html', 'no':'②-1', 'title':'三角比の 表', 'desc':'角度 → 値、値 → 角度、特別角では 表を 使わない'},   # 2026-12-30（decks_gk2.py）
  {'href':'3-1_三角比の利用.html', 'no':'③-1', 'title':'三角比の 利用', 'desc':'2つの 辺を 見て sin・cos・tan を 選ぶ、辺の 長さ'},   # 2026-12-31（decks_gk3.py）
  {'href':'3-2_角度を求める.html', 'no':'③-2', 'title':'角度を 求める', 'desc':'2つの 辺を 見て 選ぶ、表で 一番 近い 角度'},
  {'href':'4-1_三角比の相互関係.html', 'no':'④-1', 'title':'三角比の 相互関係', 'desc':'1つの 三角比から 三角形を かいて、残りの 2つを 求める'},   # 2026-12-31（decks_gk4.py）
  {'href':'5-1_三角比の拡張.html', 'no':'⑤-1・⑤-2', 'title':'三角比の 拡張', 'desc':'90°を 超える 角。sin は 縦、cos は 横、tan は 傾き、点P の 場所で ＋・−'},
  {'href':'5-3_三角比の値.html', 'no':'⑤-3・⑤-4', 'title':'三角比の 値', 'desc':'x軸に 垂直な 線を 下ろして 直角三角形を 作る。1：2：√3 と 1：1：√2、0°〜180° の 表'},
  {'href':'5-5_三角比の相互関係.html', 'no':'⑤-5', 'title':'三角比の 相互関係', 'desc':'1つ わかれば 残りの 2つが わかる。90°を 超える 角は 横に − を つける'},   # 2026-12-31（decks_gk5.py）
  {'href':'6-1_三角形の面積.html', 'no':'⑥-1', 'title':'三角形の 面積', 'desc':'角に 着目して、その角を はさむ 2辺を 使う。公式は 図で 覚える'},   # 2027-01-01（decks_gk6.py）
  {'href':'6-2_正弦定理.html', 'no':'⑥-2', 'title':'正弦定理', 'desc':'向かい合う 辺と 角が セット。2セットを「＝」で 結んで 辺を 求める'},   # 2027-01-01（decks_gk6.py）
  {'href':'6-3_正弦定理_外接円.html', 'no':'⑥-3', 'title':'正弦定理（外接円の 半径）', 'desc':'外接円と きたら 2R。まず 2R、次に 1セットを 選ぶ'},   # 2027-01-01（decks_gk6.py）
  {'href':'6-4_余弦定理_辺.html', 'no':'⑥-4', 'title':'余弦定理（辺を 求める）', 'desc':'はさむ 2辺 → 右辺、向かいの 辺 → 左辺。公式は 図で 覚える'},   # 2027-01-01（decks_gk6.py）
  {'href':'6-5_余弦定理_角.html', 'no':'⑥-5', 'title':'余弦定理（角を 求める）', 'desc':'3つの 辺から 角を。左辺は 求める 角の 向かい'},   # 2027-01-01（decks_gk6.py）
  {'href':'6-6_使い分け.html', 'no':'⑥-6', 'title':'正弦定理と 余弦定理の 使い分け', 'desc':'直角三角形なら 三角比。2辺と 2角 → 正弦定理、3辺と 1角 → 余弦定理'},   # 2027-01-01（decks_gk6.py）
  {'href':'../アンケート.html', 'no':'お知らせ', 'title':'授業アンケート（2学期 数学Ⅰ）',
   'desc':'QR コードを 読みとって 答えてね', 'cls':'info'},   # 2026-12-15〜2027-01-15 ごろ（消す ときは この カードと アンケート.html・anketo_qr.png）
])

# 学年末の 授業動画（音声つきスライド。douga.py で 置いたら ここに足す。2026-12-31）
make('学年末考査/douga/目次.html', '授業動画 目次', '../目次.html', '学年末考査へ',
     '数学Ⅰ　学年末考査まで　授業プリント', '<span class="mk">授業</span>動画',
     '見たい 単元の カードを クリックしてね。音が 出ます', [
  {'href':'3-1_三角比の利用_音声つき.html', 'no':'③-1', 'title':'三角比の 利用', 'desc':'2つの 辺を 見て sin・cos・tan を 選ぶ、辺の 長さ（8分。「書き写しながら見る」は 11分）'},
])

# 授業プリント（スライドができたら ここに足す）
make('期末考査/jugyo/目次.html', '授業プリント 解説 目次', '../目次.html', '期末考査へ',
     '数学Ⅰ　２学期期末考査まで　授業プリント', '<span class="mk">解説</span>スライド',
     '見たい 単元の カードを クリックしてね', [
  {'href':'1-1_因数分解の復習.html', 'no':'①-1', 'title':'因数分解の 復習', 'desc':'4つの パターン ⑴〜⑷'},
  {'href':'1-2_2次方程式の解.html', 'no':'①-2', 'title':'2次方程式の 解', 'desc':'因数分解して 解く ⑴〜⑷'},
  {'href':'1-3_2次方程式の解.html', 'no':'①-3', 'title':'2次方程式の 解 ②', 'desc':'x² に 数が つく ⑴⑵'},
  {'href':'1-4_解の公式.html', 'no':'①-4', 'title':'解の公式', 'desc':'公式に a・b・c を 入れる ⑴〜⑶'},
  {'href':'1-5_解の公式_重解と解なし.html', 'no':'①-5', 'title':'2次方程式の 解 ③', 'desc':'ルートの中が 0、マイナス ⑴⑵'},
  {'href':'1-6_実数解の個数.html', 'no':'①-6', 'title':'実数解の 個数', 'desc':'判別式 D'},
  {'href':'2-1_x軸との共有点.html', 'no':'②-1', 'title':'x軸との 共有点', 'desc':'y ＝ 0 と して 考える ⑴⑵'},
  {'href':'2-2_x軸との共有点.html', 'no':'②-2', 'title':'x軸との 共有点 ②', 'desc':'接する・共有点なし ⑴⑵'},
  {'href':'2-3_x軸との位置関係.html', 'no':'②-3', 'title':'x軸との 位置関係', 'desc':'交わる・接する・交わらない'},
  {'href':'練習_x軸との共有点.html', 'no':'練習', 'title':'練習プリント x軸との 共有点', 'desc':'①〜⑧ 16問'},   # 2026-11-08（decks_renshu.py）
  {'href':'3-2_2次不等式_練習編_v2.html', 'no':'③-1', 'title':'2次不等式 練習編', 'desc':'テンポよく 塗って 答える ⑴〜⑿'},
  {'href':'../app/2次不等式_塗って答える.html?v=1.0', 'no':'アプリ', 'title':'2次不等式 塗って 答える（練習アプリ）', 'desc':'塗る ところ と 白丸・黒丸 → 答えを えらぶ。問題は 毎回 かわる'},   # 2026-11-13（期末考査/app/、build しない 1枚の HTML。版を 上げたら ?v= も）
  {'href':'3-1_2次不等式の解法_v2.html', 'no':'③-2', 'title':'2次不等式の 解き方', 'desc':'Step❶〜❸ ⑴⑵'},   # 正式版（ver 2）。前の 版 3-1_2次不等式の解法.html は ファイルだけ 残す（タグ 3-1_v1.4）
  {'href':'3-3_2次不等式の解法_v2.html', 'no':'③-3', 'title':'2次不等式 いろいろ', 'desc':'接する・交わらない ⑴〜⑷'},   # 正式版（ver 2、2026-11-07）
  {'href':'3-4_2次不等式の解法_v2.html', 'no':'③-4', 'title':'x² の前が マイナス', 'desc':'−1 を かけて 解く'},   # 正式版（ver 2、2026-11-07）
])

# 授業プリントの 解答（kaitou.py で 作ったら ここに足す。作り直したら ?v= も 上げる）
make('期末考査/kaitou/目次.html', '授業プリント 解答 目次', '../目次.html', '期末考査へ',
     '数学Ⅰ　２学期期末考査まで　授業プリント', '<span class="mk">解答</span>',
     '答え合わせを したい プリントの カードを クリックしてね', [
  {'href':'２学期期末考査まで%20No.1〜6%20解答.html?v=1.6_2026-10-30', 'no':'No.1〜6', 'title':'No.1〜6 の 解答',
   'desc':'①-1〜①-6　2次方程式、解の公式、実数解の個数'},
  {'href':'２学期期末考査まで%20No.7〜9%20解答.html?v=1.1_2026-11-01', 'no':'No.7〜9', 'title':'No.7〜9 の 解答',
   'desc':'②-1〜②-3　x軸との 共有点、グラフの 概形'},
  {'href':'２学期期末考査まで%20No.10〜16%20解答.html?v=1.1_2026-11-19', 'no':'No.10〜16', 'title':'No.10〜16 の 解答',
   'desc':'③-1〜③-4　2次不等式（塗る ところ・白丸／黒丸 も）'},
])

# 期末考査対策プリント（2026-12-21 先生の 指示：解説スライドの 目次 → 練習プリント ①〜⑪ の 問題（pdf）と 解答の ページ）
# 問題の pdf は 非公開の 数学Ⅰ/練習プリント/make_pdf.py が ここ（期末考査/taisaku/）に 書く。解答の ページは renshu/（プリントの QR の 行き先）
make('期末考査/taisaku/目次.html', '期末考査対策プリント 目次', '../目次.html', '期末考査へ',
     '数学Ⅰ　２学期期末考査', '<span class="mk">対策</span>プリント',
     '練習プリント ①〜⑪ の 問題（PDF）と 解答。見たい カードを クリックしてね', [
  {'href':'練習プリント①〜⑧_x軸との共有点.pdf?v=2026-12-21', 'no':'①〜⑧ 問題', 'title':'x軸との 共有点',
   'desc':'問題の PDF（A5 横・8枚）。x座標・個数・グラフの 概形'},
  {'href':'../renshu/x軸との共有点_ヒント.html', 'no':'①〜⑧ 解答', 'title':'x軸との 共有点 の 解答・ヒント',
   'desc':'問題ごとに「答えを見る」、その 下に ヒント'},
  {'href':'練習プリント⑨_2次不等式.pdf?v=2026-12-21', 'no':'⑨ 問題', 'title':'2次不等式',
   'desc':'問題の PDF（A4・15問）。図を 参考に 解く'},
  {'href':'../renshu/futoushiki_kaitou.html', 'no':'⑨ 解答', 'title':'2次不等式 の 解答',
   'desc':'塗った グラフと 答え'},
  {'href':'練習プリント⑩_期末考査対策.pdf?v=2026-12-21', 'no':'⑩ 問題', 'title':'期末考査対策',
   'desc':'問題の PDF（A4・4枚）。解の公式・2次方程式・グラフ・2次不等式・小テスト'},
  {'href':'../renshu/taisaku_kaitou.html', 'no':'⑩ 解答', 'title':'期末考査対策 の 解答',
   'desc':'問題ごとに「答えを見る」'},
  {'href':'練習プリント⑪_2次方程式.pdf?v=2026-12-21', 'no':'⑪ 問題', 'title':'2次方程式 34問',
   'desc':'問題の PDF（A4・1枚）。因数分解・解の公式'},
  {'href':'../renshu/houteishiki_kaitou.html', 'no':'⑪ 解答', 'title':'2次方程式 の 解答',
   'desc':'途中式と 答え'},
])
