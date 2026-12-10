"""JavaScript 入門の 01〜11 の ページを 作る（先生用。生徒は 読まなくて よい）。
python make_js.py   → この フォルダに 01_…html 〜 11_…html を 書く
ページの 中の「この ページの プログラム」（灰色の 枠）と、本当に 動く <script> は
同じ 文字から 作るので、いつも 一致する。直す ときは ここの L を 直して 作り直す。
"""
import html, os

HERE = os.path.dirname(os.path.abspath(__file__))

L = []

L.append(dict(
    file="01_ボタンで命令.html", title="ボタンを 押すと…",
    lead="プログラムは コンピュータへの <strong>命令</strong>。まずは「ボタンを 押したら メッセージを 出して」と 命令して みよう。",
    html="""<button onclick="alert('こんにちは！')">あいさつ</button>
<button onclick="alert('今日は いい 天気ですね')">天気</button>""",
    js="",
    yaku=[("onclick=\"…\"", "押されたら（クリック されたら）、… の 命令を する"),
          ("alert('こんにちは！')", "「こんにちは！」と 書いた 小さな 画面（メッセージ）を 出す"),
          ("' '", "文字は ' ' で はさむ（はさまないと、命令の 名前と まちがえられる）")],
    point="""<p>JavaScript（ジャバスクリプト）は、ブラウザに 命令する ための ことば。
HTML の ボタンに <code>onclick="命令"</code> と 書く だけで、押した ときの 動きを 決められます。</p>""",
    tries=["<code>'こんにちは！'</code> を 自分の 名前に 変えて 保存 → ブラウザで 更新（F5）→ ボタンを 押す",
           "ボタンを もう 1つ 作って、ちがう メッセージを 出す",
           "<code>'</code> を 1つ 消すと どう なる？（1文字 まちがえる だけで 動かなく なる。プログラムは とても 正直）"],
    yosou=["「天気」の ボタンを 押すと、何と 出る？",
           "alert を alart に まちがえると どう なる？"],
))

L.append(dict(
    file="02_命令をまとめる.html", title="命令を まとめる・上から 順番",
    lead="命令を いくつか まとめて <strong>名前</strong> を つけられます。まとめた 命令は <strong>上から 順番に</strong> 1つずつ 動きます。",
    html="""<button onclick="asa()">朝の あいさつ</button>""",
    js="""function asa() {
  alert("おはよう");
  alert("今日は 数学の 小テスト");
  alert("がんばろう！");
}""",
    yaku=[("function asa() { … }", "「asa」と いう 名前で、命令を まとめる（function ＝ 命令の まとまり）"),
          ("{ } の 中", "まとめた 命令。上から 順番に 1つずつ する"),
          (";", "命令の 終わりの しるし（日本語の 「。」）"),
          ("onclick=\"asa()\"", "押されたら、asa の 命令を する")],
    point="""<p>名前（asa）は 自分で 決めて よい（英字で）。<code>hello</code> でも <code>ohayou</code> でも OK。
ただし <strong>function の 名前と onclick の 名前を そろえる</strong>。</p>
<p>文字を はさむ のは <code>" "</code> でも <code>' '</code> でも よい。</p>""",
    tries=["alert の 行の 順番を 入れかえると？",
           "alert の 行を 1行 足して、4回 出る ように する",
           "名前を <code>asa</code> から <code>yoru</code> に 変える。どこと どこを 変えないと 動かない？"],
    yosou=["ボタンを 押すと、メッセージは 何回 出る？ どの 順番？"],
))

L.append(dict(
    file="03_文字を書きかえる.html", title="ページの 文字を 書きかえる",
    lead="alert は 毎回 閉じるのが めんどう。こんどは <strong>ページの 中の 文字</strong> を 書きかえて みよう。",
    html="""<p id="tenki">今日の 天気は？</p>
<button onclick="hare()">晴れ</button>
<button onclick="ame()">雨</button>""",
    js="""function hare() {
  document.getElementById("tenki").textContent = "今日は 晴れ ☀";
}

function ame() {
  document.getElementById("tenki").textContent = "今日は 雨 ☂";
}""",
    yaku=[("document.getElementById(\"tenki\")", "ページの 中から、id が tenki の ところを 見つける"),
          (".textContent = \"今日は 晴れ ☀\"", "その 文字を「今日は 晴れ ☀」に 書きかえる")],
    point="""<p>長いけれど、<strong>決まり文句</strong>。「id で 見つけて、文字を 入れかえる」と 読めば よい。</p>
<p>HTML の <code>id="tenki"</code> と、プログラムの <code>"tenki"</code> が 同じ だから つながる。</p>""",
    tries=["「くもり」の ボタンを 足す（HTML に ボタン、JavaScript に function を 1つずつ）",
           "<code>\"tenki\"</code> を <code>\"tenk\"</code> に まちがえると、ボタンを 押した とき どう なる？",
           "「今日の 天気は？」の 行の 下に もう 1つ <code>&lt;p id=\"kion\"&gt;</code> を 作り、晴れなら「25℃」、雨なら「18℃」と 出す"],
    yosou=["「晴れ」を 押した あと「雨」を 押すと、文字は どう なる？"],
))

