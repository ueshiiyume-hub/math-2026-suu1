"""学年末考査まで ⑥（No.16〜21）：正弦定理と余弦定理 の デッキ（2027-01-01〜）
いちばん 大事な こと：公式は 文字では なく 図で 覚える（どの 角・どの 辺を 使うか 図で 選ぶ）。計算中も 左の 図は 消さない。
GEO6＝⑥ の 共通の 部品（三角形 T6・★・はさむ 2辺の 帯 HUG6・丸 BL6・途中式の 枠 RW6・手順の 矢印 NT6・約分 KS6・縦の 長さの めやす UN6）。
座標は 非公開の make_seigen.py（T3・hug・steps）と 同じ pt × 倍率 k。答えは 解答ページ（kaitou_nogk6.py）と 同じ"""
from decks_gk3 import COMMON, END

def add(decks):
    decks['6-1_三角形の面積'] = ('⑥-1 三角形の面積', COMMON + GEO6 + D61 + END)
    decks['6-2_正弦定理'] = ('⑥-2 正弦定理', COMMON + GEO6 + SIN6 + D62 + END)
    decks['6-3_正弦定理_外接円'] = ('⑥-3 正弦定理（外接円の半径）', COMMON + GEO6 + SIN6 + D63 + END)
    decks['6-4_余弦定理_辺'] = ('⑥-4 余弦定理（辺を求める）', COMMON + GEO6 + SIN6 + COS6 + D64 + END)
    decks['6-5_余弦定理_角'] = ('⑥-5 余弦定理（角を求める）', COMMON + GEO6 + SIN6 + COS6 + D65 + END)
    decks['6-6_使い分け'] = ('⑥-6 正弦定理と余弦定理の使い分け', COMMON + GEO6 + SIN6 + COS6 + D66 + END)

GEO6 = r'''
const V = t => `<i class="v">${t}</i>`, FV = (f,a) => `<span class="ftn">${FN(f)}&thinsp;${/^[A-C]$/.test(a)?V(a):a}</span>`, R2 = SQ('2'), R3 = SQ('3');
const N4 = (a,b,t,x,y,c='') => W1(a,b,t,`left:${x}px;top:${y}px`,'n4 '+c), B4 = (a,b,t,x,y,c='') => W1(a,b,t,`left:${x}px;top:${y}px`,'n4 box '+c);
/* 三角形：names＝左下・右下・上、x・y＝左下、base＝底辺、l・r＝左下・右下の 角（度）、k＝倍率 */
const T6 = (names,x,y,base,l,r,k=1) => { const D=Math.PI/180, h=base/(1/Math.tan(l*D)+1/Math.tan(r*D)), P={[names[0]]:[x*k,y*k],[names[1]]:[(x+base)*k,y*k],[names[2]]:[(x+h/Math.tan(l*D))*k,(y-h)*k]};
  const G=['A','B','C'].reduce((s,n)=>[s[0]+P[n][0]/3,s[1]+P[n][1]/3],[0,0]), ot=n=>['A','B','C'].filter(m=>m!==n);
  const side=(n,d=0)=>{ const [p,q]=ot(n.toUpperCase()).map(m=>P[m]), m=[(p[0]+q[0])/2,(p[1]+q[1])/2], u=_U(_V(p,q)); let v=[u[1],-u[0]]; if(v[0]*(m[0]-G[0])+v[1]*(m[1]-G[1])<0) v=[-v[0],-v[1]]; return [m[0]+v[0]*d*k,m[1]+v[1]*d*k]; };
  const bis=n=>{ const [u,v]=ot(n).map(m=>_U(_V(P[n],P[m]))); return _U([u[0]+v[0],u[1]+v[1]]); }, at=(n,d)=>{ const b=bis(n); return [P[n][0]+b[0]*d*k,P[n][1]+b[1]*d*k]; };
  return {P,G,ot,side,at,k}; };
const PT6 = t => ['A','B','C'].map(n=>_p(t.P[n])).join(' ');
/* 角の 扇形・★・はさむ 2辺を つなぐ 太い 帯・頂点の 名前 */
const WD6 = (t,n,r,at=AT(0),cls='') => { const v=t.P[n], [a,b]=t.ot(n).map(m=>_U(_V(v,t.P[m]))), R=r*t.k, sw=a[0]*b[1]-a[1]*b[0]>0?1:0; return `<path class="w6 ${cls}${at.c}"${at.t} d="M${_p(v)}L${_p([v[0]+a[0]*R,v[1]+a[1]*R])}A${R} ${R} 0 0 ${sw} ${_p([v[0]+b[0]*R,v[1]+b[1]*R])}Z"/>`; };
const ST6 = (t,n,d,z,at=AT(0)) => { const [x,y]=t.at(n,d), R=z*t.k/2; return `<g class="s6${at.c}"${at.t}><polygon points="${[...Array(10)].map((_,i)=>{ const a=-Math.PI/2+i*Math.PI/5, q=i%2?R*.42:R; return _p([x+q*Math.cos(a),y+q*Math.sin(a)]); }).join(' ')}"/><text x="${x}" y="${y+1}" style="font-size:${(z*t.k*.4).toFixed(0)}px">${n}</text></g>`; };
/* 帯は 式に 書く 順に 引く：f＝先に 引く 辺（なければ 公式の 順 bc・ca・ab） */
const HUG6 = (t,n,at=AT(0),lw=8,u=.62,out=9,f={A:'b',B:'c',C:'a'}[n]) => { const o=out*t.k, [x,y]=t.P[n], v=[t.ot(n).find(m=>m!==f.toUpperCase()),f.toUpperCase()].map(m=>{ const [dx,dy]=_V(t.P[n],t.P[m]), L=Math.hypot(dx,dy); let w=[dy/L,-dx/L]; if(w[0]*(t.G[0]-x)+w[1]*(t.G[1]-y)>0) w=[-w[0],-w[1]]; return [[x+dx*u+w[0]*o,y+dy*u+w[1]*o],[x+dx*.1+w[0]*o,y+dy*.1+w[1]*o]]; });
  const b=t.at(n,-20), md=p=>[(p[0]+b[0])/2,(p[1]+b[1])/2]; return `<path class="h6${at.c}"${at.t} pathLength="1" style="stroke-width:${lw*t.k}px" d="M${_p(v[0][0])}L${_p(v[0][1])}C${_p(md(v[0][1]))} ${_p(md(v[1][1]))} ${_p(v[1][1])}L${_p(v[1][0])}"/>`; };
const VN6 = (t,d=10) => ['A','B','C'].map(n=>{ const u=_U(_V(t.G,t.P[n])); return `<text class="n6" x="${(t.P[n][0]+u[0]*d*t.k).toFixed(1)}" y="${(t.P[n][1]+u[1]*d*t.k).toFixed(1)}">${n}</text>`; }).join('');
/* 辺の 丸（文字・数）：lit＝[[a,b],…] の 間 だけ 濃い 色 */
const BL6 = (p,html,o={}) => { const at=AT(o.s||0), r=o.r||30; return `<div class="b6 ${o.c||''}${at.c}"${at.t} style="left:${(p[0]-r).toFixed(1)}px;top:${(p[1]-r).toFixed(1)}px;width:${2*r}px;height:${2*r}px"><span>${html}</span>${(o.lit||[]).map(([a,b])=>`<em class="gwv" data-wa="${a}" data-wb="${b}">${html}</em>`).join('')}</div>`; };
const AG6 = (p,html,c='',at=AT(0)) => `<div class="a6 ${c}${at.c}"${at.t} style="left:${p[0].toFixed(1)}px;top:${p[1].toFixed(1)}px">${html}</div>`;
const FG6 = (x,y,w,h,svg,html) => `<div class="f6" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px"><svg width="${w}" height="${h}" viewBox="0 0 ${w} ${h}">${svg}</svg>${html}</div>`;
/* 途中式の 枠：c＝w（立式・線つき）・''・a（答え）。中身は その 番で、その 番の 間 だけ 赤い ふち */
const RW6 = (x,y,w,h,c,s,html,e) => `<div class="r6 ${c}" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px"><span class="lh" data-s="${s}">${html}</span><i class="now gwv" data-wa="${s}" data-wb="${e||s+1}"></i></div>`;
/* 手順の 矢印（プリントの 紫）：x1,y1 → 右へ → x2,y2 */
const NT6 = (x1,y1,x2,y2,html,s) => { const X=Math.max(x1,x2)+26; return `<svg class="t6 sv" data-s="${s}" style="left:0;top:0" width="1184" height="560" viewBox="0 0 1184 560"><path d="M${x1+6} ${y1}H${X}V${y2}H${x2+14}"/><path class="hd" d="M${x2+5} ${y2}l15 -7v14Z"/></svg><div class="tt6 sv" data-s="${s}" style="left:${X+12}px;top:${(y1+y2)/2}px">${html}</div>`; };
/* 式の 中の 数：その 番だけ 図と 同じ 色で 光る */
const TK6 = (c,html,a,b) => `<b class="tk6">${html}<em class="${c} gwv" data-wa="${a}" data-wb="${b}">${html}</em></b>`;
/* 約分：古い 数に 斜線、新しい 数を 上（u）か 下（d）に 小さく。c＝色の 組 1・2。new の 中に もう一度 KS6 を 入れると 2回 約分 */
const KS6 = (old,nw,s,ud,c=1) => `<b class="ks6 ${ud} k${c}">${old}<i class="lh" data-s="${s}"></i><u class="lh" data-s="${s}">${nw}</u></b>`;
const X6 = '<span class="x6">×</span>', F1 = a => FRC(a,'1');
/* ⑤-4 の 思い出し：単位円の 縦の 長さ → sin の 値 */
const UN6 = (d,word,val,a,b,x,y) => { const R=92, cx=112, cy=112, t=d*Math.PI/180, PX=cx+R*Math.cos(t), PY=cy-R*Math.sin(t); return `<div class="u6 gwv" data-wa="${a}" data-wb="${b}" style="left:${x}px;top:${y}px"><svg width="224" height="126" viewBox="0 0 224 126"><path class="c" d="M${cx-R} ${cy}A${R} ${R} 0 0 1 ${cx+R} ${cy}"/><path class="x" d="M6 ${cy}H218"/><path class="v" d="M${PX} ${cy}V${PY}"/><path class="ur" d="M${cx} ${cy}L${PX} ${PY}"/></svg><div><small>⑤-4 の 表</small><span>縦が <b>${word}</b></span><span>${FV('sin',d+'°')} ＝ <b class="g">${val}</b></span></div></div>`; };
const TODO = rows => `<div class="tdh">今から <b>やること</b></div><div class="tdl">${rows.map(([t,sub,items],i)=>`<div class="tdr lh" data-s="${i+1}"><i>${i+1}</i><div class="tdt">${t}${sub?`<small>${sub}</small>`:''}</div>${items.length?`<div class="tdc n${items.length}">${items.map(([n,m])=>`<div><b>${n}</b><span>${m}</span></div>`).join('')}</div>`:''}</div>`).join('')}</div>`;
'''

