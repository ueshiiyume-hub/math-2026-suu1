"""学年末考査まで ⑥（No.16〜20）：正弦定理と余弦定理 の デッキ（2027-01-01〜）
いちばん 大事な こと：公式は 文字では なく 図で 覚える（どの 角・どの 辺を 使うか 図で 選ぶ）。計算中も 左の 図は 消さない。
GEO6＝⑥ の 共通の 部品（三角形 T6・★・はさむ 2辺の 帯 HUG6・丸 BL6・途中式の 枠 RW6・手順の 矢印 NT6・約分 KS6・縦の 長さの めやす UN6）。
座標は 非公開の make_seigen.py（T3・hug・steps）と 同じ pt × 倍率 k。答えは 解答ページ（kaitou_nogk6.py）と 同じ"""
from decks_gk3 import COMMON, END

def add(decks):
    decks['6-1_三角形の面積'] = ('⑥-1 三角形の面積', COMMON + GEO6 + D61 + END)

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
