/* ③-1 確率変数と確率分布。いまは No.13（確率の記号 P）だけの 試作 ver 0.2
   説明の 例は プリントの 問（X＝3・X≧8・X＝5）と ちがう 数で（同じ ことを 2回 聞かない） */
const COINS = `<div class="coins">${[...'表裏表裏裏表裏裏表裏'].map(c => `<s class="${c==='表'?'h':''}">${c}</s>`).join('')}</div>`;
const PRE = 'コインを10枚投げる', NO = 'プリント No.13　例題6 ⑴';
const Pq = ex => `<span class="mt"><i>P</i>(${ex.replace('X','<i>X</i>')})</span>`;
const DECK = {no:'③-1', part:'確率の記号 P', title:'③-1 確率変数と確率分布', pages:[
  {tag:'説明', name:'確率を記号で書く', t:'確率を、記号で短く書く', body:`<div class="sy">
      <div class="l1" data-s="1">表が4枚になる確率</div>
      <div class="l2" data-s="2"><span class="c"><i class="mt">X</i> が 4</span>になる<span class="p">確率</span><small><i class="mt">X</i> ＝ 表の枚数</small></div>
      <div class="big mt"><i class="p" data-s="3" data-fly=".l2 .p">P</i><span data-s="3">(</span><span class="c" data-s="3" data-fly=".l2 .c"><i>X</i><span>＝</span><span>4</span></span><span data-s="3">)</span></div>
      <div class="tags" data-s="4"><div>確率<br>Probability</div><div>どうなる確率か</div></div>
      <div class="ck" data-s="5"><span class="tg">確かめ</span><span>${Pq('X ＝ 7')} は、何の確率？</span><b data-s="6" style="color:var(--acc)">表が7枚になる確率</b></div></div>`,
    steps:[
      {memo:'ここで初めて出てくる書き方。数学Aでは「確率は」とことばで書いていた。'},
      {memo:'何度も書くには長い。これを短くしていく。'},
      {memo:'X は表の枚数（No.12）。「表が4枚」を「X が 4」と言いかえる。'},
      {memo:'「確率」が P に、「X が 4」がかっこの中に入る。順番は日本語と逆になる。'},
      {memo:'P は Probability（確率）の頭文字。かっこの中は「どうなる確率か」。P×X というかけ算ではない。'},
      {memo:'記号からことばにもどす練習。声に出して答えさせる。'},
      {memo:'かっこの中の数だけが変わる。'}]},
  {tag:'例1', name:'ちょうど4枚', t:'表が<b>ちょうど4枚</b><br class="pb">になる確率は？', pre:PRE, pic:COINS,
    rows:FR({ex:'X ＝ 4', s:3, bars:[4], a:4, ans:'0.205'}), steps:[
      {memo:'例1。10枚のうち4枚が表。'},
      {call:[5,'棒の高さ ＝ 確率'], memo:'No.12の表を棒グラフにしたもの。横が表の枚数 X。どの棒を見ればよいか、先に予想させる。'},
      {lit:[4], call:[4,'4枚になる確率'], memo:'4の棒だけを見る。'},
      {lit:[4], memo:'さっきの書き方で書く。'},
      {lit:[4], memo:'棒の上の数がそのまま答え。10枚投げることを100回やると、4枚になるのは20回くらい。'}]},
  {tag:'例2', name:'7枚以上', t:'表が<b>7枚以上</b><br class="pb">になる確率は？', pre:PRE,
    rows:FR({ex:'X ≧ 7', s:3, bars:[7,8,9,10], v:5, a:6, ans:'0.172'})
      + `<div class="fr" data-dim="5">${FM('X ＞ 7', 4)}<span class="nt" data-s="4">なら、7は入らない</span></div>`, steps:[
      {memo:'例2。今度は1本ではない。'},
      {memo:'どの棒を見ればよいか、本数を答えさせる。'},
      {lit:[7,8,9,10], call:[7,'「以上」は7も入る'], memo:'7枚、8枚、9枚、10枚のどれでもよいので、4本を合わせる。'},
      {lit:[7,8,9,10], memo:'「以上」は ≧。＝ がついているので 7 も入る。'},
      {lit:[8,9,10], off:[7], call:[7,'＞ なら入らない'], memo:'＝ がない ＞ は「7より大きい」。7の棒がはずれる。'},
      {lit:[7,8,9,10], memo:'もとの ≧ にもどる。7枚と8枚が同時に起こることはないので、そのままたしてよい（数学A）。'},
      {lit:[7,8,9,10], memo:'4本をたした値。'}]},
  {tag:'例3', name:'2枚以下', t:'表が<b>2枚以下</b><br class="pb">になる確率は？', pre:PRE,
    rows:FR({ex:'X ≦ 2', s:3, bars:[0,1,2], v:4, a:5, ans:'0.055'}), steps:[
      {memo:'例3。「以下」。'},
      {memo:'今度は左側。どの棒か答えさせる。'},
      {lit:[0,1,2], call:[2,'0も入る'], memo:'0枚を忘れやすい。'},
      {lit:[0,1,2], memo:'「以下」は ≦。'},
      {lit:[0,1,2], memo:'3本をたす。'},
      {lit:[0,1,2], memo:'あとで出てくる P(X≧8) と同じ値になる。グラフが左右対称だから。'}]},
  {tag:'例4', name:'4枚以上6枚以下', t:'表が<b>4枚以上6枚以下</b>になる確率は？', big:'表が<b>4枚以上6枚以下</b><br>になる確率は？', pre:PRE,
    rows:FR({ex:'4 ≦ X ≦ 6', s:3, bars:[4,5,6], v:4, a:5, ans:'0.656'}), steps:[
      {memo:'例4。両側から区切る。'},
      {memo:'どこからどこまでか答えさせる。'},
      {lit:[4,5,6], call:[5,'4も6も入る'], memo:'まん中の3本。'},
      {lit:[4,5,6], memo:'X を 4 と 6 ではさむ。4以上と6以下を1つの式に書いたもの。'},
      {lit:[4,5,6], memo:'3本をたす。'},
      {lit:[4,5,6], memo:'全体の約3分の2。この 4〜6 は、No.15 の標準偏差でもう一度出てくる。'}]},
  ...[['①','X ＝ 3',[3],'0.117','3の棒','3の棒の、上の数。'],['②','X ≧ 8',[8,9,10],'0.055','8も入る','例2と同じ。8・9・10の3本。'],['③','X ＝ 5',[5],'0.246','いちばん高い棒','いちばん出やすい5枚でも、4回に1回くらい。']].map(([n,ex,b,a,c,m]) => {
    const one = b.length === 1;
    return {tag:'問'+n, q:true, name:Pq(ex), t:`${Pq(ex)} をグラフから読み取ろう`, big:`${Pq(ex)} を<br>グラフから読み取ろう`, pre:NO+' '+n,
      rows:FR({ex, s:1, bars:b, v:3, a:one?3:4, ans:a, q:true}), steps:[
        {memo:'プリントの問題。ここからは自分で答える。'},
        {memo:'書く時間をとる。できた人は、隣の人と棒を指して確かめる。'},
        {lit:b, call:[b[0],c], memo:m},
        ...(one ? [] : [{lit:b, memo:'3本をたす。'}]),
        {lit:b, memo:'プリントの答えを確かめる。'}]}; }),
]};
