"""学年末考査まで ⑤（No.10〜15。12/31 に ⑤-2 の プリントが 2ページに）：⑤-1・⑤-2 三角比の拡張 の デッキ（2026-12-31。⑤-1 と ⑤-2 は 1つの スライド、間に 区切りの ページ＝先生の 指示）
いちばん 大事な こと：⑤-1＝sin は 縦・cos は 横・tan は 傾き、⑤-2＝点P の 場所を 見れば 決まる。
円の 図は UC（点P が 番ごとに 円の 上を 動く）、⑤-2 の 枠は PM（プリントの 1段と 同じ 形、座標は プリントの pdf の pt）。答えは 解答ページ（kaitou_nogk5.py）と 同じ"""
from decks_gk3 import COMMON, END

def add(decks):
    decks['5-1_三角比の拡張'] = ('⑤-1・⑤-2 三角比の拡張', COMMON + UCJS + D51 + D52 + END)

UCJS = r'''
const TH = '<i class="v">θ</i>', FT = f => `<span class="ftn">${FN(f)}&thinsp;${TH}</span>`, NM5 = {sin:'縦',cos:'横',tan:'傾き'};
const N4 = (a,b,t,x,y,c='') => W1(a,b,t,`left:${x}px;top:${y}px`,'n4 '+c), B4 = (a,b,t,x,y,c='') => W1(a,b,t,`left:${x}px;top:${y}px`,'n4 box '+c);
/* 半径 1 の 円。点P は ang＝[[番, 角度], …] の 角度へ 円の 上を 動く（ucRun）
   o＝{W, H（svg の 大きさ）, cx, cy, R, x, y, ang, tat・yok・line＝[出す 番, 消す 番]（縦・横・傾きの 線、なければ 出さない）, r1（半径の「1」）, lt・ly（縦・横の 線の 名前）, lab（角の 名前）, la（角の 名前の 向き。なければ 自動）, one（1・−1 の めもり）, xy（軸の 先の 矢印）, sq（直角の 印）, dot（縦の 点線と 直角の 印＝cos の とき 直角三角形が 見える ように。先生の 指示）} */
const UCT = {縦:'縦',横:'横'}, uTX = t => /^(sin|cos)$/.test(t) ? `<tspan class="rm">${t}</tspan><tspan dx="4">θ</tspan>` : t;
const UC = o => { const {W,H,cx,cy,R}=o, G=(v,h)=>{ if(!v) return ''; const a=AT(...v); return `<g class="${a.c}"${a.t}>${h}</g>`; }, e=o.ext||R+34, L=(x1,y1,x2,y2,c)=>`<line class="${c}" x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}"/>`;
  return `<svg class="uc5 ${o.cls||''}" data-uc="${o.ang.map(a=>a.join(':')).join(',')}" data-g="${[cx,cy,R,o.la??'',o.line?1:0].join(',')}" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" style="left:${o.x||0}px;top:${o.y||0}px">
  <path class="u-arc"/><circle class="u-c" cx="${cx}" cy="${cy}" r="${R}"/>${L(cx-e,cy,cx+e-6,cy,'u-ax')}${L(cx,cy+e,cx,cy-e+6,'u-ax')}<path class="u-ah" d="M${cx+e} ${cy}l-13 -6v12ZM${cx} ${cy-e}l-6 13h12Z"/>
  ${o.one?`<text class="u-n" x="${cx+R+10}" y="${cy+17}">1</text><text class="u-n" x="${cx-R-18}" y="${cy+20}">−1</text><text class="u-n" x="${cx+16}" y="${cy-R-12}">1</text><text class="u-n" x="${cx+25}" y="${cy+R+15}">−1</text>`:''}
  ${G(o.line,'<line class="u-line"/>')}${o.sq?G(o.tat,'<path class="u-sq"/>'):''}${G(o.yok,'<line class="u-yok"/>'+(o.ly?`<text class="u-ty">${uTX(o.ly)}</text>`:''))}${o.dot?'<line class="u-dot"/><path class="u-sq"/>':''}${G(o.tat,'<line class="u-tat"/>'+(o.lt?`<text class="u-tt">${uTX(o.lt)}</text>`:''))}
  <line class="u-r"/>${o.r1?'<text class="u-t1">1</text>':''}<text class="u-th${o.lab==='θ'?' it':''}">${o.lab||''}</text><circle class="u-p" r="${o.pr||9}"/><text class="u-tp">P</text></svg>`; };
const ucSet = (s,d) => { const [cx,cy,R,la,ln]=s.dataset.g.split(',').map((v,i)=>i===3&&v===''?null:+v), q=c=>s.querySelector('.'+c), A=(e,o)=>{ if(e) for(const k in o) e.setAttribute(k,o[k]); }; s._d=d;
  const m=((d%360)+360)%360, t=d*Math.PI/180, c=Math.cos(t), n=Math.sin(t), X=cx+R*c, Y=cy-R*n, sx=c<-1e-6?-1:1, sy=n<-1e-6?-1:1, big=R>150;
  const ar=R*(R>150?.2:.25), rad=v=>v*Math.PI/180; A(q('u-arc'),{d:m<.5&&d<1?'M0 0':`M${cx} ${cy}L${cx+ar} ${cy}A${ar} ${ar} 0 ${m>180?1:0} 0 ${cx+ar*Math.cos(t)} ${cy-ar*n}Z`});
  const lt=la!=null?la:Math.min(m/2,m<=90?45:62), lr=ar+(/°/.test(q('u-th').textContent)?40:big?26:30); A(q('u-th'),{x:cx+lr*Math.cos(rad(lt)),y:cy-lr*Math.sin(rad(lt))-(m<1&&la==null?28:0)});
  A(q('u-r'),{x1:cx,y1:cy,x2:X,y2:Y}); A(q('u-p'),{cx:X,cy:Y}); A(q('u-tp'),{x:cx+(R+27)*Math.cos(t+(Math.abs(n)<.05?.2*sx:Math.abs(c)<.05?.2*sy:ln?26/(R+27):0)),y:cy-(R+27)*Math.sin(t+(Math.abs(n)<.05?.2*sx:Math.abs(c)<.05?.2*sy:ln?26/(R+27):0))});
  A(q('u-tat'),{x1:X,y1:cy,x2:X,y2:Y}); A(q('u-dot'),{x1:X,y1:cy,x2:X,y2:Y}); A(q('u-yok'),{x1:cx,y1:cy,x2:X,y2:cy}); A(q('u-line'),{x1:cx-1.24*R*c,y1:cy+1.24*R*n,x2:cx+1.24*R*c,y2:cy-1.24*R*n});
  const k=Math.min(18,Math.abs(R*c)*.5,Math.abs(R*n)*.5); A(q('u-sq'),{d:`M${X-sx*k} ${cy}v${-sy*k}h${sx*k}`});
  A(q('u-tt'),{x:X+sx*8,y:(Y+cy)/2,style:`text-anchor:${sx>0?'start':'end'}`}); A(q('u-ty'),{x:(X+cx)/2,y:cy+sy*(big?24:22)});
  A(q('u-t1'),{x:(cx+X)/2-sx*20*Math.abs(n),y:(cy+Y)/2-sy*20*Math.abs(c)-4}); };
/* 今の 番の 角度へ。同じ ページで 進んだ ときだけ 動かす（もどる・ページを ひらく ときは すぐ 置く） */
/* 坂：長さ 1 の 坂を 人が 登る。ang＝[[番, 角度, 登った わりあい 0〜1], …]：角度が 変わると 坂が 回る、わりあいが 変わると 人が 登って 縦・横の 線が のびる。cs＝登る 番、gh＝前の 坂の 角度（うすく 残す） */
const HO = {L:280,x:592,y:372}, HL = (ang,cs,gh) => { const {L,x,y}=HO, g=gh*Math.PI/180, X=x+L*Math.cos(g), Y=y-L*Math.sin(g);
  return `<svg class="hl5" data-uc="${ang.map(a=>a.join(':')).join(',')}" width="1184" height="440" viewBox="0 0 1184 440">
  <g class="h-go"><path d="M806 34H1076V14L1130 52L1076 90V70H806Z"/><text x="950" y="53">進みたい 方向</text></g>
  <path class="h-hill"/>${gh?`<path class="h-gh" d="M${x} ${y}L${X} ${Y}V${y}"/><text class="h-gt" x="${X+26}" y="${Y-20}">さっき</text>`:''}<line class="u-ax" x1="60" y1="${y}" x2="1124" y2="${y}"/>
  <path class="u-arc"/><text class="h-dg"></text><line class="u-yok"/><line class="u-tat"/><line class="u-r"/><text class="h-1">1</text>
  <g class="lh" data-s="${cs}"><text class="h-t">縦</text><text class="h-y">横</text></g>
  <g class="h-man"><line class="h-l1"/><line class="h-l2"/><path class="h-bd" d="M0 -64V-38"/><path class="h-am" d="M0 -60L16 -46L28 -54"/><circle cx="2" cy="-86" r="15"/></g></svg>`; };
const hlSet = (s,d,p) => { const {L,x,y}=HO, t=d*Math.PI/180, c=Math.cos(t), n=Math.sin(t), sx=d>90?-1:1, X=x+L*c, Y=y-L*n, x1=x+L*p*c, y1=y-L*p*n, a=64, q=c=>s.querySelector(c), A=(e,o)=>{ for(const k in o) q(e).setAttribute(k,o[k]); };
  A('.h-hill',{d:`M${x} ${y}L${X} ${Y}V${y}Z`}); A('.u-arc',{d:`M${x} ${y}h${a}A${a} ${a} 0 0 0 ${x+a*c} ${y-a*n}Z`}); A('.u-r',{x1:x,y1:y,x2:X,y2:Y});
  const la=(14+26*Math.max(0,Math.min(1,(d-60)/60)))*Math.PI/180, lr=100+Math.max(0,45-d); A('.h-dg',{x:x+lr*Math.cos(la),y:y-lr*Math.sin(la)}); q('.h-dg').textContent=Math.round(d)+'°';
  A('.h-1',{x:(x+X)/2-sx*n*28,y:(y+Y)/2-sx*c*28}); A('.h-t',{x:X+sx*34,y:q('.h-gh')?Y+(y-Y)*.28:(Y+y)/2}); A('.h-y',{x:(x+X)/2,y:y+34});
  A('.u-tat',{x1,y1:y,x2:x1,y2:y1}); A('.u-yok',{x1:x,y1:y,x2:x1,y2:y}); q('.h-y').textContent=Math.round(d)===90?'横は 0':'横'; const wl=22*Math.max(0,1-Math.abs(d-90)/15)*Math.min(1,(1-p)*8);   /* 壁（90°）は 左がわを 登る */
  A('.h-man',{transform:`translate(${x1-wl} ${y1-3}) scale(${sx} 1)`});
  const w=.42*Math.cos(p*8*Math.PI); [[1,w],[2,-w]].forEach(([k,a])=>A('.h-l'+k,{x1:0,y1:-38,x2:38*Math.sin(a),y2:-38+38*Math.cos(a)})); };
/* 今の 番の 形（円＝[角度]、坂＝[角度, わりあい]）へ。同じ ページで 進んだ ときだけ 動かす（もどる・ページを ひらく ときは すぐ 置く） */
const ucRun = r => r.querySelectorAll('.uc5,.hl5').forEach(s=>{ const hl=s.classList.contains('hl5'), set=v=>{ s._v=v; (hl?hlSet:ucSet)(s,...v); }, sl=s.closest('.slide'), cur=sl===els[si]?st:0;
  const to=s.dataset.uc.split(',').map(a=>a.split(':').map(Number)).filter(a=>a[0]<=cur).pop().slice(1), key=to.join();
  if(s._to===key&&s._v){ s._st=cur; return; } const go=sl.classList.contains('active')&&s._v&&cur===s._st+1; s._to=key; s._st=cur; s._an&&s._an.cancel(); if(!go) return set(to);
  const a=s._v, D=Math.abs(to[0]-a[0]), T=hl?(to[1]!==a[1]?2600:1000+D*22):Math.min(3000,500+D*8), an=s._an=s.animate([{opacity:1},{opacity:1}],{duration:T}); let live=true; an.oncancel=()=>live=false;
  const f=()=>{ if(!live) return; if(an.playState==='finished') return set(to); const p=Math.min(1,(an.currentTime??0)/T), e=p<.5?2*p*p:1-(2-2*p)**2/2; set(a.map((v,i)=>v+(to[i]-v)*e)); requestAnimationFrame(f); }; f(); });
{ const old=layoutExtra; layoutExtra = r => { old(r); ucRun(r); }; }
/* sin＝縦 などの 色の カード（プリントの 定義の 枠と 同じ 色）。n＝出す 番 */
const DC = (f,n,sub) => `<div class="dc5 d-${f}"><div class="f">${FT(f)}</div><div class="lh" data-s="${n}"><span class="ar">→</span><span class="w"><b>${NM5[f]}</b>${sub?`<small>${sub}</small>`:''}</span></div></div>`;
'''

