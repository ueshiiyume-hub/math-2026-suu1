"""学年末考査まで ③（No.6〜8）：③-1 三角比の利用（辺）・③-2 角度を求める の デッキ（2026-12-31）
**いちばん 大事な こと＝どの 三角比を 使うか 選ぶ**（先生の 指示）：わかっている 辺と 求めたい 辺を 色に する → sin・cos・tan の 定義の カードでも 同じ 字が 色に なる → 2つとも 色の カードを 選ぶ。
この 流れを 全部の 問題で 同じ 場所・同じ 色で（US）。答えは 解答ページ（kaitou_nogk3.py）と 同じ"""

def add(decks):
    decks['3-1_三角比の利用'] = ('③-1 三角比の利用', COMMON + D31 + END)
    decks['3-2_角度を求める'] = ('③-2 角度を求める', COMMON + D32 + END)

# ほかの 部品と 名前が かさならない ように { } の 中で 作り、DECK だけ 外に 出す
END = '\n}\n'
COMMON = r'''
var DECK;
{
/* 直角三角形：角度（図の 傾き）から 形を 作る。side＝{sha,tat,yok}、fit＝[横, 縦] の いちばん 大きい 長さ */
function RT(deg, side, o={}){
  const [mw,mh]=o.fit||[270,190], t=Math.tan(deg*Math.PI/180), b=Math.min(mw, mh/t), h=b*t, y0=(o.top||44)+mh, x0=o.px||46;
  return TRI({cls:'utri '+(o.cls||''), P:{A:[x0,y0],B:[x0+b,y0-h],C:[x0+b,y0]}, w:mw+150, h:mh+130, x:o.x||0, y:o.y||0, td:66, vd:22,
    sides:[['A','B',side.sha,'sha',28,o.q==='sha'?'q':''],['B','C',side.tat,'tat',o.td2||26,o.q==='tat'?'q':''],['C','A',side.yok,'yok',28,o.q==='yok'?'q':'']],
    angs:[{v:'A', lab:o.lab||'', ld:o.ld||(deg<25?88:58)}], on:o.on||{}, tags:o.tags||{}, tdr:{tat:o.tdt||64, yok:o.tdy||66}, hl:o.hl||[], extra:o.extra});
}
const CH = r => `<b class="uc gc-${r}">${ROLE[r]}</b>`;
const DEFS = [['sin','tat','sha'],['cos','yok','sha'],['tan','tat','yok']];
/* 定義の カード 3枚：k・u の 字が その 番で 色に なり、w の 番で 選んだ カードだけ 残る */
const CARDS = (k, u, f, s) => `<div class="ucards">${DEFS.map(([n,a,b])=>{ const W=r=>`<span class="uw uw-${r}"${r===k?` data-o="${s.k}"`:r===u?` data-o="${s.u}"`:''}>${ROLE[r]}</span>`;
  return `<div class="ucard ${n===f?'win':'lose'}" data-o="${s.w}">${FN(n)}A ＝ <span class="ufr">${W(a)}<i></i>${W(b)}</span></div>`; }).join('')}</div>`;
/* 式の 1行目の 分数：カードと 同じ 色で、どの 辺の 数かを 示す */
const CF = (f, n, d) => { const D=DEFS.find(x=>x[0]===f); return `<span class="ufr n"><span class="uw uw-${D[1]} on">${n}</span><i></i><span class="uw uw-${D[2]} on">${d}</span></span>`; };
const UN = t => `<span class="un">${t}</span>`, UANS = t => `<b class="uans">${t}</b>`;
/* 1問 ＝ 1ページ。s＝{k:わかっている 辺, u:求めたい 辺, w:選ぶ, q:[問いかけ a,b]}、both＝2辺とも わかっている（角度を 求める）、eq＝[[左, 右, 番]…] */
function US(o){
  const s=o.s, on={[o.k]:s.k,[o.u]:s.u}, sv=(n,t,c='')=>{ const v=AT(n); return `<div class="${c}${v.c}"${v.t}>${t}</div>`; };
  const fig=RT(o.deg, o.side, {on, tags:on, q:o.both?'':o.u, lab:o.lab, x:0, y:o.tag?46:34, extra:o.extra, ld:o.ld, tdt:o.tdt, td2:o.td2, fit:o.fit, top:o.top});
  const rows=o.both ? sv(s.k,`わかっている値は ${CH(o.k)}<span class="${AT(s.u).c}"${AT(s.u).t}> と ${CH(o.u)}</span>`)
    : sv(s.k,`わかっている値は ${CH(o.k)}`)+sv(s.u,`求めたい値は ${CH(o.u)}`);
  const ask=s.q?(v=>`<div class="uask${v.c}"${v.t}>2つとも 入っているのは？</div>`)(AT(...s.q)):'';
  return PG((o.tag?ptag(o.tag):'')+`<div class="uh${o.tag?' p':''}">${o.hd}</div>`,
    fig + `<div class="upan">${rows}<div class="uslot">${ask}${sv(s.w,`${CH(o.k)} と ${CH(o.u)} が 入っている<br><em>${FN(o.f)}</em> を 使う`,'ures')}</div></div>`
    + CARDS(o.k,o.u,o.f,s)
    + `<div class="ueq${o.both?" both":""}">${o.eq.map(r=>`<div class="ur lh" data-s="${r[2]}"><span class="ul">${r[0]}</span><span>＝</span><span class="uv">${r[1]}</span></div>`).join('')}</div>` + (o.more||''));
}
/* 今回の ポイント（表紙の すぐ 次、先生の 指示）：2つの 辺を 見て 三角比を 選ぶ。st＝true なら はじめから 全部 */
const POINT = st => PG('', `<div class="ukey pt"><small>今回の ポイント</small><b>2つの 辺</b> を 見て、どの 三角比か <b>選ぶ</b></div>`
  + RT(33, {}, {fit:[330,215], lab:'A', cls:'rt', x:20, y:200, tags:{sha:0,tat:0,yok:0}, tdt:30, tdy:32, hl:st?[]:[['tat',1,2],['sha',1,2],['yok',2,3],['sha',2,3],['tat',3,4],['yok',3,4]], on:st?{sha:0,tat:0,yok:0}:{}}).replace(/<text class="gvx"[^>]*>.<\/text>/g,'')
  + `<div class="urule">${DEFS.map(([f,a,b],i)=>`<div${st?'':` class="lh" data-s="${i+1}"`}>${CH(a)} と ${CH(b)}<span class="ar">→</span><em>${FN(f)}</em><span class="df">${FN(f)}A ＝ ${CF(f,ROLE[a],ROLE[b])}</span></div>`).join('')}</div>`);
/* 問題の 一覧の 図 */
const PFIG = (n, x, deg, side, o={}) => `<div class="upf" style="--x:${x}px"><b>${n}</b>${RT(deg, side, Object.assign({fit:[230,170],x:0,y:20}, o))}</div>`;
'''

