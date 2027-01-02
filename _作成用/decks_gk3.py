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
/* 定義の カード 3枚：忘れて いる 人の ヒント＝小さく・色なし（先生の 指示 12/31）。w の 番で 選んだ カードだけ 残る */
const CARDS = (k, u, f, s) => `<div class="ucards">${DEFS.map(([n,a,b])=>{ const W=r=>`<span class="uw">${ROLE[r]}</span>`;
  return `<div class="ucard ${n===f?'win':'lose'}" data-o="${s.w}">${FN(n)}A ＝ <span class="ufr">${W(a)}<i></i>${W(b)}</span></div>`; }).join('')}</div>`;
/* 式の 分数。c＝1 だけ 辺の 色（今回の ポイント） */
const CF = (f, n, d, c) => { const D=DEFS.find(x=>x[0]===f); return `<span class="ufr n"><span class="uw ${c?`uw-${D[1]} on`:''}">${n}</span><i></i><span class="uw ${c?`uw-${D[2]} on`:''}">${d}</span></span>`; };
const UN = t => `<span class="un">${t}</span>`, UANS = t => `<b class="uans">${t}</b>`;
/* 1問 ＝ 1ページ。s＝{k:わかっている 辺, u:求めたい 辺, w:選ぶ, q:[問いかけ a,b]}、both＝2辺とも わかっている（角度を 求める）、eq＝[[左, 右, 番]…] */
function US(o){
  const s=o.s, on={[o.k]:s.k,[o.u]:s.u}, sv=(n,t,c='')=>{ const v=AT(n); return `<div class="${c}${v.c}"${v.t}>${t}</div>`; };
  const fig=RT(o.deg, o.side, {on, tags:on, q:o.both?'':o.u, lab:o.lab, x:0, y:o.tag?46:34, extra:o.extra, ld:o.ld, tdt:o.tdt, td2:o.td2, fit:o.fit, top:o.top});
  /* 式の 数は 図から 飛んで くる（③-1。o.fly＝[分母の 数, 分子の 文字]） */
  const fg=o.fly?fig.replace(/<text class="gln([^>]*)>([^<]*)</g,(m,a,t)=>{ const i=o.fly.indexOf(t); return i<0?m:`<text data-key="${'ku'[i]}" class="gln${a}>${t}<`; }):fig;
  const rows=o.both ? sv(s.k,`わかっている値は ${CH(o.k)}<span class="${AT(s.u).c}"${AT(s.u).t}> と ${CH(o.u)}</span>`)
    : sv(s.k,`わかっている値は ${CH(o.k)}`)+sv(s.u,`求めたい値は ${CH(o.u)}`);
  const ask=s.q?(v=>`<div class="uask${v.c}"${v.t}>2つとも 入っているのは？</div>`)(AT(...s.q)):'';
  return PG((o.tag?ptag(o.tag):'')+`<div class="uh${o.tag?' p':''}">${o.hd}</div>`,
    fg + `<div class="upan">${rows}<div class="uslot">${ask}${sv(s.w,`${CH(o.k)} と ${CH(o.u)} が 入っている<br><em>${FN(o.f)}</em> を 使う`,'ures')}</div></div>`
    + CARDS(o.k,o.u,o.f,s)
    + `<div class="ueq${o.both?" both":""}">${o.eq.map(r=>`<div class="ur lh" data-s="${r[2]}"><span class="ul">${r[0]}</span><span>＝</span><span class="uv">${r[1]}</span></div>`).join('')}</div>` + (o.more||''));
}
/* 例：プリントの 書きこみ枠を そのまま（先生の 指示 12/31）。座標は プリントの pdf の pt。枠は はじめから 全部 出し、いま 書く 枠だけ 赤い ふち（.now）
   FB([x0,y0,x1,y1], 色, 番, 中身) … 1つの 枠。中身が [左,右] なら E（＝の 左の x）の 左と 右に 分けて 中央に */
const FRM = (cls, ox, oy, k, body) => { const px=v=>(v*k).toFixed(1);
  const R=(r)=>`left:${px(r[0]-ox)}px;top:${px(r[1]-oy)}px;width:${px(r[2]-r[0])}px;height:${px(r[3]-r[1])}px`;
  const FB=(r,c,n,t,E)=>{ const at=`class="lh" data-s="${n}"`, now=`<i class="now gwv" data-wa="${n}" data-wb="${n+1}"></i>`;
    if(E==null) return `<div class="fb ${c}" style="${R(r)}"><span ${at}>${t}</span>${now}</div>`;
    return `<div class="fb ${c}" style="${R(r)}">${now}<span class="ql" style="right:${px(r[2]-E-1)}px"><span ${at}>${t[0]}</span></span><span class="qe" style="left:${px(E-r[0])}px;width:${px(11)}px">＝</span><span class="qr" style="left:${px(E+11-r[0])}px"><span ${at}>${t[1]}</span></span></div>`; };
  const T=(x,y,t,c='')=>`<div class="ft0 ${c}" style="left:${px(x-ox)}px;top:${px(y-oy)}px">${t}</div>`;
  const AR=(x,y)=>`<svg class="fa" style="left:${px(x-ox)}px;top:${px(y-oy)}px" width="${px(20)}" height="${px(14)}" viewBox="0 0 20 14"><path d="M5 0H15V7H20L10 14L0 7H5Z"/></svg>`;
  return `<div class="ufm ${cls}">${body({FB,T,AR,px,k,p:(x,y)=>[(x-ox)*k,(y-oy)*k]})}</div>`; };
/* 図：A(x0,y1) B(x1,y0) C(x1,y1) */
const FTRI = (f, A, B, side, on, o={}) => { const a=f.p(A[0],A[1]), b=f.p(B[0],B[1]); return TRI({P:{A:a,B:b,C:[b[0],a[1]]}, w:430, h:200, x:0, y:0, vd:20, sides:[['A','B',side.sha||'','sha',26],['B','C',side.tat||'','tat',22],['C','A',side.yok||'','yok',26]], angs:[{v:'A',lab:o.lab||'',ld:86}], on}); };
/* 問いかけ → 「斜 と 横 が 入っている」（カードの 左） */
const ASK = (k,u,a,b) => `<div class="uask fq gwv" data-wa="${a}" data-wb="${b}">2つとも 入っているのは？</div><div class="ufit sv" data-s="${b}">${CH(k)} と ${CH(u)} が 入っている</div>`;
/* 計算の 手順の 動き（例 ⑴、先生の 指示 12/31）：**目標が 出る → 次の 番で 操作（矢印が 出て、数字が 動く）**。言葉・矢印・表は 次で 消す。座標は .fmR の 中
   e＝{q:部分点, sg:目標「x を 左に」, sw:入れかえ, mg:目標「10分の が じゃま」, m:両辺×10, c:約分, x:3行目, tg:目標「値が ほしい」, t:表, v:表の 値, pg:目標「10倍したい」, p:小数点, a:答え}
   MV(html, dx, dy, 待ち秒, 色)＝その 場所に (dx,dy) から 飛んで くる */
const MV = (h,dx,dy,w=0,c='') => `<span class="mvi" style="--dx:${dx}px;--dy:${dy}px;--w:${w}s${c?`;--c:${c}`:''}">${h}</span>`;
const W1 = (a,b,html,st,c='') => `<div class="fn3 gwv ${c}" data-wa="${a}" data-wb="${b}" style="${st}">${html}</div>`;
const CXL = (a,b,c='') => `<i class="cxl gwv ${c}" data-wa="${a}" data-wb="${b}"></i>`;                       // 約分の 斜線
const DPT = (a,b) => `<svg class="dmv gwv" data-wa="${a}" data-wb="${b}" viewBox="0 0 30 22"><path d="M2 3 C6 19, 22 19, 27 7" fill="none" stroke="#e07b00" stroke-width="3.5" stroke-linecap="round"/><path d="M29 1 L30 11 L21 7 Z" fill="#e07b00"/></svg><i class="dmp gwv" data-wa="${a}" data-wb="${b}"></i>`;   // 小数点を 右に 1つ
const T3 = (f,d,a,b) => `<div class="t3 gwv" data-wa="${a}" data-wb="${b}"><div class="hd"><span>A</span>${['sin','cos','tan'].map(g=>`<span class="${g===f?'co':''}">${FN(g)}A</span>`).join('')}</div>${[d-1,d,d+1].map(k=>`<div class="${k===d?'ro':''}"><span>${k}°</span>${['sin','cos','tan'].map(g=>`<span class="${g===f?'co':''}${g===f&&k===d?' hit':''}">${VALT(g,k)}</span>`).join('')}</div>`).join('')}</div>`;
const STEPS = (e,f) => W1(e.q,e.q+1,`<b>式を 書いたら 部分点！</b><br>ここからの 計算は 手順が 特殊<br>→ <b>手順を ぼんやり 覚える</b>`,'left:310px;top:-28px','box')
  + W1(e.sg,e.sw+1,`<i class="v">x</i> を 左に おきたい`,'left:392px;top:88px','goal') + W1(e.sw,e.sw+1,`→ <b>左右を そのまま<br>　 入れかえる</b>`,'left:392px;top:152px')
  + `<svg class="gwv gsw3" data-wa="${e.sw}" data-wb="${e.sw+1}" width="380" height="140" viewBox="0 0 380 140"><path class="dr" pathLength="1" d="M92 78 C120 118, 200 104, 252 134" stroke="#e07b00"/><path class="hd" d="M262 141 L247 140 L255 127 Z" style="fill:#e07b00;stroke:none"/><path class="dr" pathLength="1" d="M240 100 C232 124, 196 112, 164 128" stroke="#2a8bd0"/><path class="hd" d="M151 134 L158 120 L168 133 Z" style="fill:#2a8bd0;stroke:none"/></svg>`
  + W1(e.mg,e.c,`「10分の」が じゃま`,'left:462px;top:102px','goal') + W1(e.m,e.c,`→ <b>両辺に × 10</b>`,'left:462px;top:166px')
  + W1(e.m,e.x+1,`10 ×${CXL(e.c,e.x+1)}`,'left:6px;top:137px','x10') + W1(e.m,e.x,'× 10','left:380px;top:137px','x10')
  + W1(e.c,e.x,`左は 約分で 消える<br>右には <b>× 10</b> が 残る`,'left:462px;top:126px')
  + W1(e.tg,e.v+1,`${FN(f)}20° の 値は？`,'left:456px;top:246px','goal') + W1(e.t,e.v+1,`→ <b>三角比の 表</b>`,'left:456px;top:308px') + T3(f,20,e.t,e.v+1)
  + W1(e.pg,e.a+1,`10倍したい`,'left:456px;top:284px','goal') + W1(e.p,e.a+1,`→ <b>小数点を 右に 1つ</b>`,'left:456px;top:348px');
/* 短い 形（例 ⑵、先生の 指示 12/31）：目標は 書かず、1クリック ＝ 式 1行。同じ 動きを その 1クリックの 中で つづけて 見せる。e＝{sh:1, sw, x, v, a} */
const STEPS2 = (e,f) => W1(e.sw,e.sw+1,`<b>左右を 入れかえる</b>`,'left:392px;top:144px') + STEPS({sw:e.sw,q:99,sg:99,mg:99,m:99,c:99,x:99,tg:99,t:99,v:99,pg:99,p:99,a:99},f).match(/<svg class="gwv gsw3"[\s\S]*?<\/svg>/)[0]
  + W1(e.x,e.x+1,`10 ×${CXL(e.x,e.x+1,'late')}`,'left:6px;top:137px','x10') + W1(e.x,e.x+1,'× 10','left:380px;top:137px','x10 out') + W1(e.x,e.x+1,'<b>両辺に × 10</b>','left:462px;top:144px')
  + T3(f,20,e.v,e.v+1) + W1(e.v,e.v+1,`<b>三角比の 表</b>`,'left:456px;top:284px') + W1(e.a,e.a+1,`<b>小数点を 右に 1つ</b>`,'left:456px;top:348px');
/* 辺の 長さの 例（③-1）。s＝{k,u,a（問いかけ）,w,e:[式の 番 5つ]}、sb・ub＝図の 中の 色の 枠 */
const FEX = o => { const s=o.s, u=o.u, on={sha:s.k,[u]:s.u};
  const L=FRM('fmL',62.8,240,1.97,f=>FTRI(f,[78.5,322.6],[210.8,259.7],{},on,{lab:'20°'})
    + `<div class="fb c-sha pr" style="left:${f.px(55.5)}px;top:${f.px(27.3)}px;width:${f.px(22.6)}px;height:${f.px(22.6)}px"><span>${SK6('k','10')}</span></div>` + f.FB(o.ub,'c-'+u,s.u,SK6('u','x'))
    + `<div class="fpn" style="left:0;top:${f.px(137.3)}px;width:${f.px(218)}px;height:${f.px(93)}px"></div>`
    + f.T(74,389,'わかっている値は') + f.FB([152.8,386.3,175.4,408.9],'c-sha',s.k,'斜') + f.T(178,389,'、求めたい値は') + f.FB([247.8,386.3,270.4,408.9],'c-'+u,s.u,ROLE[u])
    + f.AR(143.4,418.8) + f.FB([117.3,437.3,195.8,459.8],'c-bl',s.w,FN(o.f)) + f.T(199,440,'を使う。'));
  const E=363.5, fn=`${FN(o.f)}20°`, h=o.st&&o.st.sh, V=(t,x,y,w,w2,c)=>h?MV(t,x,y,w2,c).replace('mvi','mvi hid'):MV(t,x,y,w,c), e=s.e, g=o.st, D10=g&&g.sh?`<span class="cxw">10${CXL(g.x,g.x+1,'late')}</span>`:g?`<span class="cxw">10<i class="rg gwv" data-wa="${g.mg}" data-wb="${g.m}"></i>${CXL(g.c,g.x+1)}</span>`:'10', pv=o.v.replace(/^0\.(\d)/,(_,a)=>`0.<span class="cxw">${a}${g?DPT(g.p||g.a,g.a+1):DPT(e[3],e[3]+1)}</span>`);
  const Rr=FRM('fmR',293.9,272.6,2.33,f=>(h?f.FB([293.9,272.6,418.9,318],'c-bl bd',e[0],[fn,FRC(FL6('u','x',1.7,FLC[u]),FL6('k','10',.4,FLC.sha))],E)
      : f.FB([293.9,272.6,418.9,318],'c-bl bd',e[0],[fn,`<span class="lh" data-s="${e[0]+1}">${FRC(FL6('u','x',0,FLC[u],e[0]+2),FL6('k','10',0,FLC.sha,e[0]+1))}</span>`],E).replace(`data-wb="${e[0]+1}"`,`data-wb="${g.q}"`) + AR6(e[0]+1,e[0]+2,[['k','S',FLC.sha]]) + AR6(e[0]+2,g.q,[['u','S',FLC[u]]]) + W1(e[0],g.q,`${FN(o.f)} ＝ ${CH('sha')} 分の ${CH(u)}`,'left:310px;top:20px;font-size:28px'))+f.FB([328.9,321.8,453.9,363.3],'c-bl',e[1],g?[MV(FRC('x',D10),117,-110,1.3),MV(fn,-200,-110,.5)]:[FRC('x',D10),fn],E)
    + f.FB([328.9,364.8,483.4,396],'c-bl',e[2],g?[V('x',0,-106,0,1.7),V('10 × ',177,-88,.5,2.3,'#e07b00')+V(fn,-79,-88,0,1.7)]:['x',`10 × ${fn}`],E)+f.FB([356.5,397.3,483.4,428.5],'c-bl',e[3],['',g?V('10 × ',-27,-76,0,1)+V(pv,142,-285,.2,1):`10 × ${pv}`],E)+f.FB([356.5,429.8,452.8,461],'c-an',e[4],['',g?V(o.ans,95,-76,0,1.1):o.ans],E)
    + (h?STEPS2(g,o.f):g?STEPS(g,o.f):''));
  return PG(`<div class="uh">${o.hd}</div>`, ASK('sha',u,s.a,s.w)+CARDS('sha',u,o.f,s)+L+Rr, 'uform'); };
/* 今回の ポイント（表紙の すぐ 次、先生の 指示）：2つの 辺を 見て 三角比を 選ぶ。st＝true なら はじめから 全部 */
const POINT = st => PG('', `<div class="ukey pt"><small>今回の ポイント</small><b>2つの 辺</b> を 見て、どの 三角比か <b>選ぶ</b></div>`
  + RT(33, {}, {fit:[330,215], lab:'A', cls:'rt', x:20, y:200, tags:{sha:0,tat:0,yok:0}, tdt:30, tdy:32, hl:st?[]:[['tat',1,2],['sha',1,2],['yok',2,3],['sha',2,3],['tat',3,4],['yok',3,4]], on:st?{sha:0,tat:0,yok:0}:{}}).replace(/<text class="gvx"[^>]*>.<\/text>/g,'')
  + `<div class="urule">${DEFS.map(([f,a,b],i)=>`<div${st?'':` class="lh" data-s="${i+1}"`}>${CH(a)} と ${CH(b)}<span class="ar">→</span><em>${FN(f)}</em><span class="df">${FN(f)}A ＝ ${CF(f,ROLE[a],ROLE[b],1)}</span></div>`).join('')}</div>`);
/* 問題の 一覧の 図 */
const PFIG = (n, x, deg, side, o={}) => `<div class="upf" style="--x:${x}px"><b>${n}</b>${RT(deg, side, Object.assign({fit:[230,170],x:0,y:20}, o))}</div>`;
'''

D31 = r'''
const KK = GK + '　③-1';
const S = (f,a) => `${FN(f)}${a}°`;
const e1 = FEX({hd:`例 ⑴　${UP('AC')} の 長さ`, u:'yok', f:'cos', ub:[136.4,327.3,158.9,349.9], v:'0.9397', ans:'9.397', st:{q:8,sg:9,sw:10,mg:11,m:12,c:13,x:14,tg:15,t:16,v:17,pg:18,p:19,a:20}, s:{k:1,u:2,a:3,w:4,e:[5,10,14,17,20]}});
const e2 = FEX({hd:`例 ⑵　${UP('BC')} の 長さ`, u:'tat', f:'sin', ub:[215.4,279.3,237.9,301.9], v:'0.3420', ans:'3.42', st:{sh:1,sw:4,x:5,v:6,a:7}, s:{k:1,u:1,a:1,w:2,e:[3,4,5,6,7]}});
const PA = `プリント問題③-1${UP('A')}`, PBH = `プリント問題③-1${UP('B')}`, PCH = `プリント問題③-1${UP('C')}`;
const LEAD = (t, m) => `<div class="uph">◎${t}</div><div class="upl">${m}</div>`;
const pA = PG('', LEAD(PA, '図の 直角三角形 '+UP('ABC')+' に おいて、x, y の 値を 求めよ。')
  + PFIG('⑴', 90, 40, {sha:'10',tat:'y',yok:'x'}, {lab:'40°'}) + PFIG('⑵', 640, 20, {tat:'x',yok:'10'}, {lab:'15°',fit:[300,170]})
  + `<div class="ukey low">まず <b>どの 三角比を 使うか</b> 選ぼう</div>`, 'uprob');
const Q = (o, u, v, n, k, num, ans) => US(Object.assign({tag:PA, s:{k:1,u:1,w:2},
  fly:[k,v], eq:[[S(o.f,n), CF(o.f,FL6('u',v,1.7,FLC[u]),FL6('k',k,.4,FLC[o.k])), 3], [v, `${k} × ${S(o.f,n)}`, 4], ['', `${k} × ${num}`, 5], ['', UANS(ans), 5]], u}, o));
const a1 = Q({hd:'⑴　x の 値', deg:40, lab:'40°', side:{sha:'10',tat:'y',yok:'x'}, k:'sha', f:'cos'}, 'yok', 'x', 40, '10', '0.7660', '7.66');
const a2 = Q({hd:'⑴　y の 値', deg:40, lab:'40°', side:{sha:'10',tat:'y',yok:'x'}, k:'sha', f:'sin'}, 'tat', 'y', 40, '10', '0.6428', '6.428');
const a3 = Q({hd:'⑵　x の 値', deg:20, lab:'15°', side:{tat:'x',yok:'10'}, k:'yok', f:'tan'}, 'tat', 'x', 15, '10', '0.2679', '2.679');
/* 四捨五入（先生の 指示 12/31）：a「小数第◯位は ここ」→ （後ろの 数字は うすく「無視」）→ b 判定・見る 数字だけ 斜線 → c 切り上げなら 矢印で 1つ 上の 位に ＋1 → 答え。
   行＝[番号, 数, 見る 数字の 場所（文字の 番号）, 位, 答え（くり上がった 数字は <u>）, a, b, c] */
const RZ = (t,a) => `<span class="rz" data-o="${a}">${t}<small class="gwv" data-wa="${a}" data-wb="99">無視</small></span>`;
const RD = rows => `<div class="urd">${rows.map(([n,x,k,pl,ans,a,b,c])=>{ const up=+x[k]>=5, dot=x[k-1]==='.', u=dot?k-2:k-1, D=dot?42:30;
  const dg=[...x.slice(0,k+1)].map((ch,i)=> i<k ? (up&&i===u?`<span class="ru" data-o="${c}">${ch}</span>`:ch)
    : `<span class="rd${i===k?' rk':''}"${i===k?` data-o="${a}"`:''}>${ch}<i class="cxl gwv ${a===b?'late':''}" data-wa="${b}" data-wb="99"></i>${i===k?`<span class="rh gwv" data-wa="${a}" data-wb="${c+1}">↑<br>${pl}は ここ</span>`
      + (up?`<svg class="rar gwv" data-wa="${c}" data-wb="99" width="1" height="1"><path class="dr" pathLength="1" d="M0 0 C-2 -26, ${-D+2} -28, ${-D} -8"/><path class="hd" d="M${-D-1} 1 L${-D-8} -11 L${-D+7} -10 Z"/><text x="${-D/2}" y="-27" text-anchor="middle">＋1</text></svg>`:''):''}</span>`).join('') + RZ(x.slice(k+1),a);
  return `<div class="rr"><b class="rn">${n}</b><span class="rx">${dg}</span><span class="rp">${pl}を 四捨五入</span><span class="rj lh" data-s="${b}">${x[k]} は ${up?'5 以上 → <b>切り上げ</b>':'4 以下 → <b>切り捨て</b>'}</span><span class="ra lh${up?' late':''}" data-s="${c}">${ans}</span></div>`; }).join('')}</div>`;
const rd = PG(GHD('四捨五入の しかた'), `<div class="ukey top">その 位の 数字だけ を 見る</div>` + RD([['⑴','123.456',4,'小数第1位','123',1,2,3],['⑵','234.567',4,'小数第1位','23<u>5</u>',4,5,6],['⑶','123.789',5,'小数第2位','123.<u>8</u>',7,8,9]]));
const rb = PG(ptag(PBH), RD([['⑴','6.428',2,'小数第1位','6',1,1,2],['⑵','2.679',3,'小数第2位','2.<u>7</u>',3,3,4]]), 'rb');
/* かけ算の 筆算 12.799 × 4（先生の 手書き 12/31）。先に 40 × 1.2799 ＝ 4 × 12.799 に する。a 式 → a+1 右から 1けたずつ（小さい 数＝くり上がり）→ a+2 小数点より 右の けた数 ③＋⓪＝③ → 小数点 */
const HISSAN = a => { const X=i=>i*30, A=(n,d)=>`data-wa="${n}" data-wb="99" style="--d:${d}s;`, c=(i,y,t)=>`<b style="left:${X(i)}px;top:${y}px">${t}</b>`;
  const at=(i,y,t,n,d,k='')=>`<b class="gwv ${k}" ${A(n,d)}left:${X(i)}px;top:${y}px">${t}</b>`;
  return `<div class="hsn gwv" data-wa="${a}" data-wb="99">` + [...'12799'].map((t,i)=>c(i+1,0,t)).join('') + `<b class="pt" style="left:${X(3)}px;top:0">.</b>` + c(0,52,'×') + c(5,52,'4') + '<i class="ln"></i>'
    + [['6',5,0],['9',4,.6],['1',3,1.2],['1',2,1.8],['5',1,2.4]].map(([t,i,d])=>at(i,122,t,a+1,d)).join('')
    + [['3',4,0],['3',3,.6],['3',2,1.2],['1',1,1.8]].map(([t,i,d])=>at(i,106,t,a+1,d,'ca')).join('')
    + [[3,56,0],[3,178,2]].map(([i,y,d])=>`<i class="br gwv" ${A(a+2,d)}left:${X(i)+3}px;top:${y-10}px"></i>`).join('')
    + [['3',8,.2],['0',60,.8],['3',130,1.6]].map(([t,y,d])=>`<b class="kt gwv" ${A(a+2,d)}top:${y}px">${t}</b>`).join('') + [['＋',38,.8],['∥',97,1.6]].map(([t,y,d])=>`<b class="kp gwv" ${A(a+2,d)}top:${y}px">${t}</b>`).join('')
    + `<b class="pt gwv" ${A(a+2,2.2)}left:${X(3)}px;top:122px">.</b></div>`; };
/* ビル */
const BLD = P => { const x=P.C[0]-30, y=P.B[1], h=P.C[1]-y, n=Math.floor(h/26); let w=''; for(let i=0;i<n;i++) for(let j=0;j<3;j++) w+=`<rect x="${x+8+j*17}" y="${y+9+i*26}" width="10" height="14" fill="#8fb4c8" opacity=".6"/>`; return `<g opacity=".55"><rect x="${x}" y="${y}" width="60" height="${h}" fill="#e3d6b8" stroke="#a89870"/>${w}</g>`; };
const bl = {deg:52, lab:'52°', side:{tat:'？ m',yok:'40 m'}, extra:BLD, ld:54, td2:64};
const pC = PG('', LEAD(PCH, '図の ような ビルを、40 m 離れた 地点 '+UP('A')+' から 見上げたら、<br>見上げる 角度は 52° でした。ビルの 高さ '+UP('BC')+' は 何 m ですか。<br>小数第1位を 四捨五入して 答えなさい。').replace(/ m /g,` ${UP('m')} `)
  + PFIG('', 330, 52, bl.side, {lab:'52°', extra:BLD, fit:[330,260], tdt:80, td2:64}), 'uprob bl');
const c1 = US(Object.assign({tag:PCH, hd:`${UP('BC')} を x ${UP('m')} と する`, k:'yok', u:'tat', f:'tan', s:{k:1,u:1,w:2}, tdt:122, fit:[270,158], top:72,
  fly:['40','x'], eq:[[S('tan',52), CF('tan',FL6('u','x',1.7,FLC.tat),FL6('k','40',.4,FLC.yok)), 3], ['x', `40 × ${S('tan',52)}`, 4], ['', `4<span class="cxw">0${CXL(6,99)}</span> × 1.<span class="cxw">2${DPT(6,99)}</span>799`, 5], ['', '4 × 12.799', 6], ['', `51.${'<span class="rd rk" data-o="10">1<i class="cxl gwv late" data-wa="10" data-wb="99"></i><span class="rh gwv" data-wa="10" data-wb="11">小数第1位は ここ</span></span>'}${RZ('96',10)}<span class="gwv" data-wa="10" data-wb="99">${UN('1 は 切り捨て')}</span>`, 9]],
  more:`<div class="ufin lh" data-s="11">約 <b>51 ${UP('m')}</b></div>`+HISSAN(7)+W1(6,7,'40 の 0 を とって<br>→ <b>小数点を 右に 1つ</b>','','hnt')}, bl, {side:{tat:'x',yok:'40 m'}, td2:52, tdt:92})).replace('class="gln q" ','class="gln q bm" ').replace('class="ueq','class="ueq hq');
/* 説明の あとの「今から やること」（先生の 指示 12/31）：1 プリントの 続き → 2 演習プリント（提出）→ 3 問題集。縦に 同じ 内容が そろう。1クリックで 1つ */
const TODO = rows => `<div class="tdh">今から <b>やること</b></div><div class="tdl">${rows.map(([t,sub,items],i)=>`<div class="tdr lh" data-s="${i+1}"><i>${i+1}</i><div class="tdt">${t}${sub?`<small>${sub}</small>`:''}</div>${items.length?`<div class="tdc">${items.map(([n,m])=>`<div><b>${n}</b><span>${m}</span></div>`).join('')}</div>`:''}</div>`).join('')}</div>`;
const todo = PG('', TODO([
  ['プリントの続き',UP('No.7'),[[`③-1${UP('A')}`,'辺の 長さ'],[`③-1${UP('B')}`,'四捨五入の 練習'],[`③-1${UP('C')}`,'四捨五入を 使う 問題']]],
  ['演習プリント','<em>あとで 提出</em>',[['演習7','辺の 長さ'],['演習8','四捨五入の 練習'],['演習10','四捨五入を 使う 問題']]],
  ['問題集','',[]]]));
DECK = {title:'③-1 三角比の利用', pages:[
  {name:'表紙', html:coverF(KK, '三角比の<span class="mk">利用</span>', '辺の 長さを 求める', 'sin・cos・tan の どれを 使う？'.replace('sin・cos・tan',`${FN('sin')}・${FN('cos')}・${FN('tan')}`), fpol(`${CH('sha')} と ${CH('yok')}`, FN('cos'), '2辺で 決まる'), '使う 三角比を 選ぶ')},
  {name:'今回の ポイント', html:POINT()}, {name:'例 ⑴', html:e1}, {name:'例 ⑵', html:e2}, {name:'今から やること', html:todo},
  {name:'プリント問題③-1A', html:pA}, {name:'③-1A ⑴ x', html:a1}, {name:'③-1A ⑴ y', html:a2}, {name:'③-1A ⑵', html:a3},
  {name:'四捨五入の しかた', html:rd}, {name:'③-1B 答え合わせ', html:rb}, {name:'プリント問題③-1C', html:pC}, {name:'③-1C 答え合わせ', html:c1}
]};
'''

D32 = r'''
const KK = GK + '　③-2';
const FA = f => `${FN(f)}A`;
/* 表は はさむ 2行だけ（先生の 指示 12/31）：v が 間に 入る → 近い ほう。a＝表、b＝間に 入る、c＝近い ほうを 選ぶ。「差」は 書かない。2行の 間は あけない（先生の 指示）：境目を 右から 矢印で 指す */
const PAIR = (f, d, v) => [d-1,d+1].filter(k=>(VALT(f,k)-v)*(VALT(f,d)-v)<0).concat(d).sort((x,y)=>x-y);
const NEAR = (f, d, v, a, b, c) => { const [p,q]=PAIR(f,d,v), R=k=>`<div class="${k===d?'win':''}" data-o="${c}"><span>${k}°</span><span>${VALT(f,k)}</span></div>`;
  return `<div class="unear lh" data-s="${a}"><div class="hd"><span>A</span><span>${FN(f)}A</span></div>${R(p)}<div class="btw"><em class="lh" data-s="${b}">← ${v}<i> は この 間</i></em></div>${R(q)}</div>`; };
const OKR = (f, d, v, s, c='') => { const [p,q]=PAIR(f,d,v); return `<div class="uokr lh ${c}" data-s="${s}">「${p}° から ${q}° の 間」でも よい</div>`; };
const FIN = (d, s) => `<div class="ufin an lh" data-s="${s}">∠${UP('A')} は 約 <b>${d}°</b></div>`;
/* わり算の 筆算 3 ÷ 10（先生の 指示 1/2。プリントの 右下の 欄と 同じ）：a 10 ) 3 と 書く → a+1 3 に 10 は 入らない → 0. と 3.0 → a+2 30 に 10 は 3つ → 3・30・0 */
const HISDIV = a => { const X=[14,40,82,126], b=(i,y,t,n,d=0,k='')=>`<b class="gwv ${k}" data-wa="${n}" data-wb="99" style="--d:${d}s;left:${X[i]}px;top:${y}px">${t}</b>`;
  const pt=(y,d)=>`<b class="gwv pt" data-wa="${a+1}" data-wb="99" style="--d:${d}s;left:119px;top:${y}px">.</b>`, no=(y,n,t)=>`<em class="gwv" data-wa="${n}" data-wb="99" style="top:${y}px">${t}</em>`;
  return `<div class="hdv gwv" data-wa="${a}" data-wb="99"><u>3 ÷ 10 の 筆算</u>`
    + b(0,44,'1',a)+b(1,44,'0',a)+b(2,44,'3',a) + `<svg class="gwv" data-wa="${a}" data-wb="99" width="170" height="150"><path d="M68 43 C80 54 80 76 69 88 M68 43 H160"/></svg>`
    + b(2,2,'0',a+1,.2)+pt(2,.7)+pt(44,1.2)+b(3,44,'0',a+1,1.6)
    + b(3,2,'3',a+2,.2,'hr')+b(2,84,'3',a+2,.9)+b(3,84,'0',a+2,.9)+`<i class="ln gwv" data-wa="${a+2}" data-wb="99" style="--d:1.5s"></i>`+b(3,126,'0',a+2,1.8)
    + no(6,a+1,'3 の 中に 10 は<br><strong>入らない</strong> → 0')+no(84,a+2,'30 の 中に 10 は<br><strong>3つ</strong>')+`</div>`; };
const exS = {k:1,u:2,w:4};
const ex = PG(`<div class="uh">例　∠${UP('A')} の 大きさ</div>`, ASK('tat','yok',3,4) + CARDS('tat','yok','tan',exS)
  + FRM('fmL',62.8,102,1.97,f=>FTRI(f,[92,177.1],[214,120.6],{tat:'3',yok:'10'},{tat:1,yok:2})
    + `<div class="fpn" style="left:0;top:${f.px(109.7)}px;width:${f.px(208)}px;height:${f.px(93)}px"></div>`
    + f.FB([89.3,221.6,179,244.2],'c-bl',2,'縦と横') + f.T(182,224.5,'がわかっている') + f.AR(152.3,253.2) + f.FB([117.3,271.6,195.8,294.2],'c-bl',4,FN('tan')) + f.T(199,274.5,'を使う。'))
  + FRM('fmR b2',293.8,107,1.9,f=>f.FB([293.8,107,418.8,152.3],'c-bl bd',5,[FA('tan'),FRC('3','10')],363.5) + f.FB([356.5,156.1,483.3,187.2],'c-bl',9,['','0.3'],363.5)
    + f.T(398,191,`一番近い ${FN('tan')}の値は・・・`,'sm') + f.FB([346.4,206.9,505.3,238.1],'c-bl',12,[`${FN('tan')}17°`,'0.3057'],415.5) + f.AR(345.8,245.2)
    + f.FB([307.6,266.7,403.9,297.8],'c-an an2',13,'17°') + f.T(312,273.5,`∠<i class="v">A</i>は、約`,'mid'))
  + HISDIV(6) + NEAR('tan',17,0.3,10,11,12).replace('unear','unear nf') + `<div class="uask nr nf gwv" data-wa="11" data-wb="12">0.3 に 近いのは？</div>` + OKR('tan',17,0.3,14,'nf'), 'uform');
const PN = 'プリント問題③-2';
const prob = PG('', `<div class="uph">◎${PN}</div><div class="upl">図の 直角三角形 ${UP('ABC')} に おいて、∠${UP('A')} の 大きさは 約何度か 求めよ。</div>`
  + PFIG('⑴', 30, 24, {tat:'2',yok:'5'}) + PFIG('⑵', 420, 50, {sha:'5',tat:'4'}) + PFIG('⑶', 790, 26, {sha:'10',yok:'9'})
  + `<div class="ukey low">まず <b>どの 三角比を 使うか</b> 選ぼう</div>`, 'uprob p3');
const Q = (n, deg, side, k, u, f, a, b, v, d, o={}) => US({tag:PN, hd:`${n}　∠${UP('A')} の 大きさ`, deg, side, k, u, f, both:true, s:{k:1,u:1,w:2},
  eq:[[FA(f), CF(f,a,b), 3], ['', String(v), 4]], more: HISQ(+a,+b,4) + NEAR(f,d,v,5,6,7) + FIN(d,7) + OKR(f,d,v,8), ...o});
/* 問の 答え合わせ用：1クリックで 全部（上から 順に 出る）。n ÷ d ＝ 0.q、n0 ＝ d × q */
const HISQ = (n, d, a) => { const X=[14,40,82,126], q=n*10/d, b=(i,y,t,s,k='')=>`<b class="gwv ${k}" data-wa="${a}" data-wb="99" style="--d:${s}s;left:${X[i]}px;top:${y}px">${t}</b>`;
  const pt=(y,s)=>`<b class="gwv pt" data-wa="${a}" data-wb="99" style="--d:${s}s;left:119px;top:${y}px">.</b>`;
  return `<div class="hdv hq2 gwv" data-wa="${a}" data-wb="99"><u>${n} ÷ ${d} の 筆算</u>` + [...String(d).padStart(2)].map((c,i)=>c===' '?'':b(i,44,c,0)).join('') + b(2,44,n,0)
    + `<svg width="170" height="150"><path d="M68 43 C80 54 80 76 69 88 M68 43 H160"/></svg>` + b(2,2,'0',.4)+pt(2,.4)+pt(44,.8)+b(3,44,'0',.8)+b(3,2,q,1.3)+b(2,84,n,1.8)+b(3,84,'0',1.8)
    + `<i class="ln gwv" data-wa="${a}" data-wb="99" style="--d:2.1s"></i>`+b(3,126,'0',2.3)+`</div>`; };
DECK = {title:'③-2 角度を求める', pages:[
  {name:'表紙', html:coverF(KK, '<span class="mk">角度</span>を 求める', '2つの 辺 → 角度', `${FN('sin')}・${FN('cos')}・${FN('tan')} の どれを 使う？`, fpol(`${CH('tat')} と ${CH('yok')}`, FN('tan'), '2辺で 決まる'), '使う 三角比を 選ぶ')},
  {name:'今回の ポイント', html:POINT(true)}, {name:'例', html:ex}, {name:PN, html:prob},
  {name:'③-2 ⑴', html:Q('⑴',24,{tat:'2',yok:'5'},'tat','yok','tan','2','5',0.4,22)},
  {name:'③-2 ⑵', html:Q('⑵',50,{sha:'5',tat:'4'},'sha','tat','sin','4','5',0.8,53,{top:84})},
  {name:'③-2 ⑶', html:Q('⑶',26,{sha:'10',yok:'9'},'sha','yok','cos','9','10',0.9,26)}
]};
'''