D61 = r'''
const KK = GK + '　⑥-1', S = V('S'), HF = FRC('1','2');
/* 公式：b・c・A を 図と 同じ 色で */
const FM = (p,q,n) => `${S} ＝ ${HF}<b class="c-e">${V(p)}${V(q)}</b> <b class="c-g">${FV('sin',n)}</b>`;
/* ことばの 公式：½ × 辺 × 辺 × sin（先生の 言い方）。辺は 図と 同じ 濃い 緑の 丸。a＝その 番から 辺・辺・sin を 1つずつ 光らせる（それ以外は うすい 丸） */
const pw=(c,t,a)=>a==null?`<b class="pw ${c} on">${t}</b>`:`<b class="pw ${c}">${t}<em class="gwv" data-wa="${a}" data-wb="${a+1}">${t}</em></b>`, RULE6 = a => `${S} ＝ ${HF}${X6}${pw('e','辺',a)}${X6}${pw('e','辺',a==null?a:a+1)}${X6}${pw('g',FN('sin'),a==null?a:a+2)}`;
/* なぜ sin：高さを sin で 表す（数で：b＝10・c＝12・A＝40°。文字だと わかりにくい）ところ まで（面積の 式までは 行かない）。③-1 例⑵（斜辺 10・20°）の 思い出しと 上下に そろえて 見くらべる。先生の 指示 */
const ROW6 = (t,h,sn) => `<span class="c1 k-h">${t}</span><span class="c2">＝</span><span class="c3 k-s">${h}</span><span class="c4">×</span><span class="c5">${sn}</span>`;
const WHY = (()=>{ const t=T6('ABC',50,330,440,40,56), {A,B,C}=t.P, H=[C[0],A[1]];
  const svg=`<polygon class="e6 pk" points="${PT6(t)}"/><path class="q6 sv" data-s="2" d="M${_p(A)}L${_p(H)}L${_p(C)}Z"/><path class="o6 sv" data-s="1" d="M${_p(A)}L${_p(B)}"/><path class="d6 sv" data-s="1" d="M${_p(C)}L${_p(H)}"/><path class="sq6 sv" data-s="1" d="M${H[0]+18} ${H[1]}v-18h-18"/><path class="ha6 sv" data-s="2" d="M${_p(A)}L${_p(C)}"/>${WD6(t,'A',46)}${VN6(t,24)}`;
  const l=(x,y,h,c,s)=>AG6([x,y],h,c,AT(s)), mAC=t.side('b',28);
  return PG(`<div class="uh">三角形の <b class="x9">高さ</b>を ${FN('sin')} で 表せる</div>`, FG6(20,110,560,400,svg, l((A[0]+B[0])/2,H[1]+30,'12','big',0)+l(mAC[0],mAC[1],'10','big',0)+l(t.at('A',78)[0],t.at('A',78)[1]+4,'40°','g',0)
      + `<div class="a6 tag gwv" data-wa="1" data-wb="3" style="left:${H[0]+48}px;top:${(C[1]+H[1])/2}px">高さ<b>？</b></div>` + l(H[0]+92,(C[1]+H[1])/2,`10 × ${FV('sin','40°')}`,'tag hi',3))
    + `<div class="y6"><div><span>面積 ＝ ${HF} × <b class="k-o">底辺</b> × <b class="k-h">高さ</b></span></div></div>`
    + `<div class="mm6 lh" data-s="2"><h5>思い出そう　③-1 例 ⑵<small>斜辺が 10 の とき</small></h5><svg width="200" height="112" viewBox="0 0 200 112"><path class="q6" d="M12 92L172 92L172 22Z"/><path class="w6" d="M12 92H58A46 46 0 0 0 54.1 73.6Z"/><path class="e6" d="M12 92L172 92L172 22Z"/><path class="ha6" d="M12 92L172 22"/><path class="d6" d="M172 92V22"/></svg><span class="n" style="left:70px;top:56px"><b class="k-s">10</b></span><span class="n" style="left:66px;top:125px"><i>20°</i></span><div class="m">${ROW6('縦','10',FV('sin','20°'))}</div></div>`
    + `<div class="mr6 lh" data-s="3">${ROW6('高さ','10',FV('sin','40°'))}</div>`
    + N4(0,1,'小学校からの 公式',640,234) + B4(1,2,'高さが <b>わからない</b>！',640,234,'l'), 'uq6'); })();
/* 今回の ポイント：プリントの 上の 枠（図 ＋ 公式の カード） */
const K1 = 2.35, PO = (()=>{ const t=T6('ABC',52,97,134,36,55,K1);
  const svg=`<polygon class="e6 pk" points="${PT6(t)}"/>${HUG6(t,'A',AT(2))}${WD6(t,'A',26,AT(1))}<polygon class="e6" points="${PT6(t)}"/>${ST6(t,'A',46,25,AT(1))}${VN6(t)}`;
  return PG(`<div class="ukey pt">面積の 公式は <b>図</b> で 覚える</div>`, FG6(20,120,500,310,svg, BL6(t.side('b',17),V('b'),{lit:[[2,99]]})+BL6(t.side('c',17),V('c'),{lit:[[2,99]]}))
    + `<div class="fc6" style="left:560px;top:166px;width:570px;height:190px"><h4>三角形の面積の公式（三角比${UP('Ver.')}）</h4><div class="lh" data-s="4">${S} ＝ ${HF} <b class="m-e">${V('b')}</b> <b class="m-e">${V('c')}</b> <b class="m-g">${FV('sin','A')}</b></div></div><div class="wr6 lh" data-s="3">${RULE6()}</div>`
    + `<div class="st6"><div class="lh" data-s="1"><i>1</i><b class="c-g">角</b> に 着目 <em>★</em></div><div class="lh" data-s="2"><i>2</i>その角を <b class="c-e">はさむ 2辺</b></div></div>`, 'uq6'); })();
/* 文字では なく 図で 覚える（公式が 3つに 見えない ように、3つを 見せる 前に。先生の 指示） */
const MEM = (()=>{ const t=T6('ABC',46,118,150,42,58,2.5), bl=(s)=>BL6(t.side(s,17),'<small>辺</small>',{r:32,lit:[[2,99]]});
  const svg=`<polygon class="e6 pk" points="${PT6(t)}"/>${HUG6(t,'A',AT(2))}${WD6(t,'A',24,AT(2))}<polygon class="e6" points="${PT6(t)}"/>${ST6(t,'A',42,24,AT(2)).replace(/>A<\/text>/,'></text>')}`;
  return PG(`<div class="uh">この 公式、どう 覚える？</div>`, FG6(20,120,560,400,svg, bl('b')+bl('c'))
    + `<div class="me6"><div class="ng"><h5>アルファベットで 覚える<b class="lh" data-s="1">✕</b></h5><div class="m">${FM('b','c','A')}</div><p class="lh" data-s="1">角が 変わると 文字も 変わる → 公式が <b>3つ</b>に…</p></div>`
    + `<div class="ok lh" data-s="2"><h5>図で 覚える<b>◎</b></h5><div class="m">${RULE6()}</div><p><b class="c-g">★</b> を <b class="c-e">はさむ 2辺</b></p></div></div>`
    + B4(3,99,'どの 角でも、覚えるのは <b>これ 1つ</b>！',600,498,'l'), 'uq6'); })();
/* 角を 変えても 同じ */
const CH6 = (()=>{ const t=T6('ABC',46,118,150,42,58,2.5), on={A:[0,1],B:[2,3],C:[4,99]}, sh={A:[0,1],B:[1,3],C:[3,99]}, sd={A:['b','c'],B:['c','a'],C:['a','b']}, W=n=>AT(...sh[n]);
  const svg=`<polygon class="e6 pk" points="${PT6(t)}"/>${['A','B','C'].map(n=>HUG6(t,n,AT(...on[n]))+WD6(t,n,24,W(n))).join('')}<polygon class="e6" points="${PT6(t)}"/>${['A','B','C'].map(n=>ST6(t,n,n==='C'?36:42,24,W(n))).join('')}${VN6(t)}`;
  const lit=s=>['A','B','C'].filter(n=>sd[n].includes(s)).map(n=>on[n]);
  return PG(`<div class="uh">角が 変わっても、図は 同じ。<b class="x9">はさむ 2辺</b> は どれ？</div>`, FG6(20,120,560,400,svg, ['a','b','c'].map(s=>BL6(t.side(s,17),V(s),{r:32,lit:lit(s)})).join(''))
    + `<div class="ru6"><small>覚えるのは これ 1つ</small>${RULE6()}</div><div class="ch6">${[['A',0,0],['B',1,2],['C',3,4]].map(([n,a,b])=>`<div class="${a?'lh':''}"${a?` data-s="${a}"`:''}><span class="k">${V(n)} に 着目</span><span class="m">${b?`<span class="lh" data-s="${b}">${FM(...sd[n],n)}</span>`:`<span>${FM(...sd[n],n)}</span>`}</span></div>`).join('')}</div>`
    + B4(5,99,'向かいの 辺は <b>使わない</b>！',600,500,'l'), 'uq6'); })();
/* 立式を 1つずつ：[色, 数] を a 番から 順に 書き、その 番だけ 光る（図の 丸と 同じ 番に） */
const IN6 = (L,a) => L.map(([c,t],i)=>`<span class="lh" data-s="${a+i}">${X6}${TK6(c,t,a+i,a+i+1)}</span>`).join('');
/* 例：プリント No.16 の 枠（pt × K2）。図は 最後まで 消さない */
const K2 = 2.3, EX = (()=>{ const t=T6('ABC',26,96,104,34,49,K2), k=v=>v*K2, r=(x,y,w,h,...a)=>RW6(k(x),k(y),k(w),k(h),...a), eq=y=>`<span class="eq6" style="left:${k(187)}px;top:${k(y)}px">＝</span>`;
  const svg=`<polygon class="e6 gr" points="${PT6(t)}"/>${HUG6(t,'A',AT(4,8),6,.62,8)}${WD6(t,'A',17)}<polygon class="e6" points="${PT6(t)}"/>${VN6(t,9)}`;
  const fig=FG6(0,0,345,322,svg, BL6(t.side('b',15),'6',{r:27,lit:[[5,6]]})+BL6(t.side('c',15),'8',{r:27,lit:[[6,7]]})+AG6(t.at('A',36),'30°','g')+[[3,4],[7,10]].map(([a,b])=>`<div class="a6 g on gwv" data-wa="${a}" data-wb="${b}" style="left:${t.at('A',36)[0]}px;top:${t.at('A',36)[1]}px">30°</div>`).join(''));
  return PG(`<div class="uh h5"><span class="ex5">例</span>　${V('b')} ＝ 6，${V('c')} ＝ 8，${V('A')} ＝ 30° である △${V('ABC')} の 面積 ${S}</div>`, `<div class="p6" style="left:24px;top:84px">${fig}`
    + `<div class="hd6" style="left:${k(148)}px;top:-6px">三角形の面積の公式より</div>` + r(148,17,30,42.5,'w',1,S) + eq(38.2) + eq(83) + eq(122)
    + r(196,17,140,42.5,'w',4,`${HF}${IN6([['e','6'],['e','8'],['g',FV('sin','30°')]],5)}`,8)
    + r(196,61.7,140,42.5,'',9,`${FRC('1',KS6('2','1',10,'d'))}${X6}${F1(KS6('6','3',10,'u'))}${X6}${F1(KS6('8','4',11,'u',2))}${X6}${FRC('1',KS6('2','1',11,'d',2))}`,12)
    + r(196,106.5,80,31,'a',12,'12')
    + NT6(k(336),k(42),k(336),k(79),`${FV('sin','30°')} を 数字にする`,8) + NT6(k(336),k(87),k(276),k(122),'かけ算をする',10) + '</div>'
    + N4(1,2,`まず、${S} <b>＝</b> と 書く`,60,470,'l') + B4(2,3,'<b>どの 角</b> に 着目する？',60,470,'xl') + N4(3,4,`${V('A')} ＝ 30° に 着目 <b>★</b>`,60,470,'l') + N4(4,8,RULE6(5),60,470,'l ru')
    + UN6(30,'短い',HF,8,10,60,452) + N4(9,10,'整数は <b>1分の</b> に する',640,470,'l') + N4(10,12,'上と 下で <b>約分</b>',640,470,'l') + N4(12,13,'3 × 4 ＝ <b>12</b>',640,470,'l'), 'uq6'); })();
/* 問：1問 1ページ。n＝着目する 角、lab＝辺の 数、rows＝[立式, 分数, 答え]、c＝約分の 最後の 番 */
const Q6 = o => { const t=o.t, svg=`<polygon class="e6 gr" points="${PT6(t)}"/>${HUG6(t,o.n,AT(2,6),6,.62,8,Object.keys(o.lab)[0])}${WD6(t,o.n,o.wr||16)}<polygon class="e6" points="${PT6(t)}"/>${VN6(t,9)}`, ag=t.at(o.n,o.ad);
  const sin=FV('sin',o.v), [p,q]=Object.entries(o.lab), e=o.c+1;
  return PG(ptag('プリント問題⑥-1'+UP('A'))+`<div class="uh p">${o.q}　△${V('ABC')} の 面積 ${S}</div>`, FG6(14,110,480,330,svg, [p,q].map(([s,v],i)=>BL6(t.side(s,15),v,{r:36,lit:[[3+i,4+i]]})).join('')+AG6(ag,o.v,'g')+[[1,2],[5,7]].map(([a,b])=>`<div class="a6 g on gwv" data-wa="${a}" data-wb="${b}" style="left:${ag[0]}px;top:${ag[1]}px">${o.v}</div>`).join(''))
    + `<div class="p6 q" style="left:510px;top:112px">${RW6(0,0,70,106,'w',1,S)}${[53,165,266].map(y=>`<span class="eq6" style="left:92px;top:${y}px">＝</span>`).join('')}`
    + RW6(114,0,430,106,'w',2,`${HF}${IN6([['e',p[1]],['e',q[1]],['g',sin]],3)}`,6) + RW6(114,112,430,106,'',6,o.r2,e) + RW6(114,224,220,84,'a',e,o.ans) + '</div>'
    + B4(0,1,'<b>どの 角</b> に 着目する？',60,470,'xl') + N4(1,2,`${V(o.n)} ＝ ${o.v} に 着目 <b>★</b>`,60,470,'l') + N4(2,6,RULE6(3),60,470,'l ru')
    + UN6(+o.v.replace('°',''),o.word,o.val,6,7,60,452) + N4(7,e,'上と 下で <b>約分</b>',624,470,'l') + (o.last?N4(e,e+1,o.last,624,470,'l'):''), 'uq6'); };
const q1 = Q6({q:'⑴',n:'B',v:'45°',t:T6('CAB',18,106,112,33.7,101.3,2.9),ad:31,wr:18,lab:{a:'5',c:'2'+R2},word:'中くらい',val:FRC('1',R2),c:8,
  r2:`${FRC('1',KS6('2','1',7,'d'))}${X6}${F1('5')}${X6}${F1(KS6('2','1',7,'u')+'&thinsp;'+KS6(R2,'1',8,'u',2))}${X6}${FRC('1',KS6(R2,'1',8,'d',2))}`,ans:'5'});
const q2 = Q6({q:'⑵',n:'C',v:'120°',t:T6('BCA',22,92,104,25.285,120,2.8),ad:25,wr:13,lab:{a:'4',b:'3'},word:'長い',val:FRC(R3,'2'),c:8,
  r2:`${FRC('1',KS6('2','1',7,'d'))}${X6}${F1(KS6('4',KS6('2','1',8,'u',2),7,'u'))}${X6}${F1('3')}${X6}${FRC(R3,KS6('2','1',8,'d',2))}`,ans:'3'+R3,last:`3 × ${R3} ＝ <b>3${R3}</b>`});
const todo = PG('', TODO([['プリントの続き',UP('No.16'),[[`⑥-1${UP('A')} ⑴`,`着目する 角は どれ？`],[`⑥-1${UP('A')} ⑵`,`着目する 角は どれ？`]]],['演習プリント','<em>あとで 提出</em>',[['演習15','三角形の面積']]],['問題集','',[]]]));
DECK = {title:'⑥-1 三角形の面積', pages:[
  {name:'表紙', html:coverF(KK, '三角形の <span class="mk">面積</span>', '高さが わからなくても 求められる', '公式は 図で 覚える', fpol('2辺と 角', '面積 '+S, 'はさむ 2辺'), '角に 着目する')},
  {name:'高さを sin で 表す', html:WHY}, {name:'面積の 公式', html:PO}, {name:'図で 覚える', html:MEM}, {name:'角が 変わっても 同じ', html:CH6}, {name:'例', html:EX}, {name:'今から やること', html:todo}, {name:'⑥-1A ⑴', html:q1}, {name:'⑥-1A ⑵', html:q2}
]};
'''