L.append(dict(
    file="04_色や大きさを変える.html", title="色や 大きさを 変える",
    lead="CSS で 習った <strong>見た目</strong> も、ボタンで 変えられます。",
    html="""<p id="moji">この 文字の 見た目を 変えよう</p>
<button onclick="aka()">赤く</button>
<button onclick="ookiku()">大きく</button>
<button onclick="moto()">もとに もどす</button>""",
    js="""function aka() {
  document.getElementById("moji").style.color = "red";
}

function ookiku() {
  document.getElementById("moji").style.fontSize = "40px";
}

function moto() {
  document.getElementById("moji").style.color = "black";
  document.getElementById("moji").style.fontSize = "20px";
}""",
    yaku=[("document.getElementById(\"moji\")", "id が moji の ところを 見つける（③ と 同じ）"),
          (".style.color = \"red\"", "文字の 色を 赤に（CSS の <code>color: red;</code> と 同じ）"),
          (".style.fontSize = \"40px\"", "文字の 大きさを 40px に（CSS の <code>font-size: 40px;</code> と 同じ）")],
    point="""<p>CSS の <code>font-size</code> は、JavaScript では <code>fontSize</code>。
<strong>「-」を 消して、次の 字を 大文字に</strong> する。<code>background-color</code> → <code>backgroundColor</code>。</p>""",
    tries=["<code>\"red\"</code> を <code>\"blue\"</code> や <code>\"#ff9900\"</code> に",
           "「背景を 黄色に」の ボタンを 足す（<code>.style.backgroundColor = \"yellow\"</code>）",
           "「もとに もどす」で、背景も もどす"],
    yosou=["「赤く」→「大きく」の 順に 押すと、文字は どう なる？ 赤は 消える？"],
))

L.append(dict(
    file="05_変数_数を覚える箱.html", title="数を 覚える 箱（変数）",
    lead="押した 回数を 数えたい。そのためには、数を 覚えて おく <strong>箱</strong>（変数）が 要ります。",
    html="""<p>押した 回数：<span id="kaisu">0</span> 回</p>
<button onclick="osu()">押す</button>""",
    js="""let kazu = 0;

function osu() {
  kazu = kazu + 1;
  document.getElementById("kaisu").textContent = kazu;
}""",
    yaku=[("let kazu = 0;", "「kazu」と いう 名前の 箱を 作って、0 を 入れて おく"),
          ("kazu = kazu + 1;", "いまの kazu に 1 を 足して、その 答えを kazu に 入れ直す"),
          (".textContent = kazu", "箱の 中身（数）を 表示する。<code>\" \"</code> で はさまない！")],
    point="""<p><strong>数学の ＝ と ちがう！</strong> プログラムの <code>=</code> は「右の 答えを、左の 箱に 入れる」。</p>
<p>数学なら <code>x = x + 1</code> は ありえない 式だけど、プログラムでは「x を 1 増やす」と いう 意味。</p>""",
    tries=["<code>+ 1</code> を <code>+ 10</code> に。<code>* 2</code>（2倍）に すると？（0 から 始まると…？ 最初を 1 に して みよう）",
           "「1 へらす」の ボタンを 足す（function を 1つ 足す）",
           "<code>.textContent = kazu</code> を <code>.textContent = \"kazu\"</code> に すると、何と 出る？"],
    yosou=["3回 押すと、何と 出る？",
           "let kazu = 0; を function の { } の 中に 入れると、どう なる？"],
))