D31 = r'''
const KK = GK + '　③-1';
const S = (f,a) => `${FN(f)}${a}°`;
const intro = PG(GHD('例'), RT(20.5, {sha:'10'}, {fit:[560,300], lab:'20°', px:70, x:60, y:40, ld:104, cls:'big'})
  + `<div class="uone">角度と <b>1つの 辺</b> から<br>ほかの 辺の 長さを 求める</div>`);
const e1 = US({hd:`例 ⑴　${UP('AC')} の 長さ`, deg:23, lab:'20°', side:{sha:'10',yok:'x'}, k:'sha', u:'yok', f:'cos', s:{k:1,u:2,q:[3,4],w:4},
  eq:[[S('cos',20), CF('cos','x','10'), 5], [FRC('x','10'), S('cos',20)+UN('左右を 入れかえる'), 6], ['x', `10 × ${S('cos',20)}`+UN('両辺を 10倍'), 7], ['', '10 × 0.9397'+UN('三角比の 表から'), 8], ['', UANS('9.397'), 9]]});
const e2 = US({hd:`例 ⑵　${UP('BC')} の 長さ`, deg:23, lab:'20°', side:{sha:'10',tat:'x'}, k:'sha', u:'tat', f:'sin', s:{k:0,u:0,q:[0,1],w:1},
  eq:[[S('sin',20), CF('sin','x','10'), 2], [FRC('x','10'), S('sin',20), 3], ['x', `10 × ${S('sin',20)}`, 3], ['', '10 × 0.3420', 4], ['', UANS('3.42'), 4]]});
const PA = `プリント問題③-1${UP('A')}`, PBH = `プリント問題③-1${UP('B')}`, PCH = `プリント問題③-1${UP('C')}`;
const LEAD = (t, m) => `<div class="uph">◎${t}</div><div class="upl">${m}</div>`;
const pA = PG('', LEAD(PA, '図の 直角三角形 '+UP('ABC')+' に おいて、x, y の 値を 求めよ。')
  + PFIG('⑴', 90, 40, {sha:'10',tat:'y',yok:'x'}, {lab:'40°'}) + PFIG('⑵', 640, 20, {tat:'x',yok:'10'}, {lab:'15°',fit:[300,170]})
  + `<div class="ukey low">まず <b>どの 三角比を 使うか</b> 選ぼう</div>`, 'uprob');
const Q = (o, u, v, n, k, num, ans) => US(Object.assign({tag:PA, s:{k:1,u:1,w:2},
  eq:[[S(o.f,n), CF(o.f,v,k), 3], [v, `${k} × ${S(o.f,n)}`, 4], ['', `${k} × ${num}`, 5], ['', UANS(ans), 5]], u}, o));
const a1 = Q({hd:'⑴　x の 値', deg:40, lab:'40°', side:{sha:'10',tat:'y',yok:'x'}, k:'sha', f:'cos'}, 'yok', 'x', 40, '10', '0.7660', '7.66');
const a2 = Q({hd:'⑴　y の 値', deg:40, lab:'40°', side:{sha:'10',tat:'y',yok:'x'}, k:'sha', f:'sin'}, 'tat', 'y', 40, '10', '0.6428', '6.428');
const a3 = Q({hd:'⑵　x の 値', deg:20, lab:'15°', side:{tat:'x',yok:'10'}, k:'yok', f:'tan'}, 'tat', 'x', 15, '10', '0.2679', '2.679');
/* 四捨五入：[番号, 前, 見る 数字, 後ろ, 位, 答え（くり上がった 数字は <u>）, 見る 番, 答えの 番] */
const RD = rows => `<div class="urd">${rows.map(r=>`<div class="rr"><b class="rn">${r[0]}</b><span class="rx">${r[1]}<span class="rk${r[6]?' ':''}" data-o="${r[6]}">${r[2]}</span>${r[3]}</span><span class="rp">${r[4]}を 四捨五入</span><span class="rj lh" data-s="${r[6]}">${r[2]} は ${+r[2]<5?'4 以下 → <b>切り捨て</b>':'5 以上 → <b>切り上げ</b>'}</span><span class="ra lh" data-s="${r[7]}">${r[5]}</span></div>`).join('')}</div>`;
const rd = PG(GHD('四捨五入の しかた'), `<div class="ukey top">その 位の 数字だけ を 見る</div>` + RD([['⑴','123.','4','56','小数第1位','123',1,2],['⑵','234.','5','67','小数第1位','23<u>5</u>',3,4],['⑶','123.7','8','9','小数第2位','123.<u>8</u>',5,6]]));
const rb = PG(ptag(PBH), RD([['⑴','6.','4','28','小数第1位','6',1,2],['⑵','2.6','7','9','小数第2位','2.<u>7</u>',3,4]]), 'rb');
/* ビル */
const BLD = P => { const x=P.C[0]-30, y=P.B[1], h=P.C[1]-y, n=Math.floor(h/26); let w=''; for(let i=0;i<n;i++) for(let j=0;j<3;j++) w+=`<rect x="${x+8+j*17}" y="${y+9+i*26}" width="10" height="14" fill="#8fb4c8" opacity=".6"/>`; return `<g opacity=".55"><rect x="${x}" y="${y}" width="60" height="${h}" fill="#e3d6b8" stroke="#a89870"/>${w}</g>`; };
const bl = {deg:52, lab:'52°', side:{tat:'？ m',yok:'40 m'}, extra:BLD, ld:54, td2:64};
const pC = PG('', LEAD(PCH, '図の ような ビルを、40 m 離れた 地点 '+UP('A')+' から 見上げたら、<br>見上げる 角度は 52° でした。ビルの 高さ '+UP('BC')+' は 何 m ですか。<br>小数第1位を 四捨五入して 答えなさい。').replace(/ m /g,` ${UP('m')} `)
  + PFIG('', 330, 52, bl.side, {lab:'52°', extra:BLD, fit:[330,260], tdt:80, td2:64}), 'uprob bl');
const c1 = US(Object.assign({tag:PCH, hd:`ビルの 高さ ${UP('BC')}`, k:'yok', u:'tat', f:'tan', s:{k:1,u:1,w:2}, tdt:122, fit:[270,158], top:72,
  eq:[[S('tan',52), CF('tan',UP('BC'),'40'), 3], [UP('BC'), `40 × ${S('tan',52)}`, 4], ['', '40 × 1.2799', 5], ['', `51.<span class="rk on">1</span>96`+UN('1 は 切り捨て'), 5]],
  more:`<div class="ufin lh" data-s="6">約 <b>51 ${UP('m')}</b></div>`}, bl)).replace('class="gln q" ','class="gln q bm" ');
DECK = {title:'③-1 三角比の利用', pages:[
  {name:'表紙', html:coverF(KK, '三角比の<span class="mk">利用</span>', '辺の 長さを 求める', 'sin・cos・tan の どれを 使う？'.replace('sin・cos・tan',`${FN('sin')}・${FN('cos')}・${FN('tan')}`), fpol(`${CH('sha')} と ${CH('yok')}`, FN('cos'), '2辺で 決まる'), '使う 三角比を 選ぶ')},
  {name:'今回の ポイント', html:POINT()}, {name:'例', html:intro}, {name:'例 ⑴', html:e1}, {name:'例 ⑵', html:e2},
  {name:'プリント問題③-1A', html:pA}, {name:'③-1A ⑴ x', html:a1}, {name:'③-1A ⑴ y', html:a2}, {name:'③-1A ⑵', html:a3},
  {name:'四捨五入の しかた', html:rd}, {name:'③-1B 答え合わせ', html:rb}, {name:'プリント問題③-1C', html:pC}, {name:'③-1C 答え合わせ', html:c1}
]};
'''