# 正弦定理（⑥-2・⑥-3）の 部品：1セット＝向かい合う 辺と 角。色は プリントと 同じ（A＝赤 sA・B＝青 sB・C＝緑 sC）
SIN6 = r"""
/* 「式を 立てる 練習 ⑴」の 札（プリントに ない 練習は 式を 立てて おしまい） */
const RN6 = n => `<div class="rn6">式を 立てる 練習　${n}</div>`;
const MX6 = (p,q,u) => [p[0]+(q[0]-p[0])*u, p[1]+(q[1]-p[1])*u];
/* セットの 両矢印：辺の まん中 ⇔ 向かいの 角 */
const DB6 = (t,n,at,u1=.08,u2=.72,lw=9) => { const m=t.side(n.toLowerCase()), p=MX6(m,t.P[n],u1), q=MX6(m,t.P[n],u2), u=_U(_V(p,q)), L=lw*1.9, W=lw*1.15, v=[-u[1],u[0]];
  const hd=(e,d)=>`<path class="hd" d="M${_p(e)}L${_p([e[0]-d*u[0]*L+v[0]*W,e[1]-d*u[1]*L+v[1]*W])}L${_p([e[0]-d*u[0]*L-v[0]*W,e[1]-d*u[1]*L-v[1]*W])}Z"/>`;
  return `<g class="db6 s${n}${at.c}"${at.t}><path style="stroke-width:${lw}px" d="M${_p([p[0]+u[0]*L*.8,p[1]+u[1]*L*.8])}L${_p([q[0]-u[0]*L*.8,q[1]-u[1]*L*.8])}"/>${hd(p,-1)}${hd(q,1)}</g>`; };
const WS6 = (t,n,r) => WD6(t,n,r,AT(0),'s'+n);
/* 角の 大きさ：その 番だけ 濃い 札に なる */
const AS6 = (t,n,d,v,lit) => { const p=t.at(n,d); return AG6(p,v,'sx s'+n)+lit.map(([a,b])=>AG6(p,v,'sx on s'+n,AT(a,b))).join(''); };
/* 辺／sin 角。a＝辺、a＋1＝sin を 書く 番（null なら はじめから） */
const SF6 = (n,x,v,a,ex='') => a==null ? FRC(x,FV('sin',v)) : `<span class="lh" data-s="${a}">${FRC(TK6('s'+n,x,a,a+1),`<span class="lh" data-s="${a+1}">${ex?`<span class="cx6">${TK6('s'+n,FV('sin',v),a+1,a+2)}${ex}</span>`:TK6('s'+n,FV('sin',v),a+1,a+2)}</span>`)}</span>`;
/* ③-1 の「両辺に × 10」と 同じ 書き方：目標 → 両辺の 外に オレンジで → 左は 約分で 消える */
const W6 = (a,b,html,x,y,c='') => `<div class="fn3 gwv ${c}" data-wa="${a}" data-wb="${b}" style="left:${x}px;top:${y}px">${html}</div>`, CX6 = (a,b,c='') => `<i class="cxl gwv ${c}" data-wa="${a}" data-wb="${b}"></i>`;
/* ことばの 公式：辺／sin ＝ 辺／sin。a 番から 辺・sin・辺・sin が 1つずつ 光る */
const pq = (c,n,x,a) => `<b class="pw ${c} s${n}">${x}${a==null?'':`<em class="gwv s${n}" data-wa="${a}" data-wb="${a+1}">${x}</em>`}</b>`;
const RS6 = (n,m,a) => `<span class="rs6">${FRC(pq('e',n,'辺',a),pq('g',n,FN('sin'),a==null?a:a+1))} ＝ ${FRC(pq('e',m,'辺',a==null?a:a+2),pq('g',m,FN('sin'),a==null?a:a+3))}</span>`;
/* 45°・60° の sin：単位円の 縦の 長さ（⑤-4 の 表） */
const UN62 = (a,b,x,y) => { const R=84, cx=92, cy=96, pt=d=>[cx+R*Math.cos(d*Math.PI/180),cy-R*Math.sin(d*Math.PI/180)], L=(d,c)=>{ const [X,Y]=pt(d); return `<path class="v ${c}" d="M${X} ${cy}V${Y}"/><path class="ur" d="M${cx} ${cy}L${X} ${Y}"/>`; };
  return `<div class="u6 un2 gwv" data-wa="${a}" data-wb="${b}" style="left:${x}px;top:${y}px"><svg width="184" height="104" viewBox="0 0 184 104"><path class="c" d="M${cx-R} ${cy}A${R} ${R} 0 0 1 ${cx+R} ${cy}"/><path class="x" d="M2 ${cy}H182"/>${L(45,'')}${L(60,'')}</svg><div><small>⑤-4 の 表：縦の 長さ</small><span>${FV('sin','45°')} ＝ <b>${FRC('1',R2)}</b></span><span>${FV('sin','60°')} ＝ <b>${FRC(R3,'2')}</b></span></div></div>`; };
"""

D62 = r"""
const KK = GK + '　⑥-2';
/* 公式：セットを 見つける → その セットを 書く、を 3回 */
const TS = T6('BCA',32,106,96,42,67,2.6);
const FS6 = (sets,on) => `<polygon class="e6 pk" points="${PT6(TS)}"/>${sets.map(([n,a,z])=>DB6(TS,n,z?AT(a,z):on?AT(0):AT(a))).join('')}${['A','B','C'].map(n=>WS6(TS,n,15)).join('')}<polygon class="e6" points="${PT6(TS)}"/>`;
const FB6 = (sets) => sets.map(([n,a,z])=>BL6(TS.side(n.toLowerCase(),15),V(n.toLowerCase()),{r:29,c:'s'+n,lit:[[a,z||99]]})+BL6(TS.at(n,-14),V(n),{r:26,c:'s'+n,lit:[[a,z||99]]})).join('');
const PO = (()=>{ const L=[['A',1],['B',3],['C',5]];
  return PG(`<div class="ukey pt"><b>向かい合う</b> 辺と 角が <b>セット</b></div>`, FG6(10,124,480,340,FS6(L),FB6(L))
    + `<div class="fc6 s62" style="left:560px;top:176px;width:570px;height:190px"><h4>正弦定理</h4><div>${L.map(([n,a],i)=>`<span class="lh" data-s="${a+1}">${i?'＝ ':''}<b class="ft6 s${n}">${SF6(n,V(n.toLowerCase()),n)}</b></span>`).join('')}</div></div>`
    + L.map(([n,a])=>N4(a,a+1,`${V(n.toLowerCase())} の 向かいは ${V(n)}`,600,400,'l')).join('') + N4(2,3,`<b>辺</b> が 上、${FN('sin')} が 下`,600,400,'l') + B4(6,99,'どの セットも <b>同じ 形</b>',600,400,'l'), 'uq6'); })();
/* 使うのは 2セット だけ */
const TW = (()=>{ const L=[['A',0],['B',0],['C',0,1]];
  return PG(`<div class="uh">使うのは、3つの うち <b class="x9">2セット だけ</b></div>`, FG6(10,124,480,340,FS6(L,1),FB6(L))
    + `<div class="fc6 s62" style="left:560px;top:110px;width:570px;height:190px"><h4>正弦定理</h4><div>${L.map(([n],i)=>`<span class="cw">${i?'＝ ':''}<b class="ft6 s${n}">${SF6(n,V(n.toLowerCase()),n)}</b>${n==='C'?'<i class="cut6 gwv" data-wa="1" data-wb="99"></i>':''}</span>`).join('')}</div></div>`
    + `<div class="two6 lh" data-s="2"><small>覚えるのは この 形</small>${RS6('A','B')}</div>`
    + B4(0,1,'3つとも 使う？',600,340,'l') + N4(1,2,'<b>わかっている</b> セット と <b>求めたい</b> セット',560,340) + B4(3,99,'2セットを <b>「＝」</b> で 結ぶ！',600,500,'l'), 'uq6'); })();
/* セット探し：数が 入った 図から 使う 2セットを 見つける（計算は しない）。w＝求める 辺の 角、g＝わかっている 組 */
const FD = o => { const t=o.t, S=[o.w,o.g], W=i=>[i+1,99];
  const svg=`<polygon class="e6 gr" points="${PT6(t)}"/>${S.map(([n],i)=>DB6(t,n,AT(i+1),.08,.6,8)+WS6(t,n,17)).join('')}<polygon class="e6" points="${PT6(t)}"/>${VN6(t,9)}`;
  return PG(`<div class="uh">${V(o.w[0].toLowerCase())} を 求めたい。使う <b class="x9">2セット</b> は どれ？</div>${RN6(o.q)}`, FG6(20,110,520,360,svg, S.map(([n,x,v],i)=>BL6(t.side(n.toLowerCase(),16),x,{r:33,c:'s'+n,lit:[W(i)]})+AS6(t,n,o.ad[i],v,[W(i)])).join(''))
    + `<div class="eqs6"><span class="lh" data-s="1"><b class="ft6 s${o.w[0]}">${SF6(...o.w)}</b></span><span class="lh" data-s="2">＝ <b class="ft6 s${o.g[0]}">${SF6(...o.g)}</b></span></div>`
    + N4(1,2,`<b>求めたい</b> セット：${o.w[1]} と ${o.w[2]}`,600,370,'l') + N4(2,3,`<b>わかっている</b> セット：${o.g[1]} と ${o.g[2]}`,600,370,'l') + (o.last?B4(3,99,o.last,600,370,'l'):''), 'uq6'); };
const F1S = FD({q:'⑴',t:T6('ABC',46,166,118,60,75,1.72),w:['A',V('a'),'60°'],g:['C','6','45°'],ad:[42,54]});
const F2S = FD({q:'⑵',t:T6('CBA',18,96,84,30,120,3),w:['B',V('b'),'120°'],g:['C','5','30°'],ad:[16,42],last:'向かいどうし を 見つける だけ！'});
/* 途中式：プリントの 6つの 枠。o.w＝求める [角, 辺, 角度]、o.g＝わかっている、図は 消さない。y は pt × H6
   e＝番：{g:目標「sin の 分の が じゃま」, m:両辺に ×, c:約分, x:2行目, r:「上 ÷ 下」, d:3行目, v:値, h:「すぐ 後ろ だけ」, f:5行目（ひっくり返す）, end:答え}。o.q＝問（1クリック ＝ 1行、同じ 動きを つづけて） */
const H6 = 1.95, S6P = o => { const t=o.t, k=2, bx=o.bx, lw=o.lw*k, rx=bx+lw+36, W=o.rw*k, ys=[0,50.4,95.1,128.5,173.2,217.9].map(v=>28+v*H6), hs=[48.2,42.5,31.2,42.5,42.5,31.2].map(v=>v*H6), [wn,wx,wv]=o.w, [gn,gx,gv]=o.g, e=o.e, [v1,v2]=o.vg;
  const svg=`<polygon class="e6 gr" points="${PT6(t)}"/>${DB6(t,wn,AT(1),.06,.5,7)}${DB6(t,gn,AT(2),.06,.5,7)}${WS6(t,wn,15)}${WS6(t,gn,15)}<polygon class="e6" points="${PT6(t)}"/>${VN6(t,9)}`;
  const fig=FG6(0,0,350,290,svg, BL6(t.side(wn.toLowerCase(),15),wx,{r:28,c:'s'+wn,lit:[[1,2],[3,4]]})+BL6(t.side(gn.toLowerCase(),15),gx,{r:28,c:'s'+gn,lit:[[2,3],[5,6]]})+AS6(t,wn,o.ad[0],wv,[[1,2],[4,5]])+AS6(t,gn,o.ad[1],gv,[[2,3],[6,7]]));
  const r=(i,w,c,s,h,e)=>RW6(rx,ys[i],w,hs[i],c,s,h,e), sw=FV('sin',wv), sg=FV('sin',gv), nt=(i,x1,x2,h,s)=>NT6(x1,ys[i]+hs[i]*.62,x2,ys[i+1]+hs[i+1]*.4,`<span class="nt62">${h}</span>`,s), y0=ys[0]+hs[0]/2-26, gl=rx+lw+(o.q?156:142), lt=o.q?' late':'';
  const MX=`${SK6('m',`× ${sw}`)}`, op=c=>`<b class="op6" style="--w:${c}s">`;
  return PG(o.head, `<div class="p6 s6p" style="left:24px;top:${o.top||76}px">${fig}<div class="hd6" style="left:${bx}px;top:-8px">正弦定理より</div>`
    + RW6(bx,ys[0],lw,hs[0],'w',3,SF6(wn,wx,wv,3,(o.q?'':`<i class="rg gwv" data-wa="${e.g}" data-wb="${e.m}"></i>`)+CX6(e.c,e.x+1,lt)),5) + r(0,o.lw*k,'w',5,SF6(gn,gx,gv,5),7) + ys.map((y,i)=>`<span class="eq6" style="left:${rx-18}px;top:${y+hs[i]/2}px">＝</span>`).join('')
    + `<div class="fn3 gwv x10 x6l" data-wa="${e.m}" data-wb="${e.x+1}" style="left:${bx-170}px;top:${y0}px"><span class="cx6">${sw}${CX6(e.c,e.x+1,lt)}</span><span class="xm">×</span></div>` + W6(e.m,e.x,MX,rx+lw+10,y0,'x10')
    + (o.q?W6(e.m,e.x,`<b>両辺に</b> × ${sw}<br>左は 消える`,gl,y0-8):W6(e.g,e.c,`「${sw} 分の」が じゃま`,gl,y0-34,'goal')+W6(e.m,e.c,`→ <b>両辺に</b> × ${sw}`,gl,y0+34)+W6(e.c,e.x,`左は 約分で 消える<br>右には <b>×</b> ${sw} が 残る`,gl,y0-8))
    + RW6(bx+lw-72,ys[1],72,hs[1],'',e.x,wx) + r(1,W,'',e.x,`${FRC(SK6('n',gx),SK6('d',sg))} &thinsp;${FL6('m',`× ${sw}`,0,OR6)}`)
    + r(2,W,'',e.d,`<span class="sm6">${FL6('n',gx,.2,OR6)} ${op(1.5)}÷</b> ${FL6('d',sg,.5,BU6)}${X6}${sw}</span>`) + AR6(e.d,e.d+1,[['n','L',OR6],['d','D',BU6]])
    + r(3,W,'',e.v,`${gx} ${op(0)}÷</b> <span class="cx6">${FRC(SK6('a',v1),SK6('b',v2))}<i class="rg gwv" data-wa="${e.h}" data-wb="${e.f+1}"></i></span>${X6}${FRC(...o.vw)}`)
    + r(4,W,'',e.f,`${F1(o.r5[0])} ${op(1.5)}×</b> ${FRC(FL6('b',o.r5[1],.3,BU6),FL6('a',o.r5[2],.3,OR6))}${X6}${FRC(o.r5[3],o.r5[4])}`,e.end) + AR6(e.f,e.f+1,[['a','L',OR6],['b','R',BU6]]) + r(5,160,'a',e.end,o.ans)
    + (o.q?'':nt(0,rx+lw,rx+W,`両辺に × ${sw}<br>※左辺を「${wx} ＝」に する`,e.x)+nt(1,rx+W,rx+W,'分数を わり算に 直す<br>※分子 ÷ 分母',e.d)+nt(2,rx+W,rx+W,`${sg} と ${sw} を<br>数字に 直す`,e.v)+nt(3,rx+W,rx+W,`わり算を かけ算に 直す<br>※${gx} は ${FRC(gx,'1')}`,e.f)+nt(4,rx+W,rx+160,'かけ算を する',e.end-1)) + '</div>'
    + B4(0,1,'まず、図で <b>2セット</b>！',50,410,'l') + N4(1,2,`<b>求めたい</b> セット<br>${wx} と ${wv}`,50,400,'l') + N4(2,3,`<b>わかっている</b> セット<br>${gx} と ${gv}`,50,400,'l') + N4(3,7,RS6(wn,gn,3),50,400,'l')
    + B4(e.r,e.d+1,`<span class="rl6">${FRC('<u class="o">上</u>','<u class="b">下</u>')} ＝ <u class="o">上</u> ÷ <u class="b">下</u></span>`,50,400,'xl') + UN62(e.v,e.v+1,36,410) + B4(e.h,e.f+1,'<b>÷ の すぐ 後ろ だけ</b><br>ひっくり返す',50,400,'l') + o.cards, 'uq6'); };
const EX = S6P({t:T6('BCA',9,92,96,45,75,2.3), w:['A',V('a'),'60°'], g:['B','4','45°'], ad:[30,31], bx:396, lw:64, rw:142, e:{g:7,m:8,c:9,x:10,r:11,d:12,v:13,h:14,f:15,end:17}, ans:'2'+SQ('6'), vg:['1',R2], vw:[R3,'2'],
  head:`<div class="uh h5"><span class="ex5">例</span>　△${V('ABC')} で、${V('b')} ＝ 4，${V('A')} ＝ 60°，${V('B')} ＝ 45° の とき、${V('a')} を 求めよ。</div>`,
  r5:[KS6('4','2',16,'u'),R2,'1',R3,KS6('2','1',16,'d')], cards:N4(16,17,'上と 下で <b>約分</b>',50,410,'l')+N4(17,18,`2 × ${R2} × ${R3} ＝ <b>2${SQ('6')}</b>`,50,410,'l')});
const Q1 = S6P({t:T6('CBA',15,90,112,60,45,2.25), w:['B',V('b'),'45°'], g:['C',R3,'60°'], ad:[32,28], bx:416, lw:80, rw:166, top:94, q:1, e:{g:7,m:7,c:7,x:8,r:9,d:9,v:10,h:11,f:11,end:14}, ans:R2, vg:[R3,'2'], vw:['1',R2],
  head:ptag('プリント問題⑥-2'+UP('A'))+`<div class="uh p">△${V('ABC')} で、${V('c')} ＝ ${R3}，${V('B')} ＝ 45°，${V('C')} ＝ 60° の とき、${V('b')} を 求めよ。</div>`,
  r5:[KS6(R3,'1',12,'u'),KS6('2',R2,13,'u',2),KS6(R3,'1',12,'d'),'1',KS6(R2,'1',13,'d',2)], cards:N4(12,13,'上と 下で <b>約分</b>',50,410,'l')+N4(13,14,`2 ＝ ${R2} × ${R2} だから<br><b>${R2}</b> が 1つ のこる`,50,400,'l')});
const todo = PG('', TODO([['プリントの続き',UP('No.17'),[[`⑥-2${UP('A')}`,'使う 2セットは どれ？']]],['演習プリント','<em>あとで 提出</em>',[['演習16','正弦定理']]],['問題集','',[]]]));
DECK = {title:'⑥-2 正弦定理', pages:[
  {name:'表紙', html:coverF(KK, '<span class="mk">正弦定理</span>', '向かい合う 辺と 角が セット', '公式は 図で 覚える', fpol('辺と 角', '辺の 長さ', '2セット'), '「＝」で 結ぶ')},
  {name:'向かい合う 辺と 角', html:PO}, {name:'2セット だけ 使う', html:TW}, {name:'式を 立てる 練習 ⑴', html:F1S}, {name:'式を 立てる 練習 ⑵', html:F2S}, {name:'例', html:EX}, {name:'今から やること', html:todo}, {name:'⑥-2A', html:Q1}
]};
"""