L.append(dict(
    file="06_計算する.html", title="計算する",
    lead="コンピュータは 計算が 得意。かけ算の 記号は <code>×</code> では なく <code>*</code> です。",
    html="""<p>1個 120円の パンを 3個 買うと…</p>
<button onclick="keisan()">計算する</button>
<p id="kotae" class="dekai"></p>""",
    js="""function keisan() {
  let nedan = 120;
  let kosu = 3;
  let goukei = nedan * kosu;
  document.getElementById("kotae").textContent = "合計 " + goukei + " 円";
}""",
    yaku=[("let nedan = 120;", "箱 nedan に 120 を 入れる"),
          ("let goukei = nedan * kosu;", "nedan × kosu を 計算して、箱 goukei に 入れる"),
          ("\"合計 \" + goukei + \" 円\"", "文字と 数を ＋ で つなげる → 「合計 360 円」")],
    point="""<p>計算の 記号：<code>+</code> たす　<code>-</code> ひく　<code>*</code> かける　<code>/</code> わる　<code>( )</code> かっこ</p>
<p>文字（<code>" "</code> で はさんだ もの）と ＋ で つなぐと、<strong>計算せずに くっつく</strong>。</p>""",
    tries=["個数を 5 に 変える",
           "消費税 10% を 入れる（<code>nedan * kosu * 1.1</code>）",
           "<code>\"合計 \" + 1 + 2</code> を 表示すると？ <code>\"合計 \" + (1 + 2)</code> だと？"],
    yosou=["ボタンを 押すと 何と 出る？ 自分で 計算して から 押そう。"],
))

L.append(dict(
    file="07_入力を使う.html", title="入力を 使う",
    lead="人が 入力した 文字や 数を、プログラムで 使って みよう。",
    html="""<input id="namae" placeholder="名前を 入れてね">
<button onclick="aisatsu()">あいさつ</button>
<p id="kekka"></p>

<input id="kazu1" size="4"> ＋ <input id="kazu2" size="4">
<button onclick="tasu()">計算</button>
<p id="kotae"></p>""",
    js="""function aisatsu() {
  let namae = document.getElementById("namae").value;
  document.getElementById("kekka").textContent = "こんにちは、" + namae + "さん！";
}

function tasu() {
  let a = Number(document.getElementById("kazu1").value);
  let b = Number(document.getElementById("kazu2").value);
  document.getElementById("kotae").textContent = a + b;
}""",
    yaku=[("document.getElementById(\"namae\").value", "id が namae の 入力らんに 書かれた もの"),
          ("let namae = …;", "それを 箱 namae に 入れる"),
          ("Number( … )", "文字を 数に 変える")],
    point="""<p>入力らんの 中身は、数を 書いても いつも <strong>「文字」</strong>。</p>
<p><code>Number( )</code> が ないと、2 と 3 は "2" と "3" の まま くっついて <strong>「23」</strong> に なって しまう（⑥ の ＋ と 同じ）。</p>""",
    tries=["<code>Number( )</code> を 2つ とも 消して、2 と 3 を 足すと？",
           "数の らんに「あ」を 入れると 何と 出る？（NaN ＝ 数じゃない）",
           "かけ算の ボタンも 作る"],
    yosou=["名前に「たろう」と 入れて 押すと、何と 出る？"],
))

L.append(dict(
    file="08_もしも_if.html", title="もしも 〜 なら（if）",
    lead="「もし あたり なら こう、そう でなければ こう」。場合 分けが できると、ゲームが 作れます。",
    html="""<p>ひみつの 数（1〜10）を 当てよう</p>
<input id="yosou" size="4">
<button onclick="kotaeru()">こたえる</button>
<p id="kekka" class="dekai"></p>""",
    js="""let himitsu = 7;

function kotaeru() {
  let n = Number(document.getElementById("yosou").value);

  if (n === himitsu) {
    document.getElementById("kekka").textContent = "あたり！";
  } else {
    document.getElementById("kekka").textContent = "はずれ…";
  }
}""",
    yaku=[("let himitsu = 7;", "ひみつの 数 7 を 箱に 入れて おく"),
          ("if ( n === himitsu ) { A }", "もし n と himitsu が 等しい なら、A を する"),
          ("else { B }", "そう でなければ、B を する")],
    point="""<p><code>=</code>（1つ）は「箱に 入れる」。<code>===</code>（3つ）は「<strong>等しいか くらべる</strong>」。</p>
<p>くらべる 記号：<code>===</code> 等しい　<code>&lt;</code> より 小さい　<code>&gt;</code> より 大きい　<code>&lt;=</code> 以下　<code>&gt;=</code> 以上</p>""",
    tries=["ひみつの 数を 変える",
           "はずれの とき「もっと 大きい」「もっと 小さい」と 教える：<br><code>} else if (n &lt; himitsu) {</code> を 間に 入れて 3つに 分ける",
           "あたりの とき、文字を 赤く する（④ の style.color）"],
    yosou=["5 を 入れると？ 7 を 入れると？",
           "=== を = に まちがえると、どう なる？（なんでも あたりに なる！）"],
))

