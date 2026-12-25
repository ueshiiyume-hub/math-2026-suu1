/* ③-1 確率変数と確率分布。いまは No.13（確率の記号 P）だけの 試作 */
const COINS = `<div class="coins">${[...'表裏裏表裏裏裏表裏裏'].map(c => `<s class="${c==='表'?'h':''}">${c}</s>`).join('')}</div>`;
const Q1 = `<div class="q">コインを10枚投げて、<br class="pb">表がちょうど3枚になる確率は？</div>${COINS}`;
const W1 = `<div class="w"><span class="c"><i>X</i> が 3</span> になる <span class="p">確率</span></div>`;
const FM = (w, ex, r) => `<div class="w">${it(w)}</div><div class="f">${PX(ex)}${r ? `<span class="n"> ＝ ${r}</span>` : ''}</div>`;
const ASK = n => `<div class="ask"><div class="t"><b>プリント No.13</b>グラフから読み取って書こう</div><div class="r">${
  [['①','X ＝ 3','0.117'],['②','X ≧ 8','0.055'],['③','X ＝ 5','0.246']].map(([m,e,a],i) =>
  `<div class="${i===n-1?'now':''}">${m} <i>P</i>(${it(e)})＝約<span class="fill">${i<n?a:''}</span></div>`).join('')}</div></div>`;
const NO = 'プリント No.13';
const DECK = {no:'③-1', title:'③-1 確率変数と確率分布', pages:[
  {name:'確率の記号 P', no:NO, steps:[
    {top:Q1, call:[5,'棒の高さ ＝ 確率'], memo:'No.12の表を棒グラフにしたもの。横が表の枚数 X、高さがその枚数になる確率。どの棒を見ればよいか、先に予想させる。'},
    {top:Q1, lit:[3], call:[3,'3枚になる確率'], memo:'X＝3 の棒だけを見る。ほかの棒は関係ない。'},
    {top:W1, lit:[3], memo:'「表が3枚」を「X が 3」と言いかえる。X は表の枚数のこと。'},
    {top:W1 + `<div class="f">${PX('X ＝ 3')}</div>`, lit:[3], memo:'P は Probability（確率）の頭文字。かっこの中は「どうなる確率か」。P×X ではない。「ピー、エックス イコール 3」と読む。'},
    {top:W1 + `<div class="f">${PX('X ＝ 3')}<span class="n"> ＝ <span class="res">0.117</span></span></div>`, lit:[3], call:[3,'高さを読む'], memo:'10枚投げることを100回やると、3枚になるのは12回くらい、ということ。'},
  ]},
  {name:'「以上」は棒を合わせる', no:NO, steps:[
    {top:FM('X が 8 <b>以上</b> になる確率','X ≧ 8'), memo:'かっこの中が変わった。どの棒を見ればよいか、指で数えさせる。'},
    {top:FM('X が 8 <b>以上</b> になる確率','X ≧ 8'), lit:[8,9,10], call:[8,'「以上」は8も入る'], memo:'8枚か、9枚か、10枚。どれでもよいので3本を合わせる。'},
    {top:FM('X が 8 <b>以上</b> になる確率','X ≧ 8','0.044＋0.010＋0.001 ＝ <span class="res">0.055</span>'), lit:[8,9,10], call:[8,'3本の高さをたす'], memo:'8枚と9枚が同時に起こることはないので、そのままたしてよい（数学A）。'},
    {top:FM('X が 8 <b>より大きい</b> 確率','X ＞ 8','0.010＋0.001 ＝ <span class="res">0.011</span>'), lit:[9,10], off:[8], call:[8,'8は入らない'], memo:'≧ と ＞ のちがい。＝ がついていれば、その数も入る。'},
  ]},
  {name:'「以下」と「間」', no:NO, steps:[
    {top:FM('X が 2 <b>以下</b> になる確率','X ≦ 2'), memo:'今度は左側。どの棒か答えさせてから進む。'},
    {top:FM('X が 2 <b>以下</b> になる確率','X ≦ 2','0.001＋0.010＋0.044 ＝ <span class="res">0.055</span>'), lit:[0,1,2], call:[2,'0・1・2 の3本'], memo:'0枚を忘れやすい。P(X≧8) と同じ値になるのは、グラフが左右対称だから。'},
    {top:FM('X が 4 <b>以上</b> 6 <b>以下</b> になる確率','4 ≦ X ≦ 6'), memo:'不等号が2つ。4から6までの間、と見る。'},
    {top:FM('X が 4 <b>以上</b> 6 <b>以下</b> になる確率','4 ≦ X ≦ 6','0.205＋0.246＋0.205 ＝ <span class="res">0.656</span>'), lit:[4,5,6], call:[5,'まん中の3本で約3分の2'], memo:'この 4〜6 は、No.15 の標準偏差でもう一度出てくる。'},
  ]},
  {name:'プリントに書こう', no:NO, steps:[
    {top:ASK(0), memo:'書く時間をとる。できた人は、隣の人と棒を指して確かめる。'},
    {top:ASK(1), lit:[3], call:[3,'3の棒'], memo:'① 3の棒の、上の数。'},
    {top:ASK(2), lit:[8,9,10], call:[8,'3本をたす'], memo:'② 0.044＋0.010＋0.001＝0.055。'},
    {top:ASK(3), lit:[5], call:[5,'いちばん高い棒'], memo:'③ いちばん出やすい5枚でも、4回に1回くらい。'},
  ]},
]};