D63 = r"""
const KK = GK + '　⑥-3', TR = `2${V('R')}`, RR = V('R');
/* 外接円：t の 3頂点を 通る 円（中心 O・半径 r） */
const CC6 = t => { const [A,B,C]=['A','B','C'].map(n=>t.P[n]), q=p=>p[0]*p[0]+p[1]*p[1], d=2*(A[0]*(B[1]-C[1])+B[0]*(C[1]-A[1])+C[0]*(A[1]-B[1]));
  const O=[(q(A)*(B[1]-C[1])+q(B)*(C[1]-A[1])+q(C)*(A[1]-B[1]))/d,(q(A)*(C[0]-B[0])+q(B)*(A[0]-C[0])+q(C)*(B[0]-A[0]))/d]; return {O,r:Math.hypot(A[0]-O[0],A[1]-O[1])}; };
const CI6 = (c,at=AT(0)) => `<circle class="ci6${at.c}"${at.t} pathLength="1" cx="${c.O[0]}" cy="${c.O[1]}" r="${c.r}"/>`;
/* 半径（中心 → 頂点 n）：lit の 間は 太く。RP6＝半径の まん中から 横に d ずらした 点（R の 丸の 場所） */
const RL6 = (t,c,n,at=AT(0),lit=[]) => `<g class="${at.c}"${at.t}>${[['',''],...lit.map(([a,b])=>[' on gwv',` data-wa="${a}" data-wb="${b}"`])].map(([k,w])=>`<path class="rl63${k}"${w} d="M${_p(c.O)}L${_p(t.P[n])}"/>`).join('')}<circle class="o63" cx="${c.O[0]}" cy="${c.O[1]}" r="5"/></g>`;
const RP6 = (t,c,n,d,u=.5) => { const m=MX6(c.O,t.P[n],u), v=_U(_V(c.O,t.P[n])); return [m[0]-v[1]*d,m[1]+v[0]*d]; };
/* 正弦定理の つづき */
const TC = T6('BCA',45,104,74,52,68,3), CT = CC6(TC);
const FR3 = L => L.map(([n,i])=>`<span class="cw">${i?'＝ ':''}<b class="ft6 s${n}">${SF6(n,V(n.toLowerCase()),n)}</b>`);
const ABC3 = [['A',0],['B',1],['C',2]];
const PO = PG(`<div class="uh">正弦定理には、<b class="x9">つづき</b> が ある</div>`, FG6(10,110,500,400, `<polygon class="e6 pk" points="${PT6(TC)}"/>${CI6(CT,AT(1))}${ABC3.map(([n])=>WS6(TC,n,13)).join('')}<polygon class="e6" points="${PT6(TC)}"/>`
      + `<path class="rl63 d63 gwv" data-wa="3" data-wb="99" d="M${_p(CT.O)}L${_p([2*CT.O[0]-TC.P.B[0],2*CT.O[1]-TC.P.B[1]])}"/>` + RL6(TC,CT,'B',AT(2),[[3,99]]) + VN6(TC,9),
      `<div class="sv" data-s="2">${BL6(RP6(TC,CT,'B',26,.42),RR,{r:20,c:'sR',lit:[[2,3]]})}</div>`)
  + `<div class="fc6 s62 s63" style="left:540px;top:130px;width:590px;height:190px"><h4>正弦定理</h4><div>${FR3(ABC3).map(x=>x+'</span>').join('')}<span class="lh" data-s="4">＝ <b class="ft6 sR">${TR}</b></span></div></div>`
  + N4(0,1,'⑥-2 で 使った 形',600,360,'l') + N4(1,2,'3つの 頂点を 通る 円 ＝ <b>外接円</b>',560,360,'l') + N4(2,3,`中心から 頂点まで ＝ <b>半径 ${RR}</b>`,560,360,'l') + N4(3,4,`端から 端まで ＝ 直径 <b>${TR}</b>`,560,360,'l') + B4(4,99,`どの セットも 直径 <b>${TR}</b> と 同じ！`,560,360,'l'), 'uq6');
/* 「3つの うち どれ？」：a 番から b 番まで 出す 候補。c 番で p 以外を 消す */
const CD63 = (x,y,a,b,c,p) => `<div class="c63 gwv" data-wa="${a}" data-wb="${b}" style="left:${x}px;top:${y}px"><small>3つの うち どれ？</small><div>${['A','B','C'].map(n=>`<span><b class="ft6 s${n}">${SF6(n,V(n.toLowerCase()),n)}</b>${n===p?'':`<i class="cut6 gwv" data-wa="${c}" data-wb="99"></i>`}</span>`).join('')}</div></div>`;
/* 求めたい R → 2R を 選ぶ → 3つの うち 1セット（先生の 指示：2R を 選ぶ ところも 1回 発問で 切る） */
const TW = PG(`<div class="uh">外接円の <b class="x9">半径 ${RR}</b> を 求めたい。この 式の どこを 使う？</div>`, FG6(10,110,500,400, `<polygon class="e6 pk" points="${PT6(TC)}"/>${CI6(CT)}${DB6(TC,'A',AT(3),.08,.72,8)}${ABC3.map(([n])=>WS6(TC,n,13)).join('')}<polygon class="e6" points="${PT6(TC)}"/>${RL6(TC,CT,'B',AT(0),[[1,99]])}`,
      BL6(RP6(TC,CT,'B',26,.42),RR,{r:20,c:'sR',lit:[[1,99]]}) + ABC3.map(([n])=>BL6(TC.side(n.toLowerCase(),n==='A'?22:26),V(n.toLowerCase()),{r:26,c:'s'+n,lit:n==='A'?[[3,99]]:[]})+BL6(TC.at(n,-12),V(n),{r:24,c:'s'+n,lit:n==='A'?[[3,99]]:[]})).join(''))
  + `<div class="fc6 s62 s63" style="left:540px;top:110px;width:590px;height:190px"><h4>正弦定理</h4><div>${FR3(ABC3).map((x,i)=>x+(i?'<i class="cut6 gwv" data-wa="3" data-wb="99"></i>':'')+'</span>').join('')}<span>＝ <span class="cx6"><b class="ft6 sR">${TR}</b><i class="rg gwv" data-wa="1" data-wb="99"></i></span></span></div></div>`
  + `<div class="two6 lh" data-s="4"><small>覚えるのは この 形</small><span class="rs6"><b class="ft6 sR">${TR}</b> ＝ ${FRC(pq('e','A','辺'),pq('g','A',FN('sin')))}</span></div>`
  + B4(0,1,`${RR} が 入って いるのは どこ？`,600,340,'l') + N4(1,2,`${RR} を 求めたい → まず <b>${TR}</b> を 選ぶ`,560,340,'l') + B4(2,3,'のこりの 3つは、全部 使う？',600,340,'l') + N4(3,4,`<b>1セット</b> だけで よい`,600,340,'l') + B4(5,99,`<b>外接円</b> と きたら <b>${TR}</b>！`,600,500,'l'), 'uq6');
/* セット探し：数は 3つ。向かい合って いるのは 1組 だけ。g＝使う 組 [角, 辺, 角度]、xa・xs＝使わない 角・辺 */
const FD = o => { const t=o.t, c=CC6(t), [n,x,v]=o.g, m=n.toLowerCase();
  return PG(`<div class="uh">外接円の <b class="x9">半径 ${RR}</b> を 求めたい</div>${RN6(o.q)}`, FG6(20,100,500,410, `<polygon class="e6 gr" points="${PT6(t)}"/>${CI6(c)}${DB6(t,n,AT(3),.08,.48,8)}${WS6(t,n,13)}${o.xa?WD6(t,o.xa[0],13,AT(0),'s0'):''}<polygon class="e6" points="${PT6(t)}"/>${RL6(t,c,o.rv,AT(0),[[1,99]])}${VN6(t,9)}`,
      BL6(t.side(m,o.sd||19),x,{r:28,c:'s'+n,lit:[[3,99]]}) + AS6(t,n,o.ad,v,[[3,99]]) + (o.xa?AG6(t.at(o.xa[0],o.xd),o.xa[1],'s0'):'') + (o.xs?BL6(t.side(o.xs[0],19),o.xs[1],{r:28,c:'s0'}):'') + BL6(RP6(t,c,o.rv,o.rd),RR,{r:19,c:'sR',lit:[[1,99]]}))
    + `<div class="eqs6 e63" style="top:110px"><span class="lh" data-s="1"><b class="ft6 sR">${TR}</b> ＝</span><span class="lh" data-s="3"><b class="ft6 s${n}">${SF6(...o.g)}</b></span></div>`
    + B4(0,1,`${RR} を 求めたい。<br>式では まず 何を 書く？`,600,300,'l') + N4(1,2,`${RR} を 求めたい → <b>${TR}</b>`,600,300,'l') + CD63(600,290,2,99,3,n) + N4(3,4,`<b>向かい合う</b> のは ${x} と ${v}`,600,436,'l') + B4(4,99,o.last,600,436,'l'), 'uq6'); };
const F1S = FD({q:'⑴',t:T6('ABC',42,98,88,60,45,3),g:['B','4','45°'],ad:29,xa:['A','60°'],xd:25,rv:'C',rd:24,last:'60° の 向かいの 辺は わからない<br>→ <b>使わない</b>'});
const F2S = FD({q:'⑵',t:T6('CAB',36,98,100,60,38.2,2.9),g:['C','7','60°'],ad:25,xs:['b','8'],rv:'A',rd:-24,last:'8 の 向かいの 角は わからない<br>→ <b>使わない</b>'});
/* 途中式：プリントの 6つの 枠。e＝番 {g:「2倍」が じゃま, m:両辺 ÷2, c:消える, x:2行目, r:上÷下, d:3行目, v:値, h:すぐ 後ろ だけ, f:1つ目を ひっくり返す, f2:2つ目, k:約分, end:答え}。o.q＝問（1クリック ＝ 1行） */
const H6 = 1.95, R6P = o => { const t=o.t, c=CC6(t), k=2, bx=o.bx, lw=o.lw*k, rx=bx+lw+108, W=o.rw*k, ys=[0,50.4,95.1,128.5,173.2,217.9].map(v=>28+v*H6), hs=[48.2,42.5,31.2,42.5,42.5,o.ah||31.2].map(v=>v*H6), [n,x,v]=o.s, e=o.e, [v1,v2]=o.vg, sn=FV('sin',v), m=n.toLowerCase();
  const fig=FG6(0,0,350,330, `<polygon class="e6 gr" points="${PT6(t)}"/>${CI6(c)}${DB6(t,n,AT(3),.06,o.u2||.5,6)}${WS6(t,n,13)}<polygon class="e6" points="${PT6(t)}"/>${RL6(t,c,o.rv,AT(0),[[1,3]])}${VN6(t,8)}`,
    BL6(t.side(m,o.sd),x,{r:26,c:'s'+n,lit:[[3,5]]}) + AS6(t,n,o.ad,v,[[3,4],[5,6]]) + BL6(RP6(t,c,o.rv,o.rd),RR,{r:18,c:'sR',lit:[[1,3]]}));
  const r=(i,w,cl,s,h,z)=>RW6(rx,ys[i],w,hs[i],cl,s,h,z), nt=(i,x1,x2,h,s)=>NT6(x1,ys[i]+hs[i]*.62,x2,ys[i+1]+hs[i+1]*.4,`<span class="nt62">${h}</span>`,s), y0=ys[0]+hs[0]/2-26, gl=rx+W+84, lt=o.q?' late':'', op=w=>`<b class="op6" style="--w:${w}s">`, lh=(s,h)=>`<span class="lh" data-s="${s}">${h}</span>`;
  return PG(o.head, `<div class="p6 s6p" style="left:24px;top:${o.top||76}px">${fig}<div class="hd6" style="left:${bx}px;top:-8px">正弦定理より</div>` + ys.map((y,i)=>`<span class="eq6" style="left:${rx-18}px;top:${y+hs[i]/2}px">＝</span>`).join('')
    + RW6(bx,ys[0],lw,hs[0],'w',1,TK6('sR',`<span class="cx6">2${o.q?'':`<i class="rg gwv" data-wa="${e.g}" data-wb="${e.m}"></i>`}${CX6(e.c,e.x+1,lt)}</span>${RR}`,1,2)) + r(0,W,'w',4,SF6(n,x,v,4),6)
    + `<div class="fn3 gwv x10" data-wa="${e.m}" data-wb="${e.x+1}" style="left:${bx+lw+8}px;top:${y0}px">÷ <span class="cx6">2${CX6(e.c,e.x+1,lt)}</span></div>` + W6(e.m,e.x,SK6('m','÷ 2'),rx+W+12,y0,'x10')
    + (o.q?W6(e.m,e.x,'<b>両辺を</b> ÷ 2<br>左は 消える',gl,y0-8):W6(e.g,e.c,`左を ${RR} だけに したい`,gl,y0-34,'goal')+W6(e.m,e.c,'→ <b>両辺を</b> ÷ 2',gl,y0+34)+W6(e.c,e.x,`左は 2 ÷ 2 で 消える<br>右には <b>÷ 2</b> が 残る`,gl,y0-8))
    + RW6(bx+lw-72,ys[1],72,hs[1],'',e.x,RR) + r(1,W,'',e.x,`${FRC(SK6('n',x),SK6('d',sn))} &thinsp;${FL6('m','÷ 2',0,OR6)}`)
    + r(2,W,'',e.d,`${FL6('n',x,.2,OR6)} ${op(1.5)}÷</b> ${FL6('d',sn,.5,BU6)} ${op(0)}÷</b> 2`) + AR6(e.d,e.d+1,[['n','L',OR6],['d','D',BU6]])
    + r(3,W,'',e.v,`${x} ${op(0)}÷</b> <span class="cx6">${FRC(SK6('a',v1),SK6('b',v2))}<i class="rg gwv" data-wa="${e.h}" data-wb="${e.f+1}"></i></span> ${op(0)}÷</b> <span class="cx6">${SK6('e','2')}<i class="rg gwv" data-wa="${o.q?e.h:e.f2}" data-wb="${e.f2+1}"></i></span>`)
    + r(4,W,'',e.f,`${F1(x)} ${op(1.5)}×</b> ${FRC(FL6('b',o.r5[0],.3,BU6),FL6('a',o.r5[1],.3,OR6))}${lh(e.f2,`&thinsp;${op(0)}×</b> ${FRC('1',o.q?FL6('e',o.r5[2],.3,OR6):FL6('e',o.r5[2],.2,OR6,e.f2))}`)}`,e.end)
    + AR6(e.f,e.f+1,[['a','L',OR6],['b','R',BU6],...(o.q?[['e','R',OR6]]:[])]) + (o.q?'':AR6(e.f2,e.f2+1,[['e','R',OR6]])) + r(5,160,'a',e.end,o.ans)
    + (o.q?'':nt(0,rx+W,rx+W,`両辺に ÷ 2<br>※左辺を「${RR} ＝」に する`,e.x)+nt(1,rx+W,rx+W,'分数を わり算に 直す<br>※分子 ÷ 分母',e.d)+nt(2,rx+W,rx+W,`${sn} を 数字に 直す`,e.v)+nt(3,rx+W,rx+W,`わり算を かけ算に 直す<br>※2 は ${FRC('2','1')}`,e.f)+nt(4,rx+W,rx+160,'かけ算を する',e.k)) + '</div>'
    + B4(0,1,`${RR} を 求めたい。<br>まず 何を 書く？`,50,416,'l') + N4(1,2,`<b>求めたい</b> もの<br>半径 ${RR} → 式では <b>${TR}</b>`,50,416,'l') + CD63(44,416,2,4,3,n) + N4(4,6,`<span class="rs6"><b class="ft6 sR">${TR}</b> ＝ ${FRC(pq('e',n,'辺',4),pq('g',n,FN('sin'),5))}</span>`,50,416,'l')
    + B4(e.r,e.d+1,`<span class="rl6">${FRC('<u class="o">上</u>','<u class="b">下</u>')} ＝ <u class="o">上</u> ÷ <u class="b">下</u></span>`,50,416,'xl') + UN6(+v.replace('°',''),o.word,FRC(v1,v2),e.v,e.v+1,36,420) + B4(e.h,e.f+1,'<b>÷ の すぐ 後ろ だけ</b><br>ひっくり返す',50,416,'l') + (o.q?'':B4(e.f2,e.f2+1,`2つ目の ÷ も 同じ<br>2 ＝ ${FRC('2','1')} → <b>${FRC('1','2')}</b>`,50,416,'l')) + N4(e.k,e.end,'上と 下で <b>約分</b>',50,424,'l') + (o.cards||''), 'uq6'); };
const EX = R6P({t:T6('BCA',45,118,54,75,75,2), s:['A','2','30°'], sd:24, ad:40, u2:.36, rv:'C', rd:-24, bx:372, lw:44, rw:118, word:'短い', vg:['1','2'], r5:[KS6('2','1',16,'u'),'1',KS6('2','1',16,'d')], ans:'2',
  e:{g:6,m:7,c:8,x:9,r:10,d:11,v:12,h:13,f:14,f2:15,k:16,end:17}, cards:N4(17,18,`半径 ${RR} ＝ <b>2</b>`,50,424,'l'),
  head:`<div class="uh h5"><span class="ex5">例</span>　${V('a')} ＝ 2，${V('A')} ＝ 30° の △${V('ABC')} の 外接円の 半径 ${RR} を 求めよ。</div>`});
const Q1 = R6P({t:T6('CBA',22,92,86,50,60,2.3), s:['B','2','60°'], sd:20, ad:27, u2:.4, rv:'A', rd:20, bx:396, lw:48, rw:150, top:94, ah:38, q:1, word:'長い', vg:[R3,'2'], r5:[KS6('2','1',11,'u'),R3,KS6('2','1',11,'d')], ans:`<span class="an63">${FRC('2',R3)}</span>`,
  e:{g:6,m:6,c:6,x:7,r:8,d:8,v:9,h:10,f:10,f2:10,k:11,end:12},
  head:ptag('プリント問題⑥-3'+UP('A'))+`<div class="uh p">${V('b')} ＝ 2，${V('B')} ＝ 60° の △${V('ABC')} の 外接円の 半径 ${RR} を 求めよ。</div>`});
const todo = PG('', TODO([['プリントの続き',UP('No.18'),[[`⑥-3${UP('A')}`,'まず 2R → どの セット？']]],['演習プリント','<em>あとで 提出</em>',[['演習17','外接円の半径']]],['問題集','',[]]]));
DECK = {title:'⑥-3 正弦定理（外接円の半径）', pages:[
  {name:'表紙', html:coverF(KK, '外接円の <span class="mk">半径</span>', `正弦定理の つづき`, '2R と 1セットを「＝」で 結ぶ', fpol('辺と 角', '半径 '+RR, '1セット'), '外接円 と きたら 2R')},
  {name:'外接円と 2R', html:PO}, {name:'2R と 1セット', html:TW}, {name:'式を 立てる 練習 ⑴', html:F1S}, {name:'式を 立てる 練習 ⑵', html:F2S}, {name:'例', html:EX}, {name:'今から やること', html:todo}, {name:'⑥-3A', html:Q1}
]};
"""