L.append(dict(
    file="09_ランダム_おみくじ.html", title="でたらめな 数（おみくじ）",
    lead="毎回 ちがう 結果に したい ときは、コンピュータに <strong>でたらめな 数</strong>（乱数）を 出して もらいます。",
    html="""<p id="kuji" class="dekai">？</p>
<button onclick="hiku()">おみくじを ひく</button>""",
    js="""function hiku() {
  let n = Math.floor(Math.random() * 3);

  if (n === 0) {
    document.getElementById("kuji").textContent = "大吉";
  } else if (n === 1) {
    document.getElementById("kuji").textContent = "吉";
  } else {
    document.getElementById("kuji").textContent = "凶";
  }
}""",
    yaku=[("Math.random()", "0 以上 1 未満の でたらめな 数（0.372… など）"),
          ("Math.random() * 3", "それを 3倍 → 0 以上 3 未満"),
          ("Math.floor( … )", "小数を 切り捨て → <strong>0, 1, 2 の どれか</strong>"),
          ("else if ( … )", "そう でなく、もし … なら")],
    point="""<p><code>Math.floor(Math.random() * 3)</code> は「0, 1, 2 から 1つ」の <strong>決まり文句</strong>。</p>
<p><code>* 6</code> に すれば 0〜5 の 6通り。<code>+ 1</code> すれば サイコロ（1〜6）。</p>""",
    tries=["「中吉」を 足して 4種類に（<code>* 4</code> と、else if を 1つ 足す）",
           "サイコロに する（<code>Math.floor(Math.random() * 6) + 1</code> を そのまま 表示）",
           "大吉の とき だけ 文字を 赤く"],
    yosou=["何回か ひいて みよう。「大吉」が 出る 確率は？"],
))

L.append(dict(
    file="10_くりかえし_for.html", title="くりかえす（for）",
    lead="同じ 命令を 10回、100回… 何回も 書くのは 大変。<strong>くりかえし</strong> を 使えば 1か所で すみます。",
    html="""<button onclick="naraberu()">星を 10個 ならべる</button>
<p id="hoshi" class="dekai"></p>""",
    js="""function naraberu() {
  let moji = "";

  for (let i = 1; i <= 10; i = i + 1) {
    moji = moji + "★";
  }

  document.getElementById("hoshi").textContent = moji;
}""",
    yaku=[("let moji = \"\";", "空っぽの 文字の 箱を 作る"),
          ("for ( let i = 1;  i <= 10;  i = i + 1 ) { … }",
           "i を 1 から 始めて、i が 10 以下の 間、i を 1 ずつ 増やしながら { } を くりかえす（＝10回）"),
          ("moji = moji + \"★\";", "箱の 文字の 後ろに ★ を 1つ 足す")],
    point="""<p>くりかえしの 回数は <code>i &lt;= 10</code> の 10 を 変える だけ。100回でも 1000回でも 同じ 長さ。</p>""",
    tries=["10 を 100 に",
           "<code>\"★\"</code> を <code>i + \" \"</code> に すると？（1 2 3 … 10）",
           "九九の 2の段を 出す：<code>moji = moji + (2 * i) + \" \";</code>"],
    yosou=["ボタンを 2回 押すと、星は 20個に なる？"],
))

L.append(dict(
    file="11_完成見本_数あてゲーム.html", title="完成見本：数あて ゲーム",
    lead="①〜⑩ で 習った ものだけで ゲームが 作れます。どの 行が、何回目で 習った ものか 探しながら 読もう。",
    html="""<p>1〜100 の ひみつの 数を 当てよう</p>
<input id="yosou" size="5">
<button onclick="kotaeru()">こたえる</button>
<p id="hint" class="dekai">？</p>
<p>こたえた 回数：<span id="kaisu">0</span> 回</p>
<button onclick="saisho()">はじめから</button>""",
    js="""let himitsu = Math.floor(Math.random() * 100) + 1;
let kaisu = 0;

function kotaeru() {
  let n = Number(document.getElementById("yosou").value);
  kaisu = kaisu + 1;
  document.getElementById("kaisu").textContent = kaisu;

  if (n === himitsu) {
    document.getElementById("hint").textContent = "あたり！ " + kaisu + " 回";
    document.getElementById("hint").style.color = "red";
  } else if (n < himitsu) {
    document.getElementById("hint").textContent = n + " より 大きい ↑";
    document.getElementById("hint").style.color = "blue";
  } else {
    document.getElementById("hint").textContent = n + " より 小さい ↓";
    document.getElementById("hint").style.color = "green";
  }
}

function saisho() {
  himitsu = Math.floor(Math.random() * 100) + 1;
  kaisu = 0;
  document.getElementById("kaisu").textContent = kaisu;
  document.getElementById("hint").textContent = "？";
  document.getElementById("hint").style.color = "black";
  document.getElementById("yosou").value = "";
}""",
    yaku=[("let himitsu = Math.floor(Math.random() * 100) + 1;", "1〜100 の でたらめな 数を 箱に（⑤ 箱・⑨ でたらめ）"),
          ("let kaisu = 0;  kaisu = kaisu + 1;", "こたえた 回数を 数える（⑤）"),
          ("Number(document.getElementById(\"yosou\").value)", "入力された 数（⑦）"),
          ("if … else if … else", "あたり／もっと 大きい／もっと 小さい の 3つに 分ける（⑧）"),
          (".textContent = …　.style.color = …", "文字と 色を 変える（③・④）"),
          ("function saisho() { … }", "「はじめから」：ひみつの 数を 決め直して、表示を もとに もどす（②）")],
    point="""<p>大きな プログラムも、小さな 命令の 組み合わせ。うまく いく コツは「1行 書いたら、すぐ 動かして 確かめる」。</p>""",
    tries=["1〜10 の ゲームに する（変える ところは 2か所）",
           "あたりの とき「すごい！」も alert で 出す",
           "10回 こたえても 当たらなかったら「ゲームオーバー」と 出す（if を 足す）"],
    yosou=["いちばん 少ない 回数で 当てる には、最初に いくつを 入れると よい？"],
))