D51 = r'''
const KK = GK + '　⑤-1・⑤-2', C5 = {W:580,H:570,cx:290,cy:285,R:205,x:14,y:62,one:1,lab:'θ',r1:1,sq:1};
/* これまでの 三角比（プリントの 上の 枠） */
const T0 = (h,y1) => TRI({cls:'t5',P:{A:[40,290],B:[440,76],C:[440,290]},w:540,h:360,x:20,y:90,vx:false,td:38,sides:[['A','B','','sha'],['B','C','','tat'],['C','A','','yok']],angs:[{v:'A',lab:'θ',r:56,ld:84}],on:{sha:0,tat:0,yok:0},tags:h});
const DB = (r,n) => `<span class="gdb gc-${r}"><span class="lh" data-s="${n}">${ROLE[r]}</span></span>`;
const DF5 = DEFS.map(([f,a,b],i)=>`<div>${FT(f)}<span>＝</span><span class="gdf">${DB(a,i+1)}<span class="gdl"></span>${DB(b,i+1)}</span></div>`).join('');
const OLD = PG(`<div class="uh">これまでの 三角比</div>`, T0({sha:0,tat:0,yok:0}) + `<div class="old5">${DF5}</div>`
  + N4(0,1,`角の 名前：<b>θ</b>（シータ）`,60,440,'l'));
/* 考えたい 角：今まで 20°・40°（かける）→ 今回 110°・150°（直角三角形が かけない） */
const AF = d => { const t=d*Math.PI/180, ok=d<90, ax=ok?24:138, ay=214, L=ok?(d<30?222:206):150, X=ax+L*Math.cos(t), Y=ay-L*Math.sin(t), R=ok?46:32, C=ok?X:246;
  return `<svg class="af5" width="262" height="262" viewBox="0 0 262 262">${ok?`<path class="a-f" d="M${ax} ${ay}L${X} ${Y}V${ay}Z"/>`:''}<path class="u-arc" d="M${ax} ${ay}h${R}A${R} ${R} 0 0 0 ${ax+R*Math.cos(t)} ${ay-R*Math.sin(t)}Z"/>
  ${ok?`<path class="a-e" d="M${ax} ${ay}L${X} ${Y}V${ay}Z"/><path class="a-q" d="M${C} ${ay}h-18v-18h18Z"/>`:`<g class="lh" data-s="2"><path class="a-d" d="M${C} ${ay}V34"/><path class="a-q" d="M${C} ${ay}h-18v-18h18Z"/></g><path class="a-e" d="M${X} ${Y}L${ax} ${ay}H${C}"/>`}<text x="${ok?ax+R+(d<30?62:34):ax+48}" y="${ok?ay-(d<30?15:24):ay-42}">${d}°</text></svg>`; };
const WHY = PG(`<div class="uh">考えたい 角</div>`, `<div class="wy5"><div><h4>今まで</h4>${AF(20)}${AF(40)}<p>直角三角形が <b>かける</b></p></div><div class="lh" data-s="1"><h4 class="n">今回</h4>${AF(110)}${AF(150)}<p class="lh" data-s="2">直角三角形が <b>かけない！</b></p></div></div>`
  + B4(3,4,'<b>考え方を 変える</b>',430,544,'xl'));
/* 斜辺を 1 に すると */
const SW = `<span class="sw5"><span class="gwv" data-wa="0" data-wb="1">斜</span><b class="sv" data-s="1">1</b></span>`;
const ONE = PG(`<div class="uh">考え方を 変える：斜辺を <span class="bx5"><b class="lh" data-s="1">1</b></span> に すると</div>`, T0({tat:0,yok:0}) + `<div class="sl5"><span class="gwv" data-wa="0" data-wb="1">斜</span><b class="sv" data-s="1">1</b></div>`
  + `<div class="on5">${[['sin','tat',SW],['cos','yok',SW],['tan','tat',null]].map(([f,a,b],i)=>`<div class="d-${f}">${FT(f)}<span>＝</span><span class="ufr n"><span class="uw uw-${a} static">${ROLE[a]}</span><i></i><span class="uw uw-${b?'sha':'yok'} static">${b||'横'}</span></span><span class="lh r" data-s="${i+2}">＝ <b>${NM5[f]}</b></span></div>`).join('')}</div>`
  + N4(2,4,'1 で わるから、<b>そのままの 長さ</b>',60,470,'l') + N4(4,5,'1次関数の <b>傾き</b> と 同じ<br>横に 進んで、縦に 上がる',60,456,'l'));
/* 坂を 登る：30° → 坂を 回して 60°（もっと 高く、前には 少し）→ 90°の 壁（前に 進まない＝0）→ 150°（高く、逆に） */
const SL = (ang,cs,gh,rows,ex) => PG(`<div class="uh">坂を 登ると…</div>`, HL(ang,cs,gh) + `<div class="qa5 row">${rows.map(([f,w,v],i)=>`<div class="d-${f}"><div class="f">${FT(f)}</div><div class="k">${NM5[f]}</div><div class="lh w" data-s="${cs+i+1}">${w}</div><div class="a${v.length>1?' s':''}"><b class="lh late" data-s="${cs+i+1}">${v}</b></div></div>`).join('')}</div>` + ex);
const S1 = SL([[0,30,0],[1,30,1]],1,0,[['sin','高く なる','＋'],['cos','前に 進む','＋']], N4(0,1,'坂を 登ると<br><b>どこへ</b> 進む？',110,170,'l'));
const S2 = SL([[0,30,0],[1,60,0],[2,60,1]],2,30,[['sin','もっと 上','大きい'],['cos','前に 少し','小さい']], N4(0,2,'坂を <b>もっと 急に</b> すると？',90,190,'l'));
const S3 = SL([[0,60,0],[1,90,0],[2,90,1]],2,60,[['sin','一番 上','1'],['cos','<b>進まない</b>','0']], N4(0,2,'まっすぐな <b>壁</b>に すると？',90,190,'l'));
const S4 = SL([[0,90,0],[1,150,0],[2,150,1]],2,0,[['sin','高く なる','＋'],['cos','<b>逆に</b> 進む','−']], N4(0,2,'<b>90°を 超える</b> と？',830,190,'l') + B4(5,6,`横は だんだん 減って <b>0</b><br>90°を 超えると <b>マイナス</b>`,700,160,'xl'));
/* 定義（プリントの 枠） */
const CARD3 = (n) => `<div class="dl5">${DC('sin',n[0],`点${UP('P')} の y座標`)}${DC('cos',n[1],`点${UP('P')} の x座標`)}${DC('tan',n[2],`直線${UP('OP')} の 傾き`)}</div>`;
const DEFN = PG(`<div class="uh">拡張した 三角比の 定義</div>`, UC({...C5,ang:[[0,50]],tat:[1],yok:[2],line:[3],lt:'sin',ly:'cos'}) + CARD3([1,2,3]) + N4(0,1,'長さ <b>1</b> の 坂を、<b>円</b>の 中に 置く',560,6,'l'));
/* 90°を 超えても 同じ */
const OV = PG(`<div class="uh">90°を 超えても 同じ</div>`, UC({...C5,ang:[[0,50],[1,125],[2,215],[3,410]],tat:[0],yok:[0],line:[0],lt:'sin',ly:'cos'}) + CARD3([0,0,0]).replace(/class="lh" data-s="0"/g,'') + N4(1,2,`横が <b>逆向き</b> → ${FN('cos')} は <b>マイナス</b>`,590,6,'l')
  + B4(4,5,`点${UP('P')} が どこに いても、<b>縦・横・傾き</b>`,590,6,'l'));
const P1 = [
  {name:'表紙', html:coverF(KK, '三角比の <span class="mk">拡張</span>', '90°を 超える 角の 三角比', '半径 1 の 円で 考える', fpol('斜辺 ＝ 1', '縦・横・傾き', '考え方を 変える'), '新しい 見方')},
  {name:'これまでの 三角比', html:OLD}, {name:'考えたい 角', html:WHY}, {name:'斜辺を 1 に すると', html:ONE},
  {name:'坂を 登る（30°）', html:S1}, {name:'坂を 登る（60°）', html:S2}, {name:'坂を 登る（90°）', html:S3}, {name:'坂を 登る（150°）', html:S4}, {name:'拡張した 三角比の 定義', html:DEFN}, {name:'90°を 超えても 同じ', html:OV}
];
'''