# 余弦定理（⑥-4・⑥-5）の 部品：向かいの 辺＝赤 sA（左辺）・はさむ 2辺＝青 sB（右辺）・角＝紺 sT。色は プリントと 同じ
COS6 = r"""
const Y6 = 'uq6 yo6', Q2 = h => `${h}²`;
/* ことばの 公式：辺² ＝ 辺² ＋ 辺² − 2 × 辺 × 辺 × cos。L＝[左辺, 辺, 辺, 辺, 辺, cos] が 光る 番（なければ 全部 濃い）。br＝2行に */
const RC6 = (L,br) => { const p=(i,c,n,x)=>L?pq(c,n,x,L[i]):`<b class="pw ${c} s${n} on">${x}</b>`; return `<span class="rc6 ${br?'two':''}"><span>${p(0,'e','A','辺')}² ＝ ${p(1,'e','B','辺')}² ＋ ${p(2,'e','B','辺')}²</span><span>− 2${X6}${p(3,'e','B','辺')}${X6}${p(4,'e','B','辺')}${X6}${p(5,'g','T',FN('cos'))}</span></span>`; };
/* 角の 札（紺）：lit の 間 だけ 濃い */
const AY6 = (t,n,d,v,lit,at=AT(0)) => { const p=t.at(n,d); return AG6(p,v,'sx sT',at)+lit.map(([a,b])=>AG6(p,v,'sx on sT',AT(a,b))).join(''); };
/* cos の 値：単位円の 横の 長さ（⑤-4 の 表） */
const CN6 = (d,word,val,a,b,x,y) => { const R=84, cx=92, cy=96, X=cx+R*Math.cos(d*Math.PI/180), Y=cy-R*Math.sin(d*Math.PI/180); return `<div class="u6 un2 gwv" data-wa="${a}" data-wb="${b}" style="left:${x}px;top:${y}px"><svg width="184" height="108" viewBox="0 0 184 108"><path class="c" d="M${cx-R} ${cy}A${R} ${R} 0 0 1 ${cx+R} ${cy}"/><path class="x" d="M2 ${cy}H182"/><path class="v y" d="M${cx} ${cy}H${X}"/><path class="ur" d="M${cx} ${cy}L${X} ${Y}"/></svg><div><small>⑤-4 の 表</small><span>横が <b>${word}</b></span><span>${FV('cos',d+'°')} ＝ <b>${val}</b></span></div></div>`; };
/* 式の 項ごとの 色の 地（⑥-4・⑥-5）。i＝1 黄・2 緑・3 オレンジ・4 紫（⑥-5 の 左辺の 数）。c＝色が 出る 番、a〜b＝赤い ふち */
const TM6 = (i,html,c,a,b) => `<span class="tm6 m${i}"><i class="tmb lh" data-s="${c}"></i>${a?`<i class="tmr gwv" data-wa="${a}" data-wb="${b}"></i>`:''}<span>${html}</span></span>`;
"""