N = len(L)
MARU = "①②③④⑤⑥⑦⑧⑨⑩⑪⑫"


def esc(s):
    return html.escape(s, quote=False)


def indent(s, n):
    pad = " " * n
    return "\n".join(pad + x if x else "" for x in s.split("\n"))


for i, d in enumerate(L):
    no = MARU[i]
    rows = "\n".join(
        f"      <tr><td><code>{esc(c)}</code></td><td>{j}</td></tr>" for c, j in d["yaku"])
    tries = "\n".join(f"    <li>{t}</li>" for t in d["tries"])
    yosou = "\n".join(f"  Q{k+1}. {q}" for k, q in enumerate(d["yosou"]))
    prev = f'<a href="{L[i-1]["file"]}">← {MARU[i-1]} {L[i-1]["title"]}</a>' if i else '<span></span>'
    nxt = f'<a href="{L[i+1]["file"]}">{MARU[i+1]} {L[i+1]["title"]} →</a>' if i + 1 < N else '<a href="12_練習_自分のJS.html">練習：自分の JavaScript →</a>'
    jsblock = f"""  <pre class="code"><span class="lbl">JavaScript の 部分（いちばん 下の &lt;script&gt; の 中）</span>{esc(d["js"])}</pre>
""" if d["js"] else ""
    script = f"""
  <script>
{indent(d["js"], 4)}
  </script>
""" if d["js"] else ""
    page = f"""<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>JavaScript {no} {d["title"]}</title>
  <!-- 見た目（この 教材 共通。読まなくて よい） -->
  <link rel="stylesheet" href="kyozai.css">
</head>
<body>
  <h1>{no} {d["title"]}</h1>
  <p class="lead">{d["lead"]}</p>

  <!-- ===== ここから 動かす 部分 ===== -->
  <div class="demo">
{indent(d["html"], 4)}
  </div>
  <!-- ===== ここまで ===== -->

  <h2>この ページの プログラム</h2>
  <p>ボタンを 押す 前に、まず 読んで <strong>何が 起きるか 予想</strong> しよう。</p>
  <pre class="code"><span class="lbl">HTML の 部分</span>{esc(d["html"])}</pre>
{jsblock}
  <details>
    <summary>日本語に すると…（予想 してから 開こう）</summary>
    <table>
      <tr><th>プログラム</th><th>意味</th></tr>
{rows}
    </table>
  </details>

  <div class="point">
{indent(d["point"], 4)}
  </div>

  <h2>ためしてみよう</h2>
  <p class="chuui">この ファイルを メモ帳（VS Code など）で 開いて 書きかえ、保存 → ブラウザで 更新（F5）。
  変えるのは {"いちばん 下の &lt;script&gt; の 中 と、" if d["js"] else ""}「ここから 動かす 部分」の 中。上の 黒い 枠は 説明用の 写し なので 変わりません。</p>
  <ol>
{tries}
  </ol>

  <p class="nav">{prev}<a href="index.html">目次</a>{nxt}</p>
{script}</body>
</html>

<!--
  予想してみよう
{yosou}
-->
"""
    with open(os.path.join(HERE, d["file"]), "w", encoding="utf-8") as f:
        f.write(page)
    print(d["file"])