D52 = r'''
/* ⑤-2：区切りの ページから */
const PP = UP('P');
const SEC = PG('', `<div class="sec5"><i>⑤-2　プリント No.11・12</i><b>三角比の <em>＋・−</em></b><span>点${PP} の 場所を 見れば 決まる</span></div>`);
/* ポイント：点P の 場所 → ＋・− */
const PT = PG('', `<div class="ukey pt p5">点${UP('P')} の <b>場所</b> を 見れば、<b>＋・−</b> が 決まる</div><div class="pc5">${[['sin',{tat:[0],ang:[[0,50],[1,310]]},'上か 下か'],['cos',{yok:[0],dot:1,ang:[[0,50],[2,130]]},'右か 左か'],['tan',{line:[0],ang:[[0,50],[3,130]]},'右上がりか 右下がりか']].map(([f,o,t],i)=>`<div class="d-${f}"><div class="f">${FT(f)}　<b>${NM5[f]}</b></div>${UC({W:300,H:270,cx:150,cy:135,R:92,x:20,y:66,one:1,...o})}<b class="lh s" data-s="${i+1}">${t}</b></div>`).join('')}</div>`);
/* プリントの 1段：[中心の x, 半径, 角度, 枠の 左, 名前, 答え]（pt、y は 段の 上から）。図は 印刷 済み、答えは 番ごと */
const PM = (f,F) => { const col={sin:['#f3f7e9','#9bbb59'],cos:['#e8f7ee','#00b050'],tan:['#faeeed','#c0504d']}[f], bg={'＋':'#fbd5b5','−':'#daeef3','1':'#fbd5b5','−1':'#daeef3'};
  let h=`<rect x="64.7" y="0" width="467" height="102" fill="#fff" stroke="#bfbfbf" stroke-width=".6"/><rect x="64.7" y="0" width="67.9" height="102" fill="${col[0]}"/><rect x="64.7" y="0" width="4" height="102" fill="${col[1]}"/><text class="p1" x="101" y="38"><tspan class="rm">${f}</tspan><tspan dx="2" class="it">θ</tspan></text><text class="p2" x="101" y="66" fill="${col[1]}">${NM5[f]}</text>`;
  F.forEach(([cx,R,d,bx,nm,an],i)=>{ const cy=R>25?40.5:43.5, t=d*Math.PI/180, X=cx+R*Math.cos(t), Y=cy-R*Math.sin(t), e=R+6, l=(x1,y1,x2,y2,c,w)=>`<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${c}" stroke-width="${w}"/>`, w=an==='なし'?32:26;
    if(f==='tan') h+=l(cx-1.24*(X-cx),cy-1.24*(Y-cy),cx+1.24*(X-cx),cy+1.24*(Y-cy),'#e5b8b7',5);
    h+=`<circle cx="${cx}" cy="${cy}" r="${R}" fill="none" stroke="#a6a6a6" stroke-width=".7"/>`+l(cx-e,cy,cx+e,cy,'#7f7f7f',.7)+l(cx,cy-e,cx,cy+e,'#7f7f7f',.7);
    if(f==='sin') h+=l(X,cy,X,Y,'#9bbb59',4.5); if(f==='cos'){ h+=l(cx,cy,X,cy,'#00b050',4.5); if(Math.abs(Y-cy)>1&&Math.abs(X-cx)>1) h+=`<line x1="${X}" y1="${cy}" x2="${X}" y2="${Y}" stroke="#444" stroke-width="1.2" stroke-dasharray="3 2"/>`; }
    h+=l(cx,cy,X,Y,'#c00000',1.3)+`<circle cx="${X}" cy="${Y}" r="2.2" fill="#c00000"/><text class="pp" x="${X+(Math.abs(X-cx)<1?8:X>cx?6:-6)}" y="${Y+(Y>cy+1?6:-6)}">P</text>`
      + `<text class="pn" x="${bx-3}" y="91">${nm}</text><rect x="${bx}" y="79.5" width="${w}" height="20" fill="${bg[an]||'#e5e5e5'}"/><text class="pa sv" data-s="${2*i+2}" x="${bx+w/2}" y="90.5">${an}</text><rect class="pw gwv" data-wa="${2*i+1}" data-wb="${2*i+3}" x="${bx-1.2}" y="78.3" width="${w+2.4}" height="22.4"/>`; });
  return `<svg class="pm5" viewBox="63 -1.5 470.4 105" width="1128" height="252">${h}</svg>`; };
/* 上：大きな 円で 点P が 動く ＋ ことば（1つに 2回：場所「P が 上」で 止まる → 答え「縦は ＋」。先生の 指示）。下：プリントの 段 */
const TEACH = (f,ang,F,T) => PG(`<div class="uh">${FT(f)} ＝ <b class="nm-${f}">${NM5[f]}</b></div>`,
  UC({W:360,H:310,cx:180,cy:155,R:112,x:130,y:46,one:1,ang:[[0,ang[0]],...ang.map((d,i)=>[2*i+1,d])],...(f==='sin'?{tat:[0]}:f==='cos'?{yok:[0],dot:1}:{line:[0]})})
  + `<div class="say5">${T.map(([a,b,c],i)=>`<div class="gwv" data-wa="${2*i+1}" data-wb="${2*i+3}"><span>${a}</span><div class="lh" data-s="${2*i+2}"><em>${b}</em>${c?`<small>${c}</small>`:''}</div></div>`).join('')}<div class="gwv" data-wa="0" data-wb="1"><span>点${UP('P')} が 動くと、<b class="nm-${f}">${NM5[f]}</b> は？</span></div></div>` + PM(f,F), 'tp5');
const tS = TEACH('sin',[50,310,180,90,270],[[176.1,28,50,169.9,'上','＋'],[264.1,28,-50,257.9,'下','−'],[352.1,28,180,360.1,'縦がない','0'],[433.1,21,90,432.1,'上端','1'],[495.1,21,-90,494.1,'下端','−1']],
  [[PP+' が <b>上</b>','縦は <b>＋</b>'],[PP+' が <b>下</b>','縦は <b>−</b>'],['縦が <b>ない</b>','<b>0</b>'],[PP+' が <b>上の はし</b>','<b>1</b>','半径が 1 だから'],[PP+' が <b>下の はし</b>','<b>−1</b>']]);
const tC = TEACH('cos',[50,130,90,0,180],[[176.1,28,50,169.9,'右','＋'],[264.1,28,130,257.9,'左','−'],[352.1,28,90,360.1,'横がない','0'],[433.1,21,0,432.1,'右端','1'],[495.1,21,180,494.1,'左端','−1']],
  [[PP+' が <b>右</b>','横は <b>＋</b>'],[PP+' が <b>左</b>','横は <b>−</b>'],['横が <b>ない</b>','<b>0</b>'],[PP+' が <b>右の はし</b>','<b>1</b>','半径が 1 だから'],[PP+' が <b>左の はし</b>','<b>−1</b>']]);
const tT = TEACH('tan',[45,135,180,90],[[176.1,28,45,184.1,'右上がり','＋'],[264.1,28,135,272.1,'右下がり','−'],[352.1,28,180,350.6,'水平','0'],[464.1,28,90,459.6,'垂直','なし']],
  [['<b>右上がり</b>','傾きは <b>＋</b>'],['<b>右下がり</b>','傾きは <b>−</b>'],['<b>水平</b>','<b>0</b>'],['<b>垂直</b>','<b>なし</b>','横が 0 → 0 では わり算 できない']]);
const TODO = rows => `<div class="tdh">今から <b>やること</b></div><div class="tdl">${rows.map(([t,sub,items],i)=>`<div class="tdr lh" data-s="${i+1}"><i>${i+1}</i><div class="tdt">${t}${sub?`<small>${sub}</small>`:''}</div>${items.length?`<div class="tdc two">${items.map(([n,m])=>`<div><b>${n}</b><span>${m}</span></div>`).join('')}</div>`:''}</div>`).join('')}</div>`;
const todo = PG('', TODO([['プリントの続き',UP('No.12'),[[`⑤-2${UP('A')}`,'＋ か − か'],[`⑤-2${UP('B')}`,'0・1・−1・なし から 選ぶ']]],['問題集','',[]]]));
/* 例 ⑴〜⑷（プリント No.11。先生の 指示：鈍角・第3象限・y軸上・x軸上）：1つに 2回＝場所を 見る（円の 縦・横・傾きが 光る）→ 答え */
const EX5 = (n,d,w,v,note) => PG(`<div class="uh"><span class="ex5">例${n}</span>　${d}°</div>`,
  UC({W:560,H:540,cx:280,cy:270,R:190,x:20,y:92,one:1,ang:[[0,d]],lab:d+'°',la:d===240?22:32,tat:[1],yok:[3],line:[5]})
  + `<div class="qa5">${['sin','cos','tan'].map((f,i)=>`<div class="d-${f}"><div class="f">${FT(f)}</div><div class="k">${NM5[f]}</div><div class="lh w" data-s="${2*i+1}">${w[i]}</div><div class="a"><b class="lh" data-s="${2*i+2}">${v[i]}</b></div></div>`).join('')}</div>` + note, 'tq5');
/* 問：1問 1ページ。w＝[縦の 理由, 横, 傾き]、v＝答え */
const Q5 = (tag,n,d,w,v) => PG(ptag('プリント問題⑤-2'+tag)+`<div class="uh p">${n}　${d}°</div>`,
  UC({W:560,H:540,cx:280,cy:270,R:190,x:20,y:92,one:1,ang:[[0,d]],lab:d+'°',la:d===0?null:d===60?28:d===315?160:d===210?65:32,tat:[1],yok:[2],line:[3]})
  + `<div class="qa5">${['sin','cos','tan'].map((f,i)=>`<div class="d-${f}"><div class="f">${FT(f)}</div><div class="k">${NM5[f]}</div><div class="lh w" data-s="${i+1}">${w[i]}</div><div class="a"><b class="lh late" data-s="${i+1}">${v[i]}</b></div></div>`).join('')}</div>`, 'tq5');
DECK = {title:'⑤-1・⑤-2 三角比の拡張', pages:[...P1,
  {name:'⑤-2　＋・−', html:SEC}, {name:'＋・−の ポイント', html:PT}, {name:'sin θ は 縦', html:tS}, {name:'cos θ は 横', html:tC}, {name:'tan θ は 傾き', html:tT}, 
  {name:'例 ⑴', html:EX5('⑴',120,['上','左','右下がり'],['＋','−','−'],N4(0,1,`点${UP('P')} は <b>どこに</b> ある？`,560,4,'l'))}, {name:'例 ⑵', html:EX5('⑵',240,['下','左','右上がり'],['−','−','＋'],'')},
  {name:'例 ⑶', html:EX5('⑶',90,['上の はし','横が ない','垂直'],['1','0','なし'],N4(0,1,`点${UP('P')} が <b>軸の 上</b> → 0・1・−1・なし`,560,4,'l'))}, {name:'例 ⑷', html:EX5('⑷',180,['縦が ない','左の はし','水平'],['0','−1','0'],'')},
  {name:'今から やること', html:todo},
  {name:'⑤-2A ⑴', html:Q5(UP('A'),'⑴',60,['上','右','右上がり'],['＋','＋','＋'])}, {name:'⑤-2A ⑵', html:Q5(UP('A'),'⑵',150,['上','左','右下がり'],['＋','−','−'])},
  {name:'⑤-2A ⑶', html:Q5(UP('A'),'⑶',210,['下','左','右上がり'],['−','−','＋'])}, {name:'⑤-2A ⑷', html:Q5(UP('A'),'⑷',315,['下','右','右下がり'],['−','＋','−'])},
  {name:'⑤-2B ⑴', html:Q5(UP('B'),'⑴',0,['縦が ない','右の はし','水平'],['0','1','0'])}, {name:'⑤-2B ⑵', html:Q5(UP('B'),'⑵',90,['上の はし','横が ない','垂直'],['1','0','なし'])},
  {name:'⑤-2B ⑶', html:Q5(UP('B'),'⑶',180,['縦が ない','左の はし','水平'],['0','−1','0'])}, {name:'⑤-2B ⑷', html:Q5(UP('B'),'⑷',270,['下の はし','横が ない','垂直'],['−1','0','なし'])}
]};
'''