D64 = r"""
const KK = GK + '　⑥-4';
/* 公式：プリントの 上の 枠。★ → はさむ 2辺＝右辺 → 向かいの 辺＝左辺 */
const PO = (()=>{ const t=T6('ABC',56,100,122,40,57,2.4), w=(x,y,c,s,h)=>`<div class="lb6 ${c} sv" data-s="${s}" style="left:${x}px;top:${y}px">${h}</div>`;
  const svg=`<polygon class="e6 pk" points="${PT6(t)}"/>${HUG6(t,'A',AT(2))}${WD6(t,'A',26,AT(1),'sT')}<polygon class="e6" points="${PT6(t)}"/>${ST6(t,'A',44,25,AT(1))}${VN6(t)}`;
  return PG(`<div class="ukey pt">余弦定理も <b>図</b> で 覚える</div>`, FG6(20,124,520,330,svg, BL6(t.side('b',17),V('b'),{r:32,c:'sB',lit:[[2,99]]})+BL6(t.side('c',17),V('c'),{r:32,c:'sB',lit:[[2,99]]})+BL6(t.side('a',18),V('a'),{r:32,c:'sA',lit:[[3,99]]})+w(70,40,'sB',2,'右辺')+w(430,40,'sA',3,'左辺'))
    + `<div class="fc6 yc6" style="left:560px;top:176px;width:590px;height:150px"><h4>余弦定理</h4><div><span class="lh" data-s="4"><b class="ft6 sA">${V('a')}²</b> ＝</span><span class="lh" data-s="5"><b class="ft6 sB">${V('b')}²</b> ＋ <b class="ft6 sB">${V('c')}²</b></span><span class="lh" data-s="6">− 2<b class="ft6 sB">${V('b')}${V('c')}</b> <b class="ft6 sT">${FV('cos','A')}</b></span></div></div><div class="wy6 lh" style="top:344px" data-s="7">${RC6()}</div>`
    + N4(1,2,'<b>角</b> に 着目 ★',600,356,'l') + N4(2,3,'<b>はさむ 2辺</b> → 右辺',600,356,'l') + N4(3,4,'<b>向かいの 辺</b> → 左辺',600,356,'l') + N4(4,5,'左辺は 向かいの 辺の <b>2乗</b>',600,356,'l') + B4(5,6,'ここまで <b>三平方の定理</b> と 同じ 形',600,356,'l') + B4(6,7,`その あと <b>− 2 × 辺 × 辺 × ${FN('cos')}</b>`,600,356,'l') + B4(8,99,'文字では なく、この <b>ことば</b> と <b>図</b> で！',560,446,'l'), Y6); })();
/* 角が 変わっても 同じ：左辺は いつも 向かいの 辺 */
const CH64 = (()=>{ const t=T6('ABC',46,112,150,42,58,2.5), on={A:[0,1],B:[2,3],C:[4,99]}, sh={A:[0,1],B:[1,3],C:[3,99]}, sd={A:['b','c'],B:['c','a'],C:['a','b']};
  const svg=`<polygon class="e6 pk" points="${PT6(t)}"/>${['A','B','C'].map(n=>HUG6(t,n,AT(...on[n]))+WD6(t,n,24,AT(...sh[n]),'sT')).join('')}<polygon class="e6" points="${PT6(t)}"/>${['A','B','C'].map(n=>ST6(t,n,n==='C'?36:42,24,AT(...sh[n]))).join('')}${VN6(t)}`;
  const b=s=>{ const n=s.toUpperCase(), h=['A','B','C'].filter(m=>sd[m].includes(s)), p=t.side(s,17); return BL6(p,V(s),{r:32,c:'s0'})+h.map(m=>[m,'sB']).concat([[n,'sA']]).map(([m,c])=>`<div class="b6 on6 ${c} gwv" data-wa="${on[m][0]}" data-wb="${on[m][1]}" style="left:${p[0]-32}px;top:${p[1]-32}px;width:64px;height:64px"><span>${V(s)}</span></div>`).join(''); };
  const f=n=>{ const [p,q]=sd[n]; return `<b class="ft6 sA">${V(n.toLowerCase())}²</b> ＝ <b class="ft6 sB">${V(p)}²</b> ＋ <b class="ft6 sB">${V(q)}²</b> − 2<b class="ft6 sB">${V(p)}${V(q)}</b> <b class="ft6 sT">${FV('cos',n)}</b>`; };
  return PG(`<div class="uh">角が 変わったら、<b class="x9">左辺</b> は どの 辺？</div>`, FG6(20,110,530,400,svg, ['a','b','c'].map(b).join(''))
    + `<div class="wy6" style="top:92px">${RC6()}</div><div class="cy6">${[['A',0,0],['B',1,2],['C',3,4]].map(([n,a,z])=>`<div class="${a?'lh':''}"${a?` data-s="${a}"`:''}><small>${V(n)} に 着目</small><span class="${z?'lh':''}"${z?` data-s="${z}"`:''}>${f(n)}</span></div>`).join('')}</div>`
    + B4(5,99,'左辺は いつも <b>向かいの 辺</b>',600,500,'l'), Y6); })();
/* 立式だけの 練習：求めたい 辺 → 左辺 → 角を はさむ 2辺 → 右辺。n＝角、p・q＝はさむ 辺 [名前, 数] */
const YD = o => { const t=o.t, [ps,pv]=o.p, [qs,qv]=o.q, s=o.n.toLowerCase();
  const svg=`<polygon class="e6 gr" points="${PT6(t)}"/>${HUG6(t,o.n,AT(3),7,.62,8,ps)}${WD6(t,o.n,15,AT(0),'sT')}<polygon class="e6" points="${PT6(t)}"/>${VN6(t,9)}`;
  return PG(`<div class="uh"><b class="x9">${V(s)}</b> を 求めたい</div>${RN6(o.no)}`, FG6(20,110,500,410,svg, BL6(t.side(s,17),V(s),{r:32,c:'sA',lit:[[1,2]]})+[o.p,o.q].map(([m,v])=>BL6(t.side(m,17),v,{r:32,c:'sB',lit:[[3,99]]})).join('')+AY6(t,o.n,o.ad,o.v,[[3,4],[5,99]]))
    + `<div class="eqs6 ey6"><span class="lh" data-s="1"><b class="ft6 sA">${V(s)}²</b> ＝</span><span class="lh" data-s="4"><b class="ft6 sB">${pv}²</b> ＋ <b class="ft6 sB">${qv}²</b></span><span class="lh" data-s="5">− 2 × <b class="ft6 sB">${pv}</b> × <b class="ft6 sB">${qv}</b> × <b class="ft6 sT">${FV('cos',o.v)}</b></span></div>`
    + B4(0,1,`${V(s)} を 求めたい。<br>まず 何を 書く？`,600,280,'l') + N4(1,2,`左辺に <b>${V(s)}²</b>`,600,280,'l') + B4(2,3,'右辺に 使う 2辺は どれ？',600,280,'l') + N4(3,4,`${V(s)} の 向かいの 角 ${o.v} を <b>はさむ 2辺</b>`,560,280,'l') + N4(4,6,RC6([null,4,4,5,5,5],1),600,280,'l') + B4(6,99,o.last,600,280,'l'), Y6); };
const F1S = YD({no:'⑴',t:T6('ABC',20,104,60,38.2,120,3),n:'B',v:'120°',ad:22,p:['a','5'],q:['c','3'],last:`左辺は、角の <b>向かいの 辺</b>`});
const F2S = YD({no:'⑵',t:T6('CAB',34,106,80,45,82.5,3),n:'C',v:'45°',ad:30,p:['a','5'],q:['b','4'],last:'どの 角でも、形は <b>同じ</b>！'});
/* 途中式：プリントの 5つの 枠。右辺の 3つの 項を 色で 分けて（TM6、1 黄・2 緑・3 オレンジ）、1行目 → 3行目 まで 項ごとに べつべつに 計算する（先生の 指示）。
   e＝番 {p,q:2乗を 書く, m:「−2」, mp,mq,mc:辺・辺・cos, c:項の 色, t1,t2,v:項ごとに 計算（v は cos を 数字に）, k:約分, r3, r4, end}。o.z＝問（1クリック ＝ 1行） */
const Y6P = o => { const t=o.t, H=2.4, kw=o.kw, s=o.n.toLowerCase(), A=V(s), [ps,pv]=o.p, [qs,qv]=o.q, e=o.e, bx=o.bx, lw=o.lw, rx=bx+lw+36, ys=[0,33.4,78.1,111.5,144.9].map(v=>28+v*H), hs=[31.2,42.5,31.2,31.2,31.2].map(v=>v*H), W=o.w.map(v=>v*kw), cs=FV('cos',o.v);
  const svg=`<polygon class="e6 gr" points="${PT6(t)}"/>${HUG6(t,o.n,AT(3),6,.62,8,ps)}${WD6(t,o.n,o.wr||15,AT(0),'sT')}<polygon class="e6" points="${PT6(t)}"/>${VN6(t,9)}`;
  const fig=FG6(0,0,320,320,svg, BL6(t.side(s,15),A,{r:27,c:'sA',lit:[[1,2]]})+BL6(t.side(ps,15),pv,{r:27,c:'sB',lit:[[3,4],[e.p,e.p+1],[e.mp,e.mp+1]]})+BL6(t.side(qs,15),qv,{r:27,c:'sB',lit:[[3,4],[e.q,e.q+1],[e.mq,e.mq+1]]})+AY6(t,o.n,o.ad,o.v,[[3,4],[e.mc,e.mc+1]]));
  const l=(i,h,n,c='',z)=>RW6(bx,ys[i],lw,hs[i],c,n,h,z), r=(i,h,n,c='',z)=>RW6(rx,ys[i],W[i],hs[i],c,n,h,z), lh=(n,h)=>`<span class="lh" data-s="${n}">${h}</span>`, nt=(i,h,n)=>NT6(rx+W[i],ys[i]+hs[i]*.62,rx+W[i+1],ys[i+1]+hs[i+1]*.4,`<span class="nt62">${h}</span>`,n), tk=(c,h,a)=>TK6(c,h,a,a+1), pl='<span class="tmp6">＋</span>', g=(...x)=>`<span class="tmg6">${x.join('')}</span>`, ring=o.z?[0,0,0]:[e.t1,e.t2,e.v];
  return PG(o.head, `<div class="p6 y6p" style="left:24px;top:${o.top||76}px">${fig}<div class="hd6" style="left:${bx}px;top:-8px">余弦定理より</div>` + ys.map((y,i)=>`<span class="eq6" style="left:${rx-18}px;top:${y+hs[i]/2}px">＝</span>`).join('')
    + l(0,tk('sA',`${A}²`,1),1,'w') + r(0,g(TM6(1,tk('sB',`${pv}²`,e.p),e.c,ring[0],e.t2), lh(e.q,pl), TM6(2,lh(e.q,tk('sB',`${qv}²`,e.q)),e.c,ring[1],e.v), TM6(3,`${lh(e.m,'− 2')}${lh(e.mp,`${X6}${tk('sB',pv,e.mp)}`)}${lh(e.mq,`${X6}${tk('sB',qv,e.mq)}`)}${lh(e.mc,`${X6}${tk('sT',cs,e.mc)}`)}`,e.c,ring[2],e.r3)),e.p,'w',e.c)
    + l(1,`${A}²`,e.t1) + r(1,g(TM6(1,o.s2[0],e.t1), lh(e.t2,pl), TM6(2,lh(e.t2,o.s2[1]),e.t2), TM6(3,lh(e.v,`−&thinsp;${F1(KS6('2','1',e.k,'u'))}${X6}${F1(pv)}${X6}${F1(qv)}${X6}${FRC('1',KS6('2','1',e.k,'d'))}`),e.v)),e.t1,'',e.r3)
    + l(2,`${A}²`,e.r3) + r(2,g(TM6(1,o.s2[0],e.r3), pl, TM6(2,o.s2[1],e.r3), TM6(3,`− ${o.m}`,e.r3)),e.r3) + l(3,`${A}²`,e.r4) + r(3,o.sum,e.r4) + l(4,A,e.end,'a') + r(4,SQ(o.sum),e.end,'a')
    + (o.z?'':nt(0,`<b>項ごとに</b> 計算する<br>・2乗を 計算<br>・${cs} を 数字に`,e.t1)+nt(1,`− 2${V(ps)}${V(qs)} ${FV('cos',o.n)} を 計算`,e.r3)+nt(2,'たし算・ひき算を する',e.r4)+nt(3,'√ を つける',e.end))
    + `<div class="nb64 sv" data-s="${e.end}" style="left:${bx}px;top:${ys[4]+hs[4]+8}px">※ 本来は ${A} ＝ ±${SQ(o.sum)}。${A} ＞ 0 だから ${A} ＝ ${SQ(o.sum)}</div></div>`
    + B4(0,1,`${A} を 求めたい。<br>まず 何を 書く？`,44,420,'l') + N4(1,2,`左辺に <b>${A}²</b>`,44,420,'l') + B4(2,3,'右辺に 使う<br>2辺は どれ？',44,420,'l') + N4(3,e.p,`${o.v} を <b>はさむ 2辺</b><br>${pv} と ${qv}`,44,420,'l') + N4(e.p,e.c,RC6([null,e.p,e.q,e.mp,e.mq,e.mc],1),30,410,'l')
    + B4(e.c,e.t1,'右辺の 項は <b>3つ</b><br><b>それぞれ</b> 計算する',30,410,'l sm64')
    + (o.z?'':N4(e.t1,e.t2,`左辺は そのまま<br>1つ目：${pv}² ＝ <b>${o.s2[0]}</b>`,30,410,'l sm64')+N4(e.t2,e.v,`2つ目：${qv}² ＝ <b>${o.s2[1]}</b>`,30,410,'l sm64')+N4(e.v,e.k,`3つ目：<br>${cs} を 数字に`,30,410,'l sm64')+N4(e.k,e.r3,'上と 下で <b>約分</b>',44,420,'l')) + CN6(60,'短い',FRC('1','2'),e.v,e.v+1,760,o.cy||410) + B4(e.r3,e.r4,`かけ算が 全部 終わって<br><b>すっきり！</b>`,30,410,'l sm64')
    + N4(e.r4,e.end,'最後に <b>たす・ひく</b>',30,420,'l sm64') + B4(e.end,99,`${A} は 長さ<br>→ すぐ <b>${SQ(o.sum)}</b>`,44,420,'l'), Y6); };
const EX = Y6P({t:T6('ABC',22,116,100,60,41,2.3),n:'A',v:'60°',ad:27,p:['b','2'],q:['c','3'],s2:['4','9'],m:'6',sum:'7',bx:336,lw:80,kw:2.8,w:[162,162,120,64,64],
  e:{p:4,q:5,m:6,mp:7,mq:8,mc:9,c:10,t1:11,t2:12,v:13,k:14,r3:15,r4:16,end:17},
  head:`<div class="uh h5"><span class="ex5">例</span>　△${V('ABC')} で、${V('b')} ＝ 2，${V('c')} ＝ 3，${V('A')} ＝ 60° の とき、${V('a')} を 求めよ。</div>`});
const Q1 = Y6P({t:T6('CBA',16,92,102,27,60,2.35),n:'B',v:'60°',ad:24,wr:13,p:['a','4'],q:['c','1'],s2:['16','1'],m:'4',sum:'13',bx:356,lw:84,kw:1.9,w:[262,262,200,100,100],z:1,top:90,cy:420,
  e:{p:4,q:4,m:5,mp:5,mq:5,mc:5,c:6,t1:7,t2:7,v:7,k:8,r3:9,r4:10,end:11},
  head:ptag('プリント問題⑥-4'+UP('A'))+`<div class="uh p">△${V('ABC')} で、${V('a')} ＝ 4，${V('c')} ＝ 1，${V('B')} ＝ 60° の とき、${V('b')} を 求めよ。</div>`});
const todo = PG('', TODO([['プリントの続き',UP('No.19'),[[`⑥-4${UP('A')}`,'左辺は どの 辺？']]],['演習プリント','<em>あとで 提出</em>',[['演習18','余弦定理（辺）']]],['問題集','',[]]]));
DECK = {title:'⑥-4 余弦定理（辺を求める）', pages:[
  {name:'表紙', html:coverF(KK, '<span class="mk">余弦定理</span>', '辺を 求める', '公式は 図で 覚える', fpol('2辺と 角', '向かいの 辺', 'はさむ 2辺'), '左辺は 向かいの 辺')},
  {name:'余弦定理', html:PO}, {name:'角が 変わっても 同じ', html:CH64}, {name:'式を 立てる 練習 ⑴', html:F1S}, {name:'式を 立てる 練習 ⑵', html:F2S}, {name:'例', html:EX}, {name:'今から やること', html:todo}, {name:'⑥-4A', html:Q1}
]};
"""