D32 = r'''
const KK = GK + '　③-2';
const FA = f => `${FN(f)}A`;
/* 表の 近い 3行と「差」。a＝出る 番、b＝差、c＝選ぶ */
const NEAR = (f, d, v, a, b, c) => `<div class="unear lh" data-s="${a}"><div class="hd"><span>A</span><span>${FN(f)}A</span><span class="sv" data-s="${b}">${v} との 差</span></div>${[d-1,d,d+1].map(k=>`<div class="${k===d?'win':'lose'}" data-o="${c}"><span>${k}°</span><span>${VALT(f,k)}</span><span class="sv" data-s="${b}">${Math.abs(VALT(f,k)-v).toFixed(4)}</span></div>`).join('')}</div>`;
const FIN = (d, s) => `<div class="ufin an lh" data-s="${s}">∠${UP('A')} は 約 <b>${d}°</b></div>`;
const ex = US({hd:`例　∠${UP('A')} の 大きさ`, deg:24, side:{tat:'3',yok:'10'}, k:'tat', u:'yok', f:'tan', both:true, s:{k:1,u:2,q:[3,4],w:4},
  eq:[[FA('tan'), CF('tan','3','10'), 5], ['', '0.3', 6]],
  more: NEAR('tan',17,0.3,7,8,9) + `<div class="uask nr gwv" data-wa="7" data-wb="9">0.3 に 一番 近いのは？</div>` + FIN(17,9)});
const PN = 'プリント問題③-2';
const prob = PG('', `<div class="uph">◎${PN}</div><div class="upl">図の 直角三角形 ${UP('ABC')} に おいて、∠${UP('A')} の 大きさは 約何度か 求めよ。</div>`
  + PFIG('⑴', 30, 24, {tat:'2',yok:'5'}) + PFIG('⑵', 420, 50, {sha:'5',tat:'4'}) + PFIG('⑶', 790, 26, {sha:'10',yok:'9'})
  + `<div class="ukey low">まず <b>どの 三角比を 使うか</b> 選ぼう</div>`, 'uprob p3');
const Q = (n, deg, side, k, u, f, a, b, v, d) => US({tag:PN, hd:`${n}　∠${UP('A')} の 大きさ`, deg, side, k, u, f, both:true, s:{k:1,u:1,w:2},
  eq:[[FA(f), CF(f,a,b), 3], ['', String(v), 3]], more: NEAR(f,d,v,4,4,5) + FIN(d,5)});
DECK = {title:'③-2 角度を求める', pages:[
  {name:'表紙', html:coverF(KK, '<span class="mk">角度</span>を 求める', '2つの 辺 → 角度', `${FN('sin')}・${FN('cos')}・${FN('tan')} の どれを 使う？`, fpol(`${CH('tat')} と ${CH('yok')}`, FN('tan'), '2辺で 決まる'), '使う 三角比を 選ぶ')},
  {name:'今回の ポイント', html:POINT(true)}, {name:'例', html:ex}, {name:PN, html:prob},
  {name:'③-2 ⑴', html:Q('⑴',24,{tat:'2',yok:'5'},'tat','yok','tan','2','5',0.4,22)},
  {name:'③-2 ⑵', html:Q('⑵',50,{sha:'5',tat:'4'},'sha','tat','sin','4','5',0.8,53)},
  {name:'③-2 ⑶', html:Q('⑶',26,{sha:'10',yok:'9'},'sha','yok','cos','9','10',0.9,26)}
]};
'''