D65 = r"""
const KK = GK + '　⑥-5';
const QQ = '？', CA = n => FV('cos',n);
/* 公式は ⑥-4 と 同じ。求める 角に 着目 → 向かいの 辺を 左辺に */
const PO5 = (()=>{ const t=T6('ABC',56,100,122,40,57,2.4), w=(x,y,c,s,h)=>`<div class="lb6 ${c} sv" data-s="${s}" style="left:${x}px;top:${y}px">${h}</div>`;
  const svg=`<polygon class="e6 pk" points="${PT6(t)}"/>${HUG6(t,'A',AT(3))}${WD6(t,'A',26,AT(1),'sT')}<polygon class="e6" points="${PT6(t)}"/>${ST6(t,'A',44,25,AT(1))}${VN6(t)}`;
  return PG(`<div class="ukey pt">公式は ⑥-4 と <b>同じ</b></div>`, FG6(20,124,520,330,svg, BL6(t.side('b',17),V('b'),{r:32,c:'sB',lit:[[3,99]]})+BL6(t.side('c',17),V('c'),{r:32,c:'sB',lit:[[3,99]]})+BL6(t.side('a',18),V('a'),{r:32,c:'sA',lit:[[2,99]]})+w(70,40,'sB',3,'右辺')+w(430,40,'sA',2,'左辺'))
    + `<div class="fc6 yc6" style="left:560px;top:176px;width:590px;height:150px"><h4>余弦定理</h4><div><span class="lh" data-s="2"><b class="ft6 sA">${V('a')}²</b> ＝</span><span class="lh" data-s="3"><b class="ft6 sB">${V('b')}²</b> ＋ <b class="ft6 sB">${V('c')}²</b> − 2<b class="ft6 sB">${V('b')}${V('c')}</b> <b class="ft6 sT">${CA('A')}</b></span></div></div><div class="wy6 lh" style="top:344px" data-s="4">${RC6()}</div>`
    + B4(0,1,`角 ${V('A')} を 求めたい。<br>左辺は どの 辺？`,600,356,'l') + N4(1,2,'<b>求める 角</b> に 着目 ★',600,356,'l') + N4(2,3,'<b>向かいの 辺</b> → 左辺',600,356,'l') + N4(3,4,'<b>はさむ 2辺</b> → 右辺',600,356,'l') + B4(4,99,'左辺は <b>求める 角</b> の 向かい！',600,446,'l'), Y6); })();
/* 立式だけの 練習：求める 角 → 向かいの 辺 → 左辺 → はさむ 2辺 → 右辺 */
const YA = o => { const t=o.t, [ps,pv]=o.p, [qs,qv]=o.q, s=o.n.toLowerCase();
  const svg=`<polygon class="e6 gr" points="${PT6(t)}"/>${HUG6(t,o.n,AT(3),7,.62,8,ps)}${WD6(t,o.n,15,AT(0),'sT')}<polygon class="e6" points="${PT6(t)}"/>${VN6(t,9)}`;
  return PG(`<div class="uh">角 <b class="x9">${V(o.n)}</b> を 求めたい</div>${RN6(o.no)}`, FG6(20,110,500,410,svg, BL6(t.side(s,17),o.v,{r:32,c:'sA',lit:[[1,2]]})+[o.p,o.q].map(([m,v])=>BL6(t.side(m,17),v,{r:32,c:'sB',lit:[[3,99]]})).join('')+AY6(t,o.n,o.ad,QQ,[[0,2],[5,99]]))
    + `<div class="eqs6 ey6"><span class="lh" data-s="1"><b class="ft6 sA">${o.v}²</b> ＝</span><span class="lh" data-s="4"><b class="ft6 sB">${pv}²</b> ＋ <b class="ft6 sB">${qv}²</b></span><span class="lh" data-s="5">− 2 × <b class="ft6 sB">${pv}</b> × <b class="ft6 sB">${qv}</b> × <b class="ft6 sT">${CA(o.n)}</b></span></div>`
    + B4(0,1,'左辺は どの 辺？',600,280,'l') + N4(1,2,`${V(o.n)} の <b>向かいの 辺</b> → ${o.v}²`,600,280,'l') + B4(2,3,'右辺に 使う 2辺は どれ？',600,280,'l') + N4(3,4,`${V(o.n)} を <b>はさむ 2辺</b>`,600,280,'l') + N4(4,6,RC6([null,4,4,5,5,5],1),600,280,'l') + B4(6,99,o.last,600,280,'l'), Y6); };
const A1S = YA({no:'⑴',t:T6('ABC',22,96,100,21.8,120,2.9),n:'B',v:'7',ad:20,p:['a','3'],q:['c','5'],last:'左辺は <b>求める 角</b> の 向かい'});
const A2S = YA({no:'⑵',t:T6('BCA',34,108,100,38.2,60,3),n:'C',v:'7',ad:26,p:['a','8'],q:['b','5'],last:`わからないのは <b>${CA('C')} だけ</b>`});
/* 途中式：プリントの 6つの 枠。項は 4つ（左辺の 数＝紫）。e＝番 {p,q:2乗, m:− 2×辺×辺, mc:cos, c:色, l2,a2,t2:2行目, ask:発問, w:まちがい 2つ, r3,k3:移項, r4, r5, k:約分, askA:発問, end} */
const A5P = o => { const t=o.t, H=2.25, kw=o.kw, s=o.n.toLowerCase(), [ps,pv]=o.p, [qs,qv]=o.q, e=o.e, bx=o.bx, lw=o.lw, rx=bx+lw+36, ys=[0,33.4,66.8,100.2,133.6,178.3].map(v=>28+v*H), hs=[31.2,31.2,31.2,31.2,42.5,31.2].map(v=>v*H), W=o.w.map(v=>v*kw), cs=CA(o.n), big=`${o.m}&thinsp;${cs}`;
  const svg=`<polygon class="e6 gr" points="${PT6(t)}"/>${HUG6(t,o.n,AT(2),6,.62,8,ps)}${WD6(t,o.n,o.wr||15,AT(0),'sT')}<polygon class="e6" points="${PT6(t)}"/>${VN6(t,9)}`;
  const fig=FG6(0,0,320,320,svg, BL6(t.side(s,15),o.v,{r:27,c:'sA',lit:[[1,2]]})+BL6(t.side(ps,15),pv,{r:27,c:'sB',lit:[[2,3],[e.p,e.p+1],[e.m,e.m+1]]})+BL6(t.side(qs,15),qv,{r:27,c:'sB',lit:[[2,3],[e.q,e.q+1],[e.m,e.m+1]]})+AY6(t,o.n,o.ad,QQ,[[0,2],[e.mc,e.mc+1]]));
  const l=(i,h,n,c='',z)=>RW6(bx,ys[i],lw,hs[i],c,n,h,z), r=(i,h,n,c='',z)=>RW6(rx,ys[i],W[i],hs[i],c,n,h,z), lh=(n,h)=>`<span class="lh" data-s="${n}">${h}</span>`, nt=(i,h,n)=>NT6(rx+W[i],ys[i]+hs[i]*.62,rx+W[i+1],ys[i+1]+hs[i+1]*.4,`<span class="nt62">${h}</span>`,n), tk=(c,h,a)=>TK6(c,h,a,a+1), pl='<span class="tmp6">＋</span>', g=(...x)=>`<span class="tmg6">${x.join('')}</span>`, sq2=x=>x.includes('<')?`(${x})²`:`${x}²`;
  /* 両辺を m で わる：cos の 行の 両辺の 下に 「／m」を 一時的に 付ける（v）→ 左の m どうしが 消える（x）→ 次の 行（r5）へ 飛んだら なくなる（先生の 指示） */
  const ov=(up,dn)=>`<span class="dv5 gwv" data-wa="${e.v}" data-wb="${e.r5+1}"><span class="up5">${up}</span><i></i><span class="dn5">${dn}</span></span>`, st=`<i class="lh" data-s="${e.x}"></i>`, jm=e.j?`<span class="jm5">${o.m}<i class="gwv" data-wa="${e.j}" data-wb="${e.v}"></i></span>&thinsp;${cs}`:big;
  return PG(o.head, `<div class="p6 y6p a5p${o.z?' z5':''}" style="left:24px;top:${o.top||72}px">${fig}<div class="hd6" style="left:${bx}px;top:-8px">余弦定理より</div>` + ys.map((y,i)=>`<span class="eq6" style="left:${rx-18}px;top:${y+hs[i]/2}px">＝</span>`).join('')
    + l(0,TM6(4,tk('sA',sq2(o.v),1),e.c,o.z?0:e.l2,e.a2),1,'w') + r(0,g(TM6(1,tk('sB',sq2(pv),e.p),e.c,o.z?0:e.a2,e.t2), lh(e.q,pl), TM6(2,lh(e.q,tk('sB',sq2(qv),e.q)),e.c,o.z?0:e.a2,e.t2), TM6(3,`${lh(e.m,`− 2${X6}${tk('sB',pv,e.m)}${X6}${tk('sB',qv,e.m)}`)}${lh(e.mc,`${X6}${tk('sT',cs,e.mc)}`)}`,e.c,o.z?0:e.t2,e.ask)),e.p,'w',e.c)
    + l(1,SK6('k',TM6(4,o.s1,e.l2)),e.l2) + r(1,g(TM6(1,o.s2[0],e.a2),pl,TM6(2,o.s2[1],e.a2),SK6('c',lh(e.t2,TM6(3,`− ${big}`,e.t2,o.z?0:e.w,e.r3)))),e.a2,'',e.ask)
    + l(2,FL6('c',TM6(3,big,e.r3)),e.r3) + r(2,g(TM6(1,o.s2[0],e.r3),pl,TM6(2,o.s2[1],e.r3),e.k3===e.r3?FL6('k',TM6(4,`− ${o.s1}`,e.r3),.6):FL6('k',TM6(4,`− ${o.s1}`,e.k3),0,'',e.k3)),e.r3,'',e.r4)
    + l(3,TM6(3,jm,e.r4)+ov(`<b class="ks6 k1">${o.m}${st}</b>&thinsp;${SK6('x',cs)}`,`<b class="ks6 k1">${o.m}${st}</b>`),e.r4) + r(3,o.r4+ov(SK6('n',o.r4),SK6('d',o.m)),e.r4) + l(4,FL6('x',cs),e.r5) + r(4,`${FRC(FL6('n',KS6(o.f[0],'1',e.k,'u'),.2),FL6('d',`${KS6(o.f[1],o.f[2],e.k,'d')}${o.f[3]?'&ensp;'+o.f[3]:''}`,.4))}${lh(e.k,`&thinsp;＝&thinsp;${o.val}`)}`,e.r5,'',e.askA) + l(5,V(o.n),e.end,'a') + r(5,o.ans,e.end,'a')
    + (o.z?'':nt(0,'<b>それぞれ</b> 計算する',e.l2)+nt(1,`${o.s1} と − ${big} を<br>移項する`,e.r3)+nt(2,'たし算・ひき算',e.r4)+nt(3,`両辺を ${o.m} で わる`,e.v)+nt(4,'三角比の表（⑤-4）から',e.end)) + '</div>'
    + B4(0,1,`角 ${V(o.n)} を 求めたい。<br>左辺は どの 辺？`,30,420,'l sm64') + N4(1,2,`${V(o.n)} の <b>向かい</b><br>→ ${sq2(o.v)}`,44,420,'l') + N4(2,e.p,`${V(o.n)} を <b>はさむ 2辺</b><br>${pv} と ${qv}`,44,420,'l') + N4(e.p,e.c,RC6([null,e.p,e.q,e.m,e.m,e.mc],1),30,410,'l')
    + B4(e.c,e.l2,'項は 全部で <b>4つ</b><br><b>それぞれ</b> 計算する',30,410,'l sm64')
    + (o.z?'':N4(e.l2,e.a2,`左辺：${o.v}² ＝ <b>${o.s1}</b>`,30,410,'l sm64')+N4(e.a2,e.t2,'右辺の 2乗も 計算',30,410,'l sm64')+N4(e.t2,e.ask,`2 × ${pv} × ${qv} ＝ <b>${o.m}</b><br>${cs} は そのまま`,30,410,'l sm64')+B4(e.ask,e.w,`${cs} ＝ の 形に。<br>何を 移項する？`,30,410,'l sm64')+`<div class="ng5 s5 gwv" data-wa="${e.w}" data-wb="${e.r3}" style="left:30px;top:404px"><b>×</b><span>− ${o.m} <em>だけ</em> 移項<small>− ${big} で ひとかたまり</small></span></div><div class="ng5 s5 gwv" data-wa="${e.w}" data-wb="${e.r3}" style="left:30px;top:482px"><b>×</b><span>73 − ${big} ＝ 25&thinsp;${cs}<small>73 に ${cs} は ついて いない</small></span></div>`+N4(e.r3,e.k3,`<b>ひとかたまり</b> で 左へ<br>→ ＋${big}`,30,410,'l sm64')+N4(e.k3,e.r4,`${o.s1} は 右へ<br>→ <b>− ${o.s1}</b>`,30,410,'l sm64')+B4(e.j,e.v,`${cs} だけに したい<br>→ <b>${o.m} ×</b> が じゃま！`,30,410,'l sm64')+N4(e.v,e.x,`両辺を <b>${o.m} で わる</b>`,30,420,'l sm64')+N4(e.x,e.r5,`<b>${o.m} と ${o.m}</b> が 消える<br>→ ${cs} だけ`,30,410,'l sm64')+N4(e.k,e.askA,'<b>約分</b>',44,420,'l'))
    + (o.z?'':B4(e.askA,e.end,`${FN('cos')} が ${o.val} に<br>なる 角は？`,30,410,'l sm64')) + `<div class="ca5">${CN6(o.ang[0],o.ang[1],o.val,e.end,99,20,414)}</div>`, Y6); };
const EX5 = A5P({t:T6('ABC',34,118,46,60,81.8,2.3),n:'A',v:'7',ad:22,p:['b','8'],q:['c','3'],s1:'49',s2:['64','9'],m:'48',r4:'24',f:['24','48','2'],val:FRC('1','2'),ang:[60,'短い'],ans:'60°',bx:312,lw:132,kw:2.95,w:[144,144,144,80,80,80],
  e:{p:3,q:4,m:5,mc:6,c:7,l2:8,a2:9,t2:10,ask:11,w:12,r3:13,k3:14,r4:15,j:16,v:17,x:18,r5:19,k:20,askA:21,end:22},
  head:`<div class="uh h5"><span class="ex5">例</span>　△${V('ABC')} で、${V('a')} ＝ 7，${V('b')} ＝ 8，${V('c')} ＝ 3 の とき、${V('A')} を 求めよ。</div>`});
const Q5 = A5P({t:T6('ABC',19,112,92,26.6,108.4,2.35),n:'C',v:SQ('5'),ad:20,wr:13,p:['a',SQ('2')],q:['b','3'],s1:'5',s2:['2','9'],m:`6${SQ('2')}`,r4:'6',f:['6','6','1',SQ('2')],val:FRC('1',SQ('2')),ang:[45,'中くらい'],ans:'45°',bx:356,lw:170,kw:2.15,w:[236,236,236,120,100,100],z:1,top:86,
  e:{p:3,q:3,m:4,mc:4,c:5,l2:6,a2:6,t2:6,ask:7,r3:7,k3:7,r4:8,v:9,x:9,r5:10,k:11,askA:12,end:12},
  head:ptag('プリント問題⑥-5'+UP('A'))+`<div class="uh p">△${V('ABC')} で、${V('a')} ＝ ${SQ('2')}，${V('b')} ＝ 3，${V('c')} ＝ ${SQ('5')} の とき、${V('C')} を 求めよ。</div>`});
const todo = PG('', TODO([['プリントの続き',UP('No.20'),[[`⑥-5${UP('A')}`,'左辺は どの 辺？']]],['演習プリント','<em>あとで 提出</em>',[['演習19','余弦定理（角）']]],['問題集','',[]]]));
DECK = {title:'⑥-5 余弦定理（角を求める）', pages:[
  {name:'表紙', html:coverF(KK, '<span class="mk">余弦定理</span>', '角を 求める', '左辺は 求める 角の 向かい', fpol('3つの 辺', '角', '余弦定理'), '求める 角に 着目')},
  {name:'左辺は どの 辺？', html:PO5}, {name:'式を 立てる 練習 ⑴', html:A1S}, {name:'式を 立てる 練習 ⑵', html:A2S}, {name:'例', html:EX5}, {name:'今から やること', html:todo}, {name:'⑥-5A', html:Q5}
]};
"""

# ⑥-6 使い分け（プリント No.21）：① 直角三角形？ → 三角比。ちがえば ② 見ている もの（わかっている 値＋求める 値）が 2辺と2角 → 正弦／3辺と1角 → 余弦。式を 立てる まで（先生の 指示）
D66 = r"""
const KK = GK + '　⑥-6', NM66 = ['三角比','正弦定理','余弦定理'];
/* 直角の 印 */
const RA66 = (t,n,d=11) => { const v=t.P[n], [a,b]=t.ot(n).map(m=>_U(_V(v,t.P[m]))), q=(x,y)=>_p([v[0]+a[0]*x*d+b[0]*y*d,v[1]+a[1]*x*d+b[1]*y*d]); return `<path class="ra66" d="M${q(1,0)}L${q(1,1)}L${q(0,1)}"/>`; };
/* 見分け方：プリントの 上の 枠 */
const FLOW = (()=>{ const ar=(d,c,s)=>`<svg class="ar66 ${c} sv" data-s="${s}" width="1184" height="560" viewBox="0 0 1184 560"><path d="${d}"/></svg>`;
  const go=(y,c,lab,nm,rf,s,fig)=>ar(`M352 ${y+44}H578M566 ${y+34}L580 ${y+44}L566 ${y+54}`,c,s)+`<div class="lb66 ${c} sv" data-s="${s}" style="top:${y}px">${lab}</div><div class="rs66 ${c} sv" data-s="${s}" style="top:${y}px">${nm}<small>参考：${rf}</small></div><svg class="fg66 ${c} sv" data-s="${s}" style="top:${y-8}px" width="190" height="106" viewBox="0 0 190 106">${fig}</svg>`;
  const tr=(sd,an)=>{ const t=T6('ABC',30,94,130,50,55); return `<polygon class="bg" points="${PT6(t)}"/>${an.map(n=>WD6(t,n,30)).join('')}<polygon class="e6" points="${PT6(t)}"/>${sd.map(([p,q])=>`<path class="sd" d="M${_p(t.P[p])}L${_p(t.P[q])}"/>`).join('')}`; }, r=T6('ACB',24,94,142,30,90);
  return PG(`<div class="uh">どれを 使う？ <b class="x9">2回</b> 確かめる だけ</div>`, `<div class="q66" style="top:96px;height:88px"><b>① <span class="sR66">直角三角形</span>？</b></div>`
    + go(96,'g66',"はい",'三角比','③-1(辺)・③-2(角)',1,`<polygon class="bg" points="${PT6(r)}"/>${WD6(r,'A',34)}<polygon class="e6" points="${PT6(r)}"/>${RA66(r,'C',15)}`)
    + ar('M196 190V246M186 234L196 248L206 234','n66',2) + `<div class="no66 sv" data-s="2">いいえ</div><div class="q66 sv" data-s="2" style="top:256px;height:226px"><b>② 見ている ものは？</b><span class="lh" data-s="3">わかっている 値</span><span class="lh" data-s="3">＋ <em>求める 値</em></span></div>`
    + go(264,'s66','2辺と 2角','正弦定理','⑥-2・⑥-3(外接円)',4,tr(['BC','CA'],['A','B'])) + go(386,'c66','3辺と 1角','余弦定理','⑥-4(辺)・⑥-5(角)',5,tr(['AB','BC','CA'],['A'])), 'uq6'); })();
/* 1問：f＝求める もの、L＝図に ある 値、k＝r 三角比・s 正弦・c 余弦。左＝図、右＝どれを 使う（○）→ 数える → 式 */
const SEL = o => { const t=o.t, K='rsc'.indexOf(o.k), key=Object.keys(o.L), isA=n=>/[A-C]/.test(n), ang=key.filter(isA), sd=key.filter(n=>!isA(n)), fA=isA(o.f), N=ang[0], opp=N.toLowerCase();
  const sh=n=>/^[a-c]$/.test(o.L[n])?V(o.L[n]):o.L[n], col=n=>o.k==='s'?'s'+n.toUpperCase():o.k==='r'?'sB':isA(n)?'sT':n===opp?'sA':'sB';
  const e=o.k==='r'?{kn:3,fd:3,l:4,r:5}:{kn:2,fd:3,l:6,r:7,c:8}, W=n=>{ const c=n===o.f?[e.fd,e.fd+1]:[e.kn,e.kn+1]; const u=o.k==='r'?[isA(n)?e.l:e.r,99]:o.k==='s'?[n.toUpperCase()===o.f.toUpperCase()?6:7,99]:[isA(n)?8:n===opp?6:7,99]; return [c,u]; };
  const svg=`<polygon class="e6 gr" points="${PT6(t)}"/>${o.k==='s'?ang.map(n=>DB6(t,n,AT(n===o.f.toUpperCase()?6:7),.1,.62,8)).join(''):''}${o.k==='c'?HUG6(t,N,AT(7),7,.62,8):''}${ang.map(n=>WD6(t,n,15,AT(0),col(n))).join('')}<polygon class="e6" points="${PT6(t)}"/>${o.ra?RA66(t,o.ra,20):''}${VN6(t,9)}`;
  const fig=FG6(20,84,520,350,svg, sd.map(n=>BL6(t.side(n,16),sh(n),{r:31,c:col(n),lit:W(n)})).join('')+ang.map(n=>{ const p=t.at(n,o.d[n]); return AG6(p,sh(n),'sx '+col(n))+W(n).map(([a,b])=>AG6(p,sh(n),'sx on '+col(n),AT(a,b))).join(''); }).join(''));
  const chip=n=>`<i class="cp66 ${n===o.f?'fd':''} lh" data-s="${n===o.f?3:2}">${sh(n)}</i>`, ord=a=>a.filter(n=>n!==o.f).concat(a.filter(n=>n===o.f)), cnt=o.k==='s'?'2辺と 2角':'3辺と 1角';
  const B=(c,h)=>`<b class="ft6 ${c}">${h}</b>`, L=(s,h)=>`<span class="lh" data-s="${s}">${h}</span>`, big=n=>n.toUpperCase(), fr=n=>B('s'+n,FRC(sh(n.toLowerCase()),FV('sin',sh(n))));
  let eq; if(o.k==='r') eq=L(4,B('sB',FV(o.fn,sh(N)))+' ＝')+L(5,FRC(sh(o.up),sh(o.dn)));
  else if(o.k==='s'){ const n=big(o.f), m=ang.find(x=>x!==n); eq=L(6,fr(n)+' ＝')+L(7,fr(m)); }
  else { const [p,q]=o.pq, cs=FV('cos',fA?N:sh(N)); eq=L(6,`${B('sA',sh(opp)+'²')} ＝`)+L(7,`${B('sB',sh(p)+'²')} ＋ ${B('sB',sh(q)+'²')}`)+L(8,`− 2 × ${B('sB',sh(p))} × ${B('sB',sh(q))} × ${B('sT',cs)}`); }
  const X=44, Y=452, who=fA?`角 ${V(o.f)}`:V(o.f);
  const notes=B4(0,1,'① <b>直角三角形</b>？',X,Y,'l')+(o.k==='r'
    ? N4(1,2,'直角が ある → <b>三角比</b>',X,Y,'l')+B4(2,3,`${sh(N)} から 見て、<br>${o.ask}`,X,Y,'l')+N4(3,4,o.ans,X,Y,'l')+N4(4,5,`<b>${o.say}</b>`,X,Y,'l')
    : B4(1,2,'いいえ → ② <b>見ている もの</b>は？',X,Y,'l')+N4(2,3,'<b>わかっている 値</b> を 数える',X,Y,'l')+N4(3,4,`<b>求める 値</b> ${who} も 数える`,X,Y,'l')+N4(4,5,`<b>${cnt}</b> → ${NM66[K]}`,X,Y,'l')
      +(o.k==='s'?B4(5,6,'<b>向かい合う</b> セットは？',X,Y,'l')+N4(6,7,`求める セット：${sh(o.f)} と ${sh(big(o.f))}`,X,Y,'l'):B4(5,6,'<b>左辺</b>は どの 辺？',X,Y,'l')+N4(6,7,`角の <b>向かいの 辺</b> → 左辺`,X,Y,'l')+N4(7,8,'<b>はさむ 2辺</b> → 右辺',X,Y,'l')))+(o.last?B4(o.k==='c'?8:o.k==='s'?7:5,99,o.last,X,Y,'l'):'');
  return PG((o.tag?ptag('プリント問題⑥-6'+UP('A'))+`<div class="uh p">${o.no}　`:`<div class="uh h5"><span class="ex5">例</span>　${o.no}　`)+`<b class="x9">${who}</b> を 求める 式を 立てよ。</div>`, fig
    + `<div class="ch66">${NM66.map((n,i)=>`<span>${n}${i===K?`<i class="sv" data-s="${K?4:1}"></i>`:''}</span>`).join('')}</div>`
    + (K?`<div class="ct66 sv" data-s="1"><div><b>辺</b>${ord(sd).map(chip).join('')}</div><div><b>角</b>${ord(ang).map(chip).join('')}</div><em class="lh" data-s="4">${cnt}</em></div>`:`<div class="ct66 sv" data-s="1"><strong>${UP('①')} で 決まり！</strong></div>`)
    + `<div class="eqs6 e66 k66${o.k}">${eq}</div>` + notes, 'uq6 '+(o.k==='c'?'yo6':'')); };
const E1 = SEL({no:'⑴',k:'r',f:'a',t:T6('ACB',24,112,150,32,90,2.1),ra:'C',L:{A:'35°',c:'10',a:'a'},d:{A:34},fn:'sin',up:'a',dn:'c',ask:`10 と ${V('a')} は どこの 辺？`,ans:`10 は <b>斜め</b>、${V('a')} は <b>縦</b>`,say:`斜め分の 縦 → ${FN('sin')}`,last:'式が 立ったら <b>おしまい</b>！'});
const E2 = SEL({no:'⑵',k:'s',f:'b',t:T6('BCA',36,106,92,45,75,2.5),L:{A:'60°',B:'45°',a:'6',b:'b'},d:{A:26,B:32},last:'2セットを <b>「＝」で 結ぶ</b>'});
const E3 = SEL({no:'⑶',k:'c',f:'c',t:T6('CAB',36,104,116,60,38.2,2.4),L:{C:'60°',b:'8',a:'5',c:'c'},d:{C:28},pq:['b','a'],last:'3辺と 1角 → <b>余弦定理</b>！'});
const E4 = SEL({no:'⑷',k:'c',f:'B',t:T6('ABC',20,96,172,21.8,60,2.1),L:{B:'？',c:'8',a:'3',b:'7'},d:{B:26},pq:['c','a'],last:'角を 求める ときも <b>3辺と 1角</b>'});
const A1 = SEL({tag:1,no:'⑴',k:'c',f:'A',t:T6('CAB',30,120,64,38.2,120,2.3),L:{A:'？',b:'3',c:'5',a:'7'},d:{A:21},pq:['b','c']});
const A2 = SEL({tag:1,no:'⑵',k:'r',f:'b',t:T6('CBA',60,122,92,90,48,2.1),ra:'C',L:{B:'50°',a:'6',b:'b'},d:{B:32},fn:'tan',up:'b',dn:'a',ask:`6 と ${V('b')} は どこの 辺？`,ans:`6 は <b>横</b>、${V('b')} は <b>縦</b>`,say:`横分の 縦 → ${FN('tan')}`});
const A3 = SEL({tag:1,no:'⑶',k:'s',f:'c',t:T6('CBA',28,98,144,45,30,2.3),L:{C:'45°',B:'30°',b:'4',c:'c'},d:{C:30,B:36}});
const A4 = SEL({tag:1,no:'⑷',k:'c',f:'b',t:T6('ABC',26,104,104,23.4,120,2.4),L:{B:'120°',c:'6',a:'4',b:'b'},d:{B:22},pq:['c','a']});
const todo = PG('', TODO([['プリントの続き',UP('No.21'),[[`⑥-6${UP('A')}`,'どれを 使う？ 式だけ']]],['問題集','',[]]]));
DECK = {title:'⑥-6 正弦定理と余弦定理の使い分け', pages:[
  {name:'表紙', html:coverF(KK, '正弦・余弦定理の<br><span class="mk">使い分け</span>', '直角三角形の ときは 三角比', '見ている ものを 数える', fpol('見ている もの', '使う 式', '数える'), '辺と 角の 数で 決まる')},
  {name:'見分け方', html:FLOW}, {name:'例 ⑴', html:E1}, {name:'例 ⑵', html:E2}, {name:'例 ⑶', html:E3}, {name:'例 ⑷', html:E4}, {name:'今から やること', html:todo}, {name:'⑥-6A ⑴', html:A1}, {name:'⑥-6A ⑵', html:A2}, {name:'⑥-6A ⑶', html:A3}, {name:'⑥-6A ⑷', html:A4}
]};
"""
