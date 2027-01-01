"""学年末考査まで ⑤（No.10〜15。12/31 に ⑤-2 の プリントが 2ページに）：⑤-1・⑤-2 三角比の拡張 の デッキ（2026-12-31。⑤-1 と ⑤-2 は 1つの スライド、間に 区切りの ページ＝先生の 指示）
いちばん 大事な こと：⑤-1＝sin は 縦・cos は 横・tan は 傾き、⑤-2＝点P の 場所を 見れば 決まる。
円の 図は UC（点P が 番ごとに 円の 上を 動く）、⑤-2 の 枠は PM（プリントの 1段と 同じ 形、座標は プリントの pdf の pt）。答えは 解答ページ（kaitou_nogk5.py）と 同じ"""
from decks_gk3 import COMMON, END

def add(decks):
    decks['5-1_三角比の拡張'] = ('⑤-1・⑤-2 三角比の拡張', COMMON + UCJS + D51 + D52 + END)
    decks['5-3_三角比の値'] = ('⑤-3・⑤-4 三角比の値', COMMON + UCJS + D53 + END)
    decks['5-5_三角比の相互関係'] = ('⑤-5 三角比の相互関係', COMMON + UCJS + D55 + END)

UCJS = r'''
const TH = '<i class="v">θ</i>', FT = f => `<span class="ftn">${FN(f)}&thinsp;${TH}</span>`, NM5 = {sin:'縦',cos:'横',tan:'傾き'};
const N4 = (a,b,t,x,y,c='') => W1(a,b,t,`left:${x}px;top:${y}px`,'n4 '+c), B4 = (a,b,t,x,y,c='') => W1(a,b,t,`left:${x}px;top:${y}px`,'n4 box '+c);
/* 半径 1 の 円。点P は ang＝[[番, 角度], …] の 角度へ 円の 上を 動く（ucRun）
   o＝{W, H（svg の 大きさ）, cx, cy, R, x, y, ang, tat・yok・line＝[出す 番, 消す 番]（縦・横・傾きの 線、なければ 出さない）, r1（半径の「1」）, lt・ly（縦・横の 線の 名前）, lab（角の 名前）, la（角の 名前の 向き。なければ 自動）, one（1・−1 の めもり）, xy（軸の 先の 矢印）, sq（直角の 印）, dot（縦の 点線と 直角の 印＝cos の とき 直角三角形が 見える ように。先生の 指示）} */
const UCT = {縦:'縦',横:'横'}, uTX = t => /^(sin|cos)$/.test(t) ? `<tspan class="rm">${t}</tspan><tspan dx="4">θ</tspan>` : t;
const UC = o => { const {W,H,cx,cy,R}=o, G=(v,h)=>{ if(!v) return ''; const a=AT(...v); return `<g class="${a.c}"${a.t}>${h}</g>`; }, e=o.ext||R+34, L=(x1,y1,x2,y2,c)=>`<line class="${c}" x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}"/>`;
  return `<svg class="uc5 ${o.cls||''}"${o.pl?` data-pl="${o.pl.join()}"`:''} data-uc="${o.ang.map(a=>a.join(':')).join(',')}" data-g="${[cx,cy,R,o.la??'',o.line?1:0].join(',')}" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" style="left:${o.x||0}px;top:${o.y||0}px">
  <path class="u-arc"/><circle class="u-c" cx="${cx}" cy="${cy}" r="${R}"/>${L(cx-e,cy,cx+e-6,cy,'u-ax')}${L(cx,cy+e,cx,cy-e+6,'u-ax')}<path class="u-ah" d="M${cx+e} ${cy}l-13 -6v12ZM${cx} ${cy-e}l-6 13h12Z"/>
  ${o.one?`<text class="u-n" x="${cx+R+10}" y="${cy+17}">1</text><text class="u-n" x="${cx-R-18}" y="${cy+20}">−1</text><text class="u-n" x="${cx+16}" y="${cy-R-12}">1</text><text class="u-n" x="${cx+25}" y="${cy+R+15}">−1</text>`:''}
  ${G(o.line,'<line class="u-line"/>')}${o.sq?G(o.tat,'<path class="u-sq"/>'):''}${G(o.yok,'<line class="u-yok"/>'+(o.ly?`<text class="u-ty">${uTX(o.ly)}</text>`:''))}${o.dot?'<line class="u-dot"/><path class="u-sq"/>':''}${G(o.tat,'<line class="u-tat"/>'+(o.lt?`<text class="u-tt">${uTX(o.lt)}</text>`:''))}
  <line class="u-r"/>${o.r1?'<text class="u-t1">1</text>':''}<text class="u-th${o.lab==='θ'?' it':''}">${o.lab||''}</text><circle class="u-p" r="${o.pr||9}"/><text class="u-tp">P</text></svg>`; };
const ucSet = (s,d) => { const [cx,cy,R,la,ln]=s.dataset.g.split(',').map((v,i)=>i===3&&v===''?null:+v), q=c=>s.querySelector('.'+c), A=(e,o)=>{ if(e) for(const k in o) e.setAttribute(k,o[k]); }; s._d=d;
  const m=((d%360)+360)%360, t=d*Math.PI/180, c=Math.cos(t), n=Math.sin(t), X=cx+R*c, Y=cy-R*n, sx=c<-1e-6?-1:1, sy=n<-1e-6?-1:1, big=R>150;
  const ar=R*(R>150?.2:.25), rad=v=>v*Math.PI/180; A(q('u-arc'),{d:m<.5&&d<1?'M0 0':`M${cx} ${cy}L${cx+ar} ${cy}A${ar} ${ar} 0 ${m>180?1:0} 0 ${cx+ar*Math.cos(t)} ${cy-ar*n}Z`});
  const lt=la!=null?la:Math.min(m/2,m<=90?45:62), lr=ar+(/°/.test(q('u-th').textContent)?40:big?26:30); A(q('u-th'),{x:cx+lr*Math.cos(rad(lt)),y:cy-lr*Math.sin(rad(lt))-(m<1&&la==null?28:0)});
  A(q('u-r'),{x1:cx,y1:cy,x2:X,y2:Y}); A(q('u-p'),{cx:X,cy:Y}); A(q('u-tp'),{x:cx+(R+27)*Math.cos(t+(Math.abs(n)<.05?.2*sx:Math.abs(c)<.05?.2*sy:ln?26/(R+27):0)),y:cy-(R+27)*Math.sin(t+(Math.abs(n)<.05?.2*sx:Math.abs(c)<.05?.2*sy:ln?26/(R+27):0))});
  const fat=(e,v)=>{ if(e) e.style.strokeWidth=v<.12?10+(R>150?16:13)*(1-v/.12)+'px':''; }; fat(q('u-tat'),Math.abs(c)); fat(q('u-yok'),Math.abs(n));   /* 軸の 上（長さ 1）では 赤い 線と 重なる → 場所は ずらさず、色の 線を 太く して 赤い 線の 両がわに 見せる（先生の 指示） */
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
  A('.h-1',{x:(x+X)/2-sx*n*28,y:(y+Y)/2-sx*c*28}); A('.h-t',{x:X+sx*34,y:q('.h-gh')?Y+(y-Y)*.28:(Y+y)/2}); const ex=s._ex??0; A('.h-y',{x:(x+X)/2+ex/2,y:y+34});   /* ex＝横の 線を 引っぱって いる 長さ（90°の 壁。null＝まだ、0＝もどった） */
  A('.u-tat',{x1,y1:y,x2:x1,y2:y1}); A('.u-yok',{x1:x,y1:y,x2:x1+ex,y2:y}); q('.h-y').textContent=Math.round(d)===90?(s._ex===null?'':ex>2?'横':'横は 0'):'横'; const wl=22*Math.max(0,1-Math.abs(d-90)/15)*Math.min(1,(1-p)*8);   /* 壁（90°）は 左がわを 登る */
  A('.h-man',{transform:`translate(${x1-wl} ${y1-3}) scale(${sx} 1)`});
  const w=.42*Math.cos(p*8*Math.PI); [[1,w],[2,-w]].forEach(([k,a])=>A('.h-l'+k,{x1:0,y1:-38,x2:38*Math.sin(a),y2:-38+38*Math.cos(a)})); };
/* 90°の 壁：登った あと、横を ギューッと 引っぱる（だんだん 重く、少し ふるえる）→ ピュンと もどって 少し はずむ → 0（先生の 指示）。t＝登り終わってからの ms */
const PULL = t => { const W=150; if(t<1100){ const k=t/1100; return W*(1-(1-k)**3)+(k>.55?2.5*Math.sin(t/16):0); } if(t<1350) return W+2.5*Math.sin(t/16); if(t<1480) return W*(1-((t-1350)/130)**2); const u=(t-1480)/420; return u<1?-16*Math.sin(u*2*Math.PI)*(1-u):0; };
/* 円の 縦・横が 0 に なる ところ：ゴムの ように ギューッと（だんだん 重く・細く、ふるえる）→ ためて → ピュンと もどる（1.8秒。0.75秒は 速すぎた、先生の 指示）。UC の pl＝['yok'か'tat', 番]。横は 右へ、縦は 上へ。wait＝点P が 動き終わるまで 待つ ms */
const PULL2 = t => { const j=.016*Math.sin(t/17); if(t<1050){ const k=t/1050; return 1-(1-k)**2.6+(k>.5?j*(k-.5)*2:0); } if(t<1330) return 1+j; if(t<1460) return 1-((t-1330)/130)**2; const u=(t-1460)/340; return u<1?-.13*Math.sin(u*2*Math.PI)*(1-u):0; };
const ucPull = (s,k,wait) => { const [cx,cy,R]=s.dataset.g.split(',').map(Number), ln=s.querySelector('.u-'+k), W=R*.74, w0=parseFloat(getComputedStyle(ln).strokeWidth), an=s._pa=s.animate([{opacity:1},{opacity:1}],{duration:wait+1800}), end=()=>{ ln.style.strokeWidth=''; ucSet(s,...s._v); }; let live=true; an.oncancel=()=>{ live=false; end(); };
  const f=()=>{ if(!live) return; if(an.playState==='finished') return end(); const t=(an.currentTime??0)-wait; if(t>=0){ const e=PULL2(t), v=W*e; ln.style.strokeWidth=w0*(1.25-.5*Math.max(0,e))+'px'; if(k==='yok') ln.setAttribute('x2',cx+v); else ln.setAttribute('y2',cy-v); } requestAnimationFrame(f); }; f(); };
/* 今の 番の 形（円＝[角度]、坂＝[角度, わりあい]）へ。同じ ページで 進んだ ときだけ 動かす（もどる・ページを ひらく ときは すぐ 置く） */
const ucRun = r => r.querySelectorAll('.uc5,.hl5').forEach(s=>{ const hl=s.classList.contains('hl5'), set=v=>{ s._v=v; (hl?hlSet:ucSet)(s,...v); }, sl=s.closest('.slide'), cur=sl===els[si]?st:0;
  const to=s.dataset.uc.split(',').map(a=>a.split(':').map(Number)).filter(a=>a[0]<=cur).pop().slice(1), key=to.join(), pl=s.dataset.pl?.split(',');
  if(pl&&cur!==s._st&&s._pa){ s._pa.cancel(); s._pa=null; } if(pl&&pl.slice(1).includes(''+cur)&&sl.classList.contains('active')&&s._v&&cur===s._st+1) ucPull(s,pl[0],s._to===key?0:Math.min(3000,500+Math.abs(to[0]-s._v[0])*8)+30);
  if(s._to===key&&s._v){ s._st=cur; return; } const go=sl.classList.contains('active')&&s._v&&cur===s._st+1; s._to=key; s._st=cur; s._an&&s._an.cancel(); s._ex=0; if(!go) return set(to);
  const a=s._v, D=Math.abs(to[0]-a[0]), T=hl?(to[1]!==a[1]?2600:1000+D*22):Math.min(3000,500+D*8), pull=hl&&to[0]===90&&to[1]>a[1], an=s._an=s.animate([{opacity:1},{opacity:1}],{duration:T+(pull?1900:0)}); let live=true; an.oncancel=()=>live=false;
  const f=()=>{ if(!live) return; if(an.playState==='finished'){ s._ex=0; return set(to); } const now=an.currentTime??0, p=Math.min(1,now/T), _=pull&&(s._ex=now<T?null:PULL(now-T)), e=p<.5?2*p*p:1-(2-2*p)**2/2; set(a.map((v,i)=>v+(to[i]-v)*e)); requestAnimationFrame(f); }; f(); });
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
/* ポイント：点P の 場所 → ＋・−。sin・cos・tan の 説明の 前に 毎回 出す（先生の 指示）：全体 → 次に 説明する k 番目の 欄を ズーム（ほかは うすく）→「上か 下か」と 点P が 動く。説明が すんだ 欄は 答えを 出して おく */
const PTZ = k => PG('', `<div class="zp5" data-wa="1" data-wb="99" style="--zt:translate(${(592-(228.7+363.3*k)*1.42).toFixed(1)}px,${(320-394*1.42).toFixed(1)}px) scale(1.42)"><div class="ukey pt p5">点${UP('P')} の <b>場所</b> を 見れば、<b>＋・−</b> が 決まる</div><div class="pc5">${[['sin',{tat:[0]},310,'上か 下か'],['cos',{yok:[0],dot:1},130,'右か 左か'],['tan',{line:[0]},130,'右上がりか 右下がりか']].map(([f,o,d,t],i)=>`<div class="d-${f}${i===k?' on':''}"><div class="f">${FT(f)}　<b>${NM5[f]}</b></div>${UC({W:300,H:270,cx:150,cy:135,R:92,x:20,y:66,one:1,ang:i<k?[[0,d]]:i>k?[[0,50]]:[[0,50],[2,d]],...o})}${i>k?'':`<b class="s${i===k?' lh" data-s="2':''}">${t}</b>`}</div>`).join('')}</div></div>`, 'zpc');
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
  UC({W:360,H:310,cx:180,cy:155,R:112,x:130,y:46,one:1,ang:[[0,ang[0]],...ang.map((d,i)=>[2*i+1,d])],...(f==='sin'?{tat:[0],pl:['tat',5]}:f==='cos'?{yok:[0],dot:1,pl:['yok',5]}:{line:[0]})})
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
/* 0 に なる 角：引っぱる 線と 番（e＝例、番が 1・3）。言葉・答えは もどってから 出す（.ml・.ml2） */
const PL5 = (d,e) => d%180===0?{pl:['tat',1]}:d%90===0?{pl:['yok',e?3:2]}:{}, ML = t => /ない/.test(t)?' ml':'';
const EX5 = (n,d,w,v,note) => PG(`<div class="uh"><span class="ex5">例${n}</span>　${d}°</div>`,
  UC({W:560,H:540,cx:280,cy:270,R:190,x:20,y:92,one:1,ang:[[0,d]],lab:d+'°',la:d===240?22:32,tat:[1],yok:[3],line:[5],...PL5(d,1)})
  + `<div class="qa5">${['sin','cos','tan'].map((f,i)=>`<div class="d-${f}"><div class="f">${FT(f)}</div><div class="k">${NM5[f]}</div><div class="lh w${ML(w[i])}" data-s="${2*i+1}">${w[i]}</div><div class="a"><b class="lh" data-s="${2*i+2}">${v[i]}</b></div></div>`).join('')}</div>` + note, 'tq5');
/* 問：1問 1ページ。w＝[縦の 理由, 横, 傾き]、v＝答え */
const Q5 = (tag,n,d,w,v) => PG(ptag('プリント問題⑤-2'+tag)+`<div class="uh p">${n}　${d}°</div>`,
  UC({W:560,H:540,cx:280,cy:270,R:190,x:20,y:92,one:1,ang:[[0,d]],lab:d+'°',la:d===0?null:d===60?28:d===315?160:d===210?65:32,tat:[1],yok:[2],line:[3],...PL5(d)})
  + `<div class="qa5">${['sin','cos','tan'].map((f,i)=>`<div class="d-${f}"><div class="f">${FT(f)}</div><div class="k">${NM5[f]}</div><div class="lh w${ML(w[i])}" data-s="${i+1}">${w[i]}</div><div class="a"><b class="lh ${ML(w[i])?'ml2':'late'}" data-s="${i+1}">${v[i]}</b></div></div>`).join('')}</div>`, 'tq5');
DECK = {title:'⑤-1・⑤-2 三角比の拡張', pages:[...P1,
  {name:'⑤-2　＋・−', html:SEC}, {name:'＋・−の ポイント（sin）', html:PTZ(0)}, {name:'sin θ は 縦', html:tS}, {name:'＋・−の ポイント（cos）', html:PTZ(1)}, {name:'cos θ は 横', html:tC}, {name:'＋・−の ポイント（tan）', html:PTZ(2)}, {name:'tan θ は 傾き', html:tT}, 
  {name:'例 ⑴', html:EX5('⑴',120,['上','左','右下がり'],['＋','−','−'],N4(0,1,`点${UP('P')} は <b>どこに</b> ある？`,560,4,'l'))}, {name:'例 ⑵', html:EX5('⑵',240,['下','左','右上がり'],['−','−','＋'],'')},
  {name:'例 ⑶', html:EX5('⑶',90,['上の はし','横が ない','垂直'],['1','0','なし'],N4(0,1,`点${UP('P')} が <b>軸の 上</b> → 0・1・−1・なし`,560,4,'l'))}, {name:'例 ⑷', html:EX5('⑷',180,['縦が ない','左の はし','水平'],['0','−1','0'],'')},
  {name:'今から やること', html:todo},
  {name:'⑤-2A ⑴', html:Q5(UP('A'),'⑴',60,['上','右','右上がり'],['＋','＋','＋'])}, {name:'⑤-2A ⑵', html:Q5(UP('A'),'⑵',150,['上','左','右下がり'],['＋','−','−'])},
  {name:'⑤-2A ⑶', html:Q5(UP('A'),'⑶',210,['下','左','右上がり'],['−','−','＋'])}, {name:'⑤-2A ⑷', html:Q5(UP('A'),'⑷',315,['下','右','右下がり'],['−','＋','−'])},
  {name:'⑤-2B ⑴', html:Q5(UP('B'),'⑴',0,['縦が ない','右の はし','水平'],['0','1','0'])}, {name:'⑤-2B ⑵', html:Q5(UP('B'),'⑵',90,['上の はし','横が ない','垂直'],['1','0','なし'])},
  {name:'⑤-2B ⑶', html:Q5(UP('B'),'⑶',180,['縦が ない','左の はし','水平'],['0','−1','0'])}, {name:'⑤-2B ⑷', html:Q5(UP('B'),'⑷',270,['下の はし','横が ない','垂直'],['−1','0','なし'])}
]};
'''

# ⑤-3 三角比の値・⑤-4 三角比の値の表（No.13・14、2027-01-01）。いちばん 大事＝x軸に 向かって 垂直な 線を 下ろして 直角三角形を 作る。使う 三角形は 1：2：√3 と 1：1：√2 だけ
D53 = r'''
const KK = GK + '　⑤-3・⑤-4', PP = UP('P'), R3 = SQ('3'), R2 = SQ('2'), M3 = '−'+R3;
/* 円と 直角三角形（プリントの 図と 同じ 配置・色の 欄。R＝190）
   o＝{d 角, p 点Pを 出す 番, t 直角三角形を 出す 番, a 中の 角を 出す 番, sha・tat・yok＝[[出す 番, 消す 番（なければ 残る）, 中身], …], box（色の 欄。欄は 中身と いっしょに 1つずつ 出す）。p で 動径が 0° から d まで 回る → 点P（先生の 指示）, big（例1：分数が 入る 大きさ）, w1（はじめから 三角形の 欄）} */
/* 欄の 中：比を 枠の 上に 書く → ＋・− を 左に → 横線と 分母が あとから 付いて 分数に（数は 動かさない・書き直さない。先生の 指示） */
const NB9 = (k,{v,s,n,g,f,m}) => { const neg=v.includes('−'), num=v.replace('−',''), rt=num.length>1, w=rt?20:9, L=w+(neg?23:5), R=w+5;
  return `<div class="n9 lh" data-s="${n}">${num}</div>${g?`<em class="n9s ${neg?'sv':'gwv'}" ${neg?`data-s="${g}"`:`data-wa="${g}" data-wb="${f}"`} style="--w:${w}px">${neg?'−':'＋'}</em>`:''}<div class="n9d sv" data-s="${f}" style="left:calc(50% - ${L}px);width:${L+R}px"><u></u>${s}</div>${m?`<strong class="n9h h-${k} sv" data-s="${m}" style="left:calc(50% - ${L}px);width:${L+R}px"><div class="n9" style="left:${L}px;right:auto;transform:translateX(-50%)">${num}</div>${neg?`<em class="n9s" style="left:0">−</em>`:''}</strong>`:''}`; };
const VF = o => { const S=190/56, cx=290, cy=300, R=190, d=o.d, t=d*Math.PI/180, c=Math.cos(t), n=Math.sin(t), X=cx+R*c, Y=cy-R*n, sx=c>0?1:-1, sy=n>0?-1:1, v=Math.min(d%180,180-d%180), up=n>0;   // sy＝P が ある 縦の 向き（下が ＋）
  const G=(k,h,c='')=>{ const a=AT(k); return `<g class="${a.c} ${c}"${a.t}>${h}</g>`; }, q=d*Math.PI/180, L=(x1,y1,x2,y2,k)=>`<line class="${k}" x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}"/>`;
  const pie=(r,a,b,k)=>{ const q=x=>x*Math.PI/180; return `<path class="${k}" d="M${cx} ${cy}L${cx+r*Math.cos(q(a))} ${cy-r*Math.sin(q(a))}A${r} ${r} 0 ${b-a>180?1:0} 0 ${cx+r*Math.cos(q(b))} ${cy-r*Math.sin(q(b))}Z"/>`; };
  const [ia,iw,io,ih]={30:[25,20,1.2,13],45:[16,18.5,1.2,14],60:[11,17,7,13]}[v].map(x=>x*S), one=d<90, IA={1:[0,d],2:[d,180],3:[180,d],4:[d,360]}[Math.floor(d/90)+1], k=20;
  const svg=`<svg class="vf5" width="580" height="560" viewBox="0 0 580 560"><circle class="u-c" cx="${cx}" cy="${cy}" r="${R}"/>${L(cx-226,cy,cx+218,cy,'u-ax')}${L(cx,cy+226,cx,cy-218,'u-ax')}<path class="u-ah" d="M${cx+226} ${cy}l-13 -6v12ZM${cx} ${cy-226}l-6 13h12Z"/>
   ${one?'':G(o.t,pie(44,IA[0],IA[1],'v-in'),'wd9')}${G(o.p,`<path class="d-a" pathLength="1" d="M${cx+17} ${cy}A17 17 0 ${d>180?1:0} 0 ${cx+17*Math.cos(q)} ${cy-17*Math.sin(q)}"/>`,'dr9 v')}
   ${G(o.t,L(X,Y,X,cy,'v-t" pathLength="1')+L(X,cy,cx,cy,'v-y" pathLength="1')+`<path class="u-sq" d="M${X-sx*k} ${cy}v${sy*k}h${sx*k}"/>`,'dt9')}
   ${G(o.p,`<path class="u-r" style="transform-origin:${cx}px ${cy}px" d="M${cx} ${cy}H${cx+R}"/><g class="d-p"><circle class="u-p" cx="${X}" cy="${Y}" r="9"/><text class="u-tp" x="${cx+(R+27)*c}" y="${cy-(R+27)*n}">P</text>`+(one?'':`<text x="${d>270?cx-78:cx+76}" y="${cy-30}">${d}°</text>`)+'</g>','dr9 v')}</svg>`;
  const B=(k,x,y,w,h,list)=>`<div class="vb ${o.box?'on ob':''} b-${k}" style="left:${x.toFixed(1)}px;top:${y.toFixed(1)}px;width:${w.toFixed(1)}px;height:${h.toFixed(1)}px">${o.box?`<b class="sv" data-s="${list.n}"></b>`:''}${NB9(k,list)}${o.box?[list.n,list.g,list.f,list.m].filter(Boolean).map(l=>`<i class="now gwv" data-wa="${l}" data-wb="${l+1}"></i>`).join(''):''}${(o.rg||{})[k]?`<u class="fr9 gwv" data-wa="${o.rg[k]}" data-wb="${o.rg[k]+1}"></u>`:''}</div>`;
  const my=(cy+Y)/2, mx=(cx+X)/2, big=o.big, nx=-sx*Math.abs(n), ny=sy*Math.abs(c);   // 斜辺の 外がわ（y軸の ほう）
  const tw=big?64:o.box?84:56, th=big?86:80, yw=big?104:o.box?94:72, hw=big?58:54, hh=big?86:80, od=big?62:o.box?48:36, hx=(cx+X)/2+nx*od*(.62/.62), hy=my+ny*od;
  const ish=one?iw+8:iw;
  return `<div class="vfw" style="--r:-${d}deg;--t:${(.9+d/200).toFixed(2)}s;${o.st||''}">${svg}`
   + `<div class="vin ${o.a==null?'':''}" style="left:${sx>0?cx+ia:cx-ia-iw}px;top:${up?cy-io-ih:cy+io}px;width:${iw}px;height:${ih}px">${o.box&&!one?`<b class="sv" data-s="${o.a}"></b>`:''}<span class="${one?AT(o.p).c+' ap9':AT(o.a).c+(o.a===o.t?' at9':'')}"${one?AT(o.p).t:AT(o.a).t}>${v}°</span>${o.box&&o.a?`<i class="now gwv" data-wa="${o.a}" data-wb="${o.a+1}"></i>`:''}</div>`
   + (o.sha?B('sha',hx-hw/2,hy-hh/2,hw,hh,o.sha):'') + (o.tat?B('tat',sx>0?X+8+(!o.box&&o.tat.v.includes('−')?(o.tat.v.length>2?24:12):0):X-8-tw,my-th/2+(o.box&&!big&&v!==30?sy*7:0),tw,th,o.tat):'')
   + (o.yok?B('yok',mx-yw/2+(o.box&&!big?sx*(v===60?34:14):0),sy>0?cy-12-(big?86:80):cy+12,yw,big?86:80,o.yok):'') + `</div>`; };
const F9 = (f,d) => `<span class="ftn">${FN(f)}&thinsp;<span class="rm9">${d}°</span></span>`;
/* 右の 答え 3つ。a＝[[ことば, 答え, 番], …]（sin・cos・tan） */
const QA = (d,a,c='') => `<div class="qa5 v9 ${c}">${['sin','cos','tan'].map((f,i)=>`<div class="d-${f}"><div class="f">${F9(f,d)}</div><div class="lh w" data-s="${a[i][2]}">${a[i][0]}</div><div class="a"><b class="lh" data-s="${a[i][2]}">${a[i][1]}</b><i class="now gwv" data-wa="${a[i][2]}" data-wb="${a[i][2]+1}"></i></div></div>`).join('')}</div>`;
const NT = (a,b,t,c='') => N4(a,b,t,560,4,'l '+c), BT = (a,b,t) => B4(a,b,t,560,4,'l');
/* y軸に 下ろさない */
const MC = ok => { const cx=250, cy=205, R=165, X=cx-R*.866, Y=cy-R*.5; return `<svg class="vf5" width="500" height="400" viewBox="0 0 500 400"><circle class="u-c" cx="${cx}" cy="${cy}" r="${R}"/><path class="u-ax" d="M${cx-195} ${cy}H${cx+190}M${cx} ${cy+190}V${cy-190}"/><path class="u-ah" d="M${cx+198} ${cy}l-13 -6v12ZM${cx} ${cy-198}l-6 13h12Z"/>
  ${ok?`<path class="v-in" d="M${cx} ${cy}h-48A48 48 0 0 1 ${cx-41.6} ${cy-24}Z"/><path class="v-t f" d="M${X} ${cy}V${Y}"/><path class="u-sq" d="M${X+18} ${cy}v-18h-18"/><text class="i9" x="${cx-76}" y="${cy-18}">30°</text>`:`<path class="v-ng" d="M${cx} ${cy}v-32A32 32 0 0 0 ${cx-27.7} ${cy-16}Z"/><path class="v-g f" d="M${cx} ${Y}H${X}"/><path class="u-sq" d="M${cx-18} ${Y}v18h18"/><text class="i9 g" x="${cx-34}" y="${cy-50}">60°</text>`}
  <path class="u-r" d="M${cx} ${cy}L${X} ${Y}"/><circle class="u-p" cx="${X}" cy="${Y}" r="9"/><text class="u-tp" x="${X-24}" y="${Y-14}">P</text></svg>`; };
/* ○× は 太く 大きく、だめな 方は 図の 上にも 大きな × を 重ねる（先生の 指示） */
const OX = ok => `<svg class="ox9" width="60" height="60" viewBox="0 0 60 60">${ok?'<circle cx="30" cy="30" r="22"/>':'<path d="M10 10L50 50M50 10L10 50"/>'}</svg>`;
const XY = PG(`<div class="uh">線を 下ろすのは、<b class="x9">必ず x軸</b></div>`, `<div class="xy9"><div><h4>${OX(1)}<span>x軸へ</span></h4>${MC(1)}</div><div class="lh ng" data-s="1"><h4>${OX(0)}<span>y軸へ</span></h4>${MC(0)}<svg class="bx9" width="360" height="360" viewBox="0 0 360 360"><path pathLength="1" d="M20 20L340 340"/><path pathLength="1" d="M340 20L20 340"/></svg></div></div>` + BT(2,3,'使うのは <b>x軸との 間</b> の 角'));
/* 使う 三角形は 2つだけ */
/* 1つずつ：角度の 入った 三角形（n 番）→ 辺の 比（n+1 番）。先生の 指示 */
const T9 = (P,s,a,n) => [['','',''],s].map((v,i)=>`<div class="gwv" data-wa="${n+i}" data-wb="${i?99:n+1}">${TRI({cls:'t9',P,w:520,h:390,x:0,y:0,td:54,vx:false,sides:[['A','B',v[0],'sha',34],['B','C',v[1],'tat',30],['C','A',v[2],'yok',36]],angs:a,on:{sha:0,tat:0,yok:0}})}</div>`).join('');
/* 比の 枠 □：□：□（三角形と 同時に 出して 発問 → 次で 中に 入る。先生の 指示） */
const RB9 = (n,v) => `<div class="rb9 lh" data-s="${n}">${v.map(x=>`<i><b class="lh" data-s="${n+1}">${x}</b></i>`).join('<em>：</em>')}</div>`;
const TW = PG(`<div class="uh">使う 三角形は <b class="x9">2つだけ</b></div>`, `<div class="tw9"><div>${T9({A:[60,290],B:[419,83],C:[419,290]},['2','1','√3'],[{v:'A',lab:'30°',r:64,ld:98},{v:'B',lab:'60°',r:40,ld:66}],1)}${RB9(1,['1','2',R3])}</div><div>${T9({A:[120,290],B:[345,65],C:[345,290]},['√2','1','1'],[{v:'A',lab:'45°',r:56,ld:86},{v:'B',lab:'45°',r:56,ld:86}],3)}${RB9(3,['1','1',R2])}</div></div>`);
/* 例1：プリントと 同じ 4つの 枠（① ② ／ ③ ④）を はじめから 全部 見せ、いま 書く 枠だけ 赤い ふち（先生の 指示：どこに 何を 書くか わかる ように）。座標は プリントの pt（make_kakucho.py の page3）×K4 */
/* tan ＝ 横分の縦：図の 数を 濃い 色で 塗り、同じ 色の まま 分数に 入れる（先生の 指示。割り算の 式には しない） */
const TF = (t,y) => `<span class="tf9"><b class="c-t">${t}</b><b class="c-y">${y}</b></span>`;
/* ① の 図：単位円だけ（1）→ 動径が 150° まで 回って 点P（2）→ 直角三角形（3）→ 残りの 角に 注目（4、四角は まだ 出さない）→ 30°（5）。先生の 指示 */
const F1 = (cx,cy,R,X,Y,a) => { const q=x=>x*Math.PI/180, r=11; return `<path class="v-in sv" data-s="4" d="${a(34,150,180)}"/><g class="gwv" data-wa="4" data-wb="5"><path class="lk9" d="${a(56,150,180)}"/></g>
  <g class="sv dr9" data-s="2"><path class="d-a" pathLength="150" d="M${cx+r} ${cy}A${r} ${r} 0 0 0 ${cx+r*Math.cos(q(150))} ${cy-r*Math.sin(q(150))}"/></g>
  <g class="sv dt9" data-s="3"><path class="v-t" pathLength="1" d="M${X} ${Y}V${cy}"/><path class="v-y" pathLength="1" d="M${X} ${cy}H${cx}"/><path class="u-sq" d="M${X+12} ${cy}v-12h-12"/></g>
  <g class="sv dr9" data-s="2"><path class="u-r" style="transform-origin:${cx}px ${cy}px" d="M${cx} ${cy}H${cx+R}"/><g class="d-p"><circle class="u-p" cx="${X}" cy="${Y}" r="6"/><text class="u-tp" x="${X-13}" y="${Y-15}">P</text><text x="${cx+44}" y="${cy-17}">150°</text></g></g>`; };
const K4 = 1.76, S4 = (i, cap, on, late, body) => { const K=K4, cx=150*K, cy=67.5*K, R=56*K, X=cx-R*.866, Y=cy-R*.5, a=(r,f,t)=>{ const q=x=>x*Math.PI/180; return `M${cx} ${cy}L${cx+r*Math.cos(q(f))} ${cy-r*Math.sin(q(f))}A${r} ${r} 0 0 0 ${cx+r*Math.cos(q(t))} ${cy-r*Math.sin(q(t))}Z`; };
  return `<div class="s4p" style="left:${i%2*427}px;top:${(i>>1)*247}px"><svg width="417" height="238" viewBox="0 0 417 238"><circle class="u-c" cx="${cx}" cy="${cy}" r="${R}"/><path class="u-ax" d="M${cx-117} ${cy}H${cx+115}M${cx} ${cy+110}V${cy-104}"/><path class="u-ah" d="M${cx+123} ${cy}l-12 -5v10ZM${cx} ${cy-112}l-5 12h10Z"/>${i===0?F1(cx,cy,R,X,Y,a):`<path class="v-in" d="${a(34,150,180)}"/><path class="u-arc" d="${a(22,0,150)}"/><path class="v-y" d="M${cx} ${cy}H${X}"/><path class="v-t" d="M${X} ${cy}V${Y}"/><path class="u-sq" d="M${X+12} ${cy}v-12h-12"/><path class="u-r" d="M${cx} ${cy}L${X} ${Y}"/>${i===3?`<path class="lv9 v-t gwv" data-wa="24" data-wb="26" d="M${X} ${cy}V${Y}"/><path class="lv9 v-y gwv" data-wa="26" data-wb="28" d="M${cx} ${cy}H${X}"/>`:''}<circle class="u-p" cx="${X}" cy="${Y}" r="6"/><text class="u-tp" x="${i===3?X+9:X-13}" y="${i===3?Y-19:Y-15}">P</text><text x="${cx+44}" y="${cy-17}">150°</text>`}</svg>
    <h5><i>${'①②③④'[i]}</i>${cap}</h5>${body}${on.map(([p,q,c])=>`<u class="gwv ${c||''}" data-wa="${p}" data-wb="${q}"></u>`).join('')}<s class="gwv" data-wa="0" data-wb="${late}"></s></div>`; };
/* 枠の 中の 欄：[色, x, y, 横, 縦（pt）, 出す 番, 中身, 赤い ふちの 番…] */
const Z4 = (k,x,y,w,h,n,t,...hot) => `<div class="vb on b-${k}" style="left:${x*K4}px;top:${y*K4}px;width:${w*K4}px;height:${h*K4}px">${Array.isArray(t)?`<span class="lh" data-s="${n}">${t[0]}</span><em class="sgf sv f-${k}" data-s="17">${t[1]}</em>`:`<span class="lh" data-s="${n}">${t}</span>`}${[n,...hot].map(m=>`<i class="now gwv" data-wa="${m}" data-wb="${m+1}"></i>`).join('')}</div>`;
const IN4 = n => `<div class="vin${n===5?'':' nb'}" style="left:${103*K4}px;top:${(67.5-15.7)*K4}px;width:${25*K4}px;height:${14.5*K4}px">${n===5?'<b class="sv" data-s="5"></b>':''}<span class="sv" data-s="${n}">30°</span>${n===5?'<i class="now gwv" data-wa="5" data-wb="6"></i>':''}</div>`;
const G4 = (c,x,y,w,t,...hot) => `<div class="g4 gc4-${c}" style="left:${x*K4}px;top:${y*K4}px;width:${w*K4}px"><span class="sv" data-s="19">${t}</span><em class="sv" data-s="19"></em>${c==='sha'?`<strong class="hi9 h-sha gwv" data-wa="19" data-wb="21">${t}</strong>`:`<u class="fr9 gwv" data-wa="${c==='tat'?25:27}" data-wb="${c==='tat'?26:28}"></u><strong class="hi9 h-${c} gwv" data-wa="28" data-wb="31">${t}</strong>`}</div>` + Z4(c,x+w/2-10.5,y+20,21,20,c==='sha'?21:22,'2',...hot) + (c==='sha'?`<div class="eq1 lh" data-s="21" style="left:${(x+w+1.5)*K4}px;top:${(y+5)*K4}px">＝<b>1</b></div>`:'');   /* 先に 斜めだけ 2/2 ＝ 1（21）→ 次で 縦・横も 2で 割る（22）。先生の 指示 */
const px4=150-56*.866, my4=67.5-14, mx4=(150+px4)/2;
const T4 = (a,b,n,t,box) => W1(a,b,`${n?`<i class="t4n">${n}</i>`:''}${t}`,`left:882px;top:80px`,'n4 l t4x'+(box?' box':''));
/* ズーム：書く 枠を 2倍に → 終わったら 4つに 戻る → 次の 枠（先生の 指示）。[枠, 始まり, 終わり] */
const ZM = [[0,1,6],[1,7,10],[2,11,17],[3,19,23],[3,28,30]], ZT = i => `translate(${3-(i%2*427+2)*2}px,${58-((i>>1)*247+4)*2}px) scale(2)`;
/* ③ で 思い出す 30° の 直角三角形（右の 列）。辺の 比は あとから 出る */
const REM = [[12,13,'','',''],[13,17,'2','1','√3']].map(([a,b,p,q,r])=>`<div class="rem9 gwv" data-wa="${a}" data-wb="${b}">${TRI({cls:'t9',P:{A:[22,170],B:[230,50],C:[230,170]},w:290,h:230,x:0,y:0,td:40,vx:false,sides:[['A','B',p,'sha',32],['B','C',q,'tat',26],['C','A',r,'yok',34]],angs:[{v:'A',lab:'30°',r:44,ld:78}],on:{sha:0,tat:0,yok:0},hl:p?[['tat',14,15],['sha',15,16],['yok',16,17]]:[]})}</div>`).join('');
/* ③ の 最後（17）：4つの 画面に 戻ってから、② の ＋・− が 矢印に そって ③ の 数の 左に 移る。数は 動かさない（先生の 指示） */
const SGA = `<svg class="sga gwv" data-wa="17" data-wb="18" width="844" height="485" viewBox="0 0 844 485">${[['tat',552,112,128,318],['yok',622,160,184,371]].map(([k,x,y,X,Y])=>{ const a=Math.atan2(Y-y,X-x), h=t=>`${X-16*Math.cos(a+t)} ${Y-16*Math.sin(a+t)}`; return `<g class="f-${k}"><path class="l" pathLength="1" d="M${x} ${y}L${X-10*Math.cos(a)} ${Y-10*Math.sin(a)}"/><path class="h" d="M${X} ${Y}L${h(.5)}L${h(-.5)}Z"/></g>`; }).join('')}<rect x="558" y="73" width="42" height="42" rx="6"/><rect class="b" x="627" y="126" width="42" height="42" rx="6"/></svg>`;
const EX1 = PG(`<div class="uh"><span class="ex5">例1</span>　150° の 三角比</div>`, `<div class="z9">${ZM.map(([i,a,b])=>`<div class="z9i" data-wa="${a}" data-wb="${b}" style="--zt:${ZT(i)}">`).join('')}<div class="s4w">`
  + S4(0,'角を書く',[[1,6]],1,IN4(5))
  + S4(1,'＋・−を書く',[[7,10]],7,IN4(7)+Z4('tat',px4-27,my4-12,24,24,8,'＋')+Z4('yok',mx4-12,71.5,24,24,9,'−'))
  + S4(2,'比を書く',[[11,17]],11,IN4(11)+Z4('tat',px4-27,my4-12,24,24,14,['1','＋'])+Z4('yok',mx4-19,71.5,38,25,16,[R3,'−'])+Z4('sha',117,19,24,24,15,'2'))
  + S4(3,'斜めで 割る',[[19,23],[28,30],[24,28,'src'],[30,31,'src']],19,IN4(19)+G4('tat',px4-27,my4-21,24,'1')+G4('yok',mx4-19,70,38,M3)+G4('sha',117,5,24,'2'))
  + SGA + `</div><div class="a4w">${[['sin',FRC('1','2')],['cos','−'+FRC(R3,'2')],['tan','−'+FRC('1',R3)]].map(([f,v],i)=>`<div><span>${F9(f,150)} ＝</span><div class="a">${i<2?`<em class="lw9 gwv nm-${f}" data-wa="${24+i*2}" data-wb="${25+i*2}">${'縦横'[i]}の<br>長さ</em>`:''}<b class="lh" data-s="${[25,27,30][i]}">${v}</b><i class="now gwv" data-wa="${[24,26,30][i]}" data-wb="${[26,28,31][i]}"></i></div></div>`).join('')}</div>${'</div>'.repeat(ZM.length+1)}` + REM
  + T4(0,1,'','<b>4つの ステップ</b><br>で 求めよう',1) + T4(1,2,'①','<b>半径 1</b> の 円') + T4(2,3,'①',`<b>150°</b> 回る<br>→ 点${PP}`) + T4(3,4,'①','x軸に 向かって<br><b>垂直な 線</b><br>→ 直角三角形') + T4(4,5,'①','<b>x軸との 間</b> の<br>角は？') + T4(5,6,'①','180° − 150°<br>＝ <b>30°</b>')
  + T4(7,8,'②',`縦と 横は<br><b>＋？ −？</b>`) + T4(8,9,'②',`${PP} が <b>上</b><br>→ 縦は <b>＋</b>`) + T4(9,10,'②',`${PP} が <b>左</b><br>→ 横は <b>−</b>`)
  + T4(11,12,'③','<b>30°</b> の<br><b>直角三角形</b> を<br>思い出そう') + T4(12,13,'③',`辺の 比は？`) + T4(13,14,'③',`<b>1 ： 2 ： ${R3}</b>`) + T4(14,15,'③','向かい側は <b>1</b>') + T4(15,16,'③','斜めは <b>2</b>') + T4(16,17,'③',`残りは <b>${R3}</b>`) + T4(17,18,'③','最後に、②の<br><b>＋・−</b> を つける')
  + T4(19,20,'④','分子の <b>2</b> に<br>注目！') + T4(20,21,'④','ここを <b>1</b> に<br>したい') + T4(21,22,'④',`<b>斜めの 2</b> で 割る<br><b>${FRC('2','2')} ＝ 1</b>`) + T4(22,23,'④','全部 割る！<br><b>縦も 横も</b><br><b>2</b> で 割る')
  + ['sin','cos'].map((f,i)=>{ const w=`${FN(f)} は<br><b class="nm-${f}">${'縦横'[i]}の 長さ</b>`; return T4(24+i*2,26+i*2,'',w); }).join('')   /* 先に「縦の 長さ」（図の 線が 光る）→ 次で 値。先生の 指示 */
  + T4(28,29,'④',`${FN('tan')} は<br><b class="nm-sin">縦</b>と <b class="nm-cos">横</b>の<br><b>分子だけ</b> 見る`) + T4(29,30,'④',`<b class="nm-cos">横</b>分の <b class="nm-sin">縦</b><br>${TF('1',M3)}`) + T4(30,31,'',`${TF('1',M3)} ＝ −${FRC('1',R3)}<br><small>− は 前に 出す</small>`), 'uq94');
/* 例2・問：図 → 比 → 値。m＝A（色の 欄 あり）・B（なし）・C（点P も 自分で かく） */
const V9 = {120:['2',R3,'−1'],210:['2','−1',M3],135:[R2,'1','−1'],240:['2',M3,'−1'],315:[R2,'−1','1'],60:['2',R3,'1'],45:[R2,'1','1'],330:['2','−1',R3],225:[R2,'−1','−1']};
const A9 = (d) => { const [s,t,y]=V9[d], sg=x=>x[0]==='−'?['−',x.slice(1)]:['',x], [a,b]=sg(t), [c,e]=sg(y), m=(a?1:0)^(c?1:0)?'−':'';
  return [a+FRC(b,s), c+FRC(e,s), m+(b===e?'1':e==='1'?b:FRC(b,e))]; };
const IN9 = d => d<90?`そのまま <b>${d}°</b>`:d<180?`180° − ${d}° ＝ <b>${180-d}°</b>`:d<270?`${d}° − 180° ＝ <b>${d-180}°</b>`:`360° − ${d}° ＝ <b>${360-d}°</b>`;
const SG9 = d => `${PP} は <b>${d<180?'上':'下'}・${d<90||d>270?'右':'左'}</b> → 縦 <b>${d<180?'＋':'−'}</b>、横 <b>${d<90||d>270?'＋':'−'}</b>`;
const TN9 = (d,k) => { const [,t,y]=V9[d]; return NT(k,k+1,`<b class="nm-cos">横</b>分の <b class="nm-sin">縦</b> ＝ ${TF(t,y)} ＝ ${A9(d)[2]}`,'tn5'); };
/* 比 → 斜めの 辺の 長さで 分数に（f 番）→ tan（m 番）で 分子を 塗る。例1 の ④ と 同じ（先生の 指示） */
const SC9 = (k,s) => NT(k,k+1,`斜めを <b>1</b> に → 全部 <b>${s}</b> で わる`) + NT(k+1,k+2,`${FN('sin')} ＝ <b class="nm-sin">縦</b>の 長さ`) + NT(k+2,k+3,`${FN('cos')} ＝ <b class="nm-cos">横</b>の 長さ`);
const W9 = ['<b class="nm-sin">縦</b>','<b class="nm-cos">横</b>','<b class="nm-cos">横</b>分の <b class="nm-sin">縦</b>'];
const RM9 = (a,d) => { const v=Math.min(d%180,180-d%180); return NT(a,a+1,`<b>${v}° の 直角三角形</b> → ${v===45?`1：1：${R2}`:`1：2：${R3}`}`); };
/* 比は 1 → 2 → √3（45° は 1 → 1 → √2）の 順、＋・− は 最後に まとめて（先生の 指示） */
const RT9 = (k,v,s,n,g,m) => k==='sha' ? {v:s,s,n,f:g+1} : {v,s,n,g,f:g+1,m};   // n＝比、g＝＋・−、f＝分母が 付く、m＝tan で 塗る
const TR9 = (k,d) => NT(k,k+1,`<b>${d}°</b> 回る → 点${PP}`);
const EX2 = (n,d) => { const [s,t,y]=V9[d], a=A9(d), one=t.replace('−','')==='1', v=Math.min(d%180,180-d%180), N=v===45?{tat:5,yok:6,sha:7}:one?{tat:5,sha:6,yok:7}:{yok:5,sha:6,tat:7}; return PG(`<div class="uh"><span class="ex5">例2 ${n}</span>　${d}°</div>`,
  VF({d,p:1,t:2,a:3,box:1,rg:{tat:10,yok:11},sha:RT9('sha',s,s,N.sha,8),tat:RT9('tat',t,s,N.tat,8,12),yok:RT9('yok',y,s,N.yok,8,12)}) + QA(d,a.map((v,i)=>[W9[i],v,10+i]))
  + TR9(1,d) + BT(2,3,'<b>x軸に 向かって 垂直な 線</b>') + NT(3,4,IN9(d)) + RM9(4,d) + (v===45 ? NT(5,6,'縦は <b>1</b>') + NT(6,7,'横も <b>1</b>') + NT(7,8,`斜めは <b>${R2}</b>`) : NT(5,6,one?`${v}° の 向かい側は <b>1</b>`:`30° の 向かい側（横）が <b>1</b>`) + NT(6,7,'斜めは <b>2</b>') + NT(7,8,`残りは <b>${R3}</b>`)) + NT(8,9,SG9(d)) + SC9(9,s) + TN9(d,12)); };
const Q9 = (tag,n,d) => { const [s,t,y]=V9[d], a=A9(d), k=1;   /* はじめは 単位円 だけ（先生の 指示） */ return PG(ptag('プリント問題⑤-3'+UP(tag))+`<div class="uh p">${n}　${d}°</div>`,
  VF({d,p:k,t:k+1,a:k+1,rg:{tat:k+6,yok:k+7},box:tag==='A',sha:RT9('sha',s,s,k+3,k+4),tat:RT9('tat',t,s,k+3,k+4,k+8),yok:RT9('yok',y,s,k+3,k+4,k+8)}) + QA(d,a.map((v,i)=>[W9[i],v,k+6+i]))
  + TR9(k,d) + NT(k+1,k+2,IN9(d)) + RM9(k+2,d) + NT(k+3,k+4,'比を 書く') + NT(k+4,k+5,SG9(d)) + SC9(k+5,s) + TN9(d,k+8), 'tq9'); };
/* 付録（理系は 必ず） */
const furo = PG('', `<div class="tdh">付録に 続きが ある</div>
  <div class="fw4 u9"><div class="lh" data-s="1"><span><b>理系</b>で 大学に 進学したい人</span><i>➜</i><em>必ず やる！</em></div><div class="lh" data-s="2"><span><b>看護・情報系</b>などに 進みたい人</span><i>➜</i><em class="b">やっておいた方が いい</em></div></div>
  <div class="fk4 u9a lh" data-s="3"><span class="hr">付録</span><b>${UP('No.4')}</b><span>⑤-6　三角比の表を 使う 角</span><small>130° など</small></div><div class="fk4 u9b lh" data-s="3"><span class="hr">付録</span><b>${UP('No.5')}</b><span>⑤-7　三角比の値を 満たす 角</span><small>値 → 角</small></div>`, 'ufuro');
const TODO = rows => `<div class="tdh">今から <b>やること</b></div><div class="tdl">${rows.map(([t,sub,items],i)=>`<div class="tdr lh" data-s="${i+1}"><i>${i+1}</i><div class="tdt">${t}${sub?`<small>${sub}</small>`:''}</div>${items.length?`<div class="tdc n${items.length}">${items.map(([n,m])=>`<div><b>${n}</b><span>${m}</span></div>`).join('')}</div>`:''}</div>`).join('')}</div>`;
const todo = PG('', TODO([['プリントの続き',UP('No.13・14'),[[`⑤-3${UP('A')}`,'2問'],[`⑤-3${UP('B')}`,'2問'],[`⑤-3${UP('C')}`,'4問'],['⑤-4','表']]],['演習プリント','<em>あとで 提出</em>',[['演習12','表'],['演習13','図を かいて 値']]],['問題集','',[]]]));
/* ⑤-4 表：1列ずつ。上の 半円で 点P が 動く */
const DG=[0,30,45,60,90,120,135,150,180], h2=FRC('1','2'), q2=FRC('1',R2), t2=FRC(R3,'2'), q3=FRC('1',R3), ng=x=>'−'+x;
const TB9={sin:['0',h2,q2,t2,'1',t2,q2,h2,'0'],cos:['1',t2,q2,h2,'0',ng(h2),ng(q2),ng(t2),'−1'],tan:['0',q3,'1',R3,'なし',ng(R3),'−1',ng(q3),'0']};
/* ⑤-4：sin → cos → tan の 順に 1行ずつ（単位円の 動きを 3回）。図の 長さ・傾きを 見て 数が さっと 出る ように（先生の 指示）。
   左＝めやす LD（長さ・傾きの ことば ↔ 数）、右＝斜めを 1 に した 直角三角形 ST（図と 同じ 向き） */
const LI = {sin:[0,1,2,3,4,3,2,1,0],cos:[4,3,2,1,0,1,2,3,4],tan:[0,1,2,3,4,3,2,1,0]}, LN=[0,.5,.7071,.866,1];
const LD = f => { const T=f==='tan', W=T?['平ら','ゆるい','中くらい','急','垂直']:['ない','短い','中くらい','長い','半径いっぱい'], V=T?['0',q3,'1',R3,'なし']:['0',h2,q2,t2,'1'];
  return `<div class="ld9 l-${f}"><h5>${T?'線の 傾き':(f==='sin'?'縦':'横')+'の 長さ'}</h5>${W.map((w,i)=>`<div class="${V[i].includes('gfr')?'f9r':''}"><span>${w}</span><svg width="84" height="40" viewBox="0 0 84 40">${T?(()=>{ const a=[0,30,45,60,90][i]*Math.PI/180, r=i?19:30, x=r*Math.cos(a), y=r*Math.sin(a); return `<path d="M${42-x} ${20+y}L${42+x} ${20-y}"/>`; })():i?`<path d="M4 20h${76*LN[i]}"/>`:'<circle cx="6" cy="20" r="4"/>'}</svg><b>${V[i]}</b>${LI[f].map((k,n)=>k===i?`<i class="now gwv"${Z54(f,n+1)} data-wa="${n+1}" data-wb="${n+2}"></i>`:'').join('')}</div>`).join('')}</div>`; };
const ST = (d,f,n) => { const v=Math.min(d,180-d), W=290, H=246, at=`class="st4 gwv"${Z54(f,n)} data-wa="${n}" data-wb="${n+1}"`; if(v===0||v===90) return `<div ${at}><p>三角形に<br>ならない</p></div>`;
  const S=182, a=v*Math.PI/180, w=S*Math.cos(a), h=S*Math.sin(a), m=d>90?-1:1, ox=145-m*w/2, oy=108+h/2, X=ox+m*w, Y=oy-h, V={30:[h2,t2],45:[q2,q2],60:[t2,h2]}[v], on={sin:[1,0],cos:[0,1],tan:[1,1]}[f], r=30;
  return `<div ${at}><svg width="${W}" height="${H}" viewBox="0 0 ${W} ${H}"><path class="p" d="M${ox} ${oy}h${m*r}A${r} ${r} 0 0 ${m>0?0:1} ${ox+m*r*Math.cos(a)} ${oy-r*Math.sin(a)}Z"/><path class="q" d="M${X-m*14} ${oy}v-14h${m*14}"/><path class="y${on[1]?' o':''}" d="M${ox} ${oy}H${X}"/><path class="t${on[0]?' o':''}" d="M${X} ${oy}V${Y}"/><path class="s" d="M${ox} ${oy}L${X} ${Y}"/><text x="${ox+m*(v===60?43:60)}" y="${oy-(v===60?27:v===45?19:14)}">${v}°</text></svg>
    <b class="s" style="left:${(ox+X)/2-m*18*Math.sin(a)}px;top:${(oy+Y)/2-18*Math.cos(a)}px">1</b><b class="t${on[0]?' o':''}" style="left:${X+m*28}px;top:${(oy+Y)/2}px">${V[0]}</b><b class="y${on[1]?' o':''}" style="left:${(ox+X)/2}px;top:${oy+36}px">${V[1]}</b></div>`; };
const Z54 = (f,n) => f==='sin'&&n===1?' style="--vd:2s;--ld:1.8s"':f==='sin'&&n===9||f==='cos'&&n===5?' style="--vd:2.9s;--ld:2.7s"':'';   /* 長さ 0：線が ギューッと 伸びて 0 に もどって から 数を 出す（先生の 指示） */
const T54 = f => { const F=['sin','cos','tan'], q=F.indexOf(f), what={sin:'<b class="nm-sin">縦の 長さ</b>',cos:'<b class="nm-cos">横の 長さ</b>',tan:'<b>線の 傾き</b>'}[f];
  return PG(`<div class="uh"><span class="ex5">⑤-4</span>　${FN(f)} は ${what}</div>`, `<div class="gwv u54" data-wa="1" data-wb="99">`+UC({cls:'hf9',W:500,H:290,cx:250,cy:250,R:196,x:342,y:8,one:1,pr:8,ang:[[0,0],...DG.map((d,i)=>[i+1,d])],...(f==='sin'?{tat:[1],pl:['tat',1,9]}:f==='cos'?{yok:[1],dot:1,pl:['yok',5]}:{line:[1]})})+'</div>'
  + LD(f) + `<div class="st0 gwv" data-wa="0" data-wb="1"><p>${{sin:'まずは',cos:'次は',tan:'最後は'}[f]} ${FN(f)} を 見よう！</p><p class="q">見るのは ${what} だけ</p></div>`   /* いきなり 0° を 出さない（先生の 指示） */
   + DG.map((d,i)=>ST(d,f,i+1)).join('')
  + `<div class="tb9 t54"><div class="t9r h"><span></span>${DG.map((d,i)=>`<span>${d}°<i class="now gwv" data-wa="${i+1}" data-wb="${i+2}"></i></span>`).join('')}</div>${F.map((g,k)=>`<div class="t9r${k===q?' cu':''}"><span class="h">${FT(g)}</span>${TB9[g].map((v,i)=>`<span>${k<q?`<b>${v}</b>`:k===q?`<b class="lh" data-s="${i+1}"${Z54(f,i+1)}>${v}</b><i class="now gwv" data-wa="${i+1}" data-wb="${i+2}"></i>`:''}</span>`).join('')}</div>`).join('')}</div>`
  + (f==='cos'?W1(6,10,'<b>左</b>に あるから <b>−</b>','left:846px;top:4px','n4 tn9 sg5'):f==='tan'?W1(6,9,'<b>右下がり</b>だから <b>−</b>','left:846px;top:4px','n4 tn9 sg5')+W1(10,99,`90°を こえると<br>${FN('sin')} → <b>同じ</b><br>${FN('cos')}・${FN('tan')} → <b>−</b> が つく`,'left:846px;top:60px','n4 box tn9'):''), 'tq9'); };
DECK = {title:'⑤-3・⑤-4 三角比の値', pages:[
  {name:'表紙', html:coverF(KK, '三角比の <span class="mk">値</span>', '90°を 超える 角の 値を 求める', '直角三角形を 作れば、わかる', fpol('垂直な 線', '直角三角形', '1：2：'+R3), 'x軸に 垂直な 線')},
  {name:'使う 三角形は 2つだけ', html:TW}, {name:'例1　150°', html:EX1},
  {name:'例2 ⑴　120°', html:EX2('⑴',120)}, {name:'例2 ⑵　225°', html:EX2('⑵',225)}, {name:'線は 必ず x軸へ', html:XY},   /* 注意は 例の あと・問題の 前に（先生の 指示） */
  {name:'付録の 案内', html:furo}, {name:'今から やること', html:todo},
  ...[['A','⑴',135],['A','⑵',240],['B','⑴',315],['B','⑵',60],['C','⑴',45],['C','⑵',120],['C','⑶',330],['C','⑷',210]].map(([t,n,d])=>({name:`⑤-3${t} ${n}`, html:Q9(t,n,d)})),
  {name:'⑤-4 sin（縦の 長さ）', html:T54('sin')}, {name:'⑤-4 cos（横の 長さ）', html:T54('cos')}, {name:'⑤-4 tan（傾き）', html:T54('tan')}
]};
'''

# ⑤-5 三角比の相互関係（No.15、2027-01-01）。いちばん 大事＝やることは ④-1 と 同じ、ちがうのは ＋・− だけ（90°≦θ≦180° → P は 左 → 横は −）。まちがえやすい 所＝x＝√5 と 求めた あと、図に − を つけ忘れる
D55 = r'''
const KK = GK + '　⑤-5', PP = UP('P'), X = '<i class="v">x</i>', XX = `${X}²`, SL = {sha:'斜',tat:'縦',yok:'横'}, HAN = `90° ≦ ${TH} ≦ 180°`;
const TF = (t,y) => `<span class="tf9"><b class="c-t">${t}</b><b class="c-y">${y}</b></span>`;
/* 分数の 札：上と 下を 辺の 色で（k＝tat・yok・sha） */
const CC = (a,ak,b,bk) => `<span class="tf9"><b class="c5-${ak}">${a}</b><b class="c5-${bk}">${b}</b></span>`;
/* 円と 直角三角形（x・y・R は px。tr＝三角形を 出す 番、0 なら はじめから） */
const CT = (cx,cy,R,d,tr,w,h) => { const t=d*Math.PI/180, PX=cx+R*Math.cos(t), PY=cy-R*Math.sin(t), at=AT(tr), e=R*1.13, q=R*.11;
  return `<svg class="ct5" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}"><circle class="u-c" cx="${cx}" cy="${cy}" r="${R}"/><path class="u-ax" d="M${cx-e} ${cy}H${cx+e}M${cx} ${cy+e}V${cy-e}"/><path class="u-ah" d="M${cx+e+9} ${cy}l-12 -5v10ZM${cx} ${cy-e-9}l-5 12h10Z"/><g class="${at.c}"${at.t}><path class="v-y" d="M${cx} ${cy}H${PX}"/><path class="v-t" d="M${PX} ${cy}V${PY}"/><path class="u-sq" d="M${PX+q} ${cy}v${-q}h${-q}"/><path class="u-r" d="M${cx} ${cy}L${PX} ${PY}"/><circle class="u-p" cx="${PX}" cy="${PY}" r="${R>140?9:6}"/><text class="u-tp" x="${PX-R*.13}" y="${PY-R*.13}">P</text></g></svg>`; };
/* 欄：[色, x, y, 横, 縦, 中身の 並び [[番, 消える 番（なければ 残る）, html], …], 塗る 番 [a,b]] */
const BX = (k,x,y,w,h,L,hi,cls='') => `<div class="bx5 k-${k} ${cls}" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px">${L.map(([a,b,t])=>`<span class="${b!=null?'gwv':'lh'}" ${b!=null?`data-wa="${a}" data-wb="${b}"`:`data-s="${a}"`}>${t}</span><i class="now gwv" data-wa="${a}" data-wb="${a+1}"></i>`).join('')}${(hi||[]).map(([a,b,c])=>`<strong class="hi5 gwv" data-wa="${a}" data-wb="${b}">${c||L[L.length-1][2].replace('＋','')}</strong>`).join('')}</div>`;
/* ちがうのは ＋・− だけ */
const DIF = PG(`<div class="uh">④-1 と 同じ。ちがうのは <b class="x9">＋・−</b> だけ</div>`, UC({W:580,H:540,cx:290,cy:280,R:200,x:14,y:76,ang:[[0,48],[1,132]],tat:[0],yok:[0],sq:[0]})
  + `<div class="say5 h9"><div class="gwv" data-wa="0" data-wb="1"><span>④-1：<b>90° より 小さい</b></span><em class="q9">縦も 横も ＋</em></div><div class="sv" data-s="1"><span>⑤-5：<b>${HAN}</b></span><em>${PP} は <b class="x9">左</b></em><div class="lh" data-s="2"><em class="y9">横だけ −</em></div></div></div>`);
/* 例：プリント No.15 の 枠（座標は make_kakucho.py の page7 の pt × K5）。書く ところを ズーム → 全体 → 次（⑤-3 の 例1 と 同じ） */
const K5 = 1.8, D5 = 180-Math.asin(2/3)*180/Math.PI, ox5 = 4, oy5 = 6;
const Z5 = [[1,5,14,2,1.5],[13,15,14,2,1.5],[16,20,-4,72,1.5]];   // [始まり, 終わり, 左上の x・y（pt）, 倍率]。6〜12（計算）は ズーム しない＝左の 図を 見ながら 三平方の 式を 書く（先生の 指示）
const b5 = (k,x,y,w,h,L,hi,c) => BX(k,x*K5,y*K5,w*K5,h*K5,L,hi,c), at5 = (x,y,t,c='') => `<div class="tx5 ${c}" style="left:${x*K5}px;top:${y*K5}px">${t}</div>`;
const AR5 = (x,y,c='#7f7f7f') => `<svg class="ar5" style="left:${x*K5}px;top:${y*K5}px" width="40" height="22" viewBox="0 0 40 22"><path d="M10 0H30V11H40L20 22L0 11H10Z" fill="${c}"/></svg>`;
const T5 = (a,b,t,box) => W1(a,b,t,'left:882px;top:80px','n4 l t4x'+(box?' box':''));
const cx5=105, cy5=150, R5=60, px5=cx5+R5*Math.cos(D5*Math.PI/180), py5=cy5-R5*Math.sin(D5*Math.PI/180);
/* 式の 中の 数：その 番だけ 図と 同じ 色で 光る */
const TK5 = (k,t) => `<b class="tk5">${t}<em class="k5-${k} gwv" data-wa="7" data-wb="8">${t}</em></b>`;
const EX5R = PG(`<div class="uh h5"><span class="ex5">例</span>　${FT('sin')} ＝ ${FRC('2','3')} のとき、${FT('cos')} と ${FT('tan')} の 値<small>${HAN}</small></div>`, `<div class="z9 z5">${Z5.map(([a,b,x,y,k])=>`<div class="z9i" data-wa="${a}" data-wb="${b}" style="--zt:translate(${(-x*K5*k).toFixed(1)}px,${(-y*K5*k).toFixed(1)}px) scale(${k})">`).join('')}<div class="ex5r">`
  + `<div class="gb5" style="left:${26*K5}px;top:${4*K5}px;width:${158*K5}px;height:${56*K5}px"></div>` + at5(30,16,`${FT('sin')} ＝ <span class="fr5"><span>2</span><i></i><span>3</span></span>`,'on')
  + `<svg class="ar5" style="left:${108*K5}px;top:${8*K5}px" width="68" height="90" viewBox="0 0 68 90"><path d="M64 22H12" stroke="#76923c" stroke-width="3"/><path d="M14 15L0 22L14 29Z" fill="#76923c"/><path d="M64 67H12" stroke="#c00000" stroke-width="3"/><path d="M14 60L0 67L14 74Z" fill="#c00000"/></svg>`
  + b5('tat',148,8,30,23,[[2,null,'縦']]) + b5('sha',148,33,30,23,[[2,null,'斜']]) + AR5(94,64)
  + `<div class="ci5" style="left:0;top:${78*K5}px">${CT(cx5*K5,(cy5-78)*K5,R5*K5,D5,0,400,260)}</div>`
  + b5('sha',(cx5+px5)/2+1,(cy5+py5)/2-24,20,20,[[3,null,'3']],[[7,8],[17,18]]) + b5('tat',px5-30,(cy5+py5)/2-10,27,20,[[3,14,'2'],[14,null,'＋2']],[[7,8],[18,20]]) + b5('yok',(cx5+px5)/2-19,cy5+5,36,21,[[4,14,X],[14,null,'−'+SQ(5)]],[[7,8,X],[17,20]])
  + `<svg class="ar5" style="left:${180*K5}px;top:${158*K5}px" width="${38*K5}" height="${15*K5}" viewBox="0 0 38 15"><path d="M0 4H26V0L38 7.5L26 15V11H0Z" fill="#a9e6c7"/></svg>` + AR5(94,224)
  + at5(0,250,`${FT('cos')} ＝`) + b5('an',53,242,48,36,[[17,null,'−'+FRC(SQ(5),'3')]]) + at5(107,250,`${FT('tan')} ＝`) + b5('an',159,242,48,36,[[19,null,'−'+FRC('2',SQ(5))]])
  + `<s class="ve5 gwv" data-wa="0" data-wb="5"></s><s class="ve5 all gwv" data-wa="1" data-wb="5"></s><s class="ve5 all gwv" data-wa="13" data-wb="15"></s><s class="ve5 all r5 gwv" data-wa="16" data-wb="20"></s>`
  + `<div class="gf5" style="left:${226*K5}px;top:${30*K5}px;width:${238*K5}px;height:${248*K5}px"></div>` + at5(238,37,'<b>三平方の定理</b>','t')
  + b5('bl',260,58,170,28,[[7,null,`${TK5('sha','3²')}&ensp;＝&ensp;${TK5('yok',XX)}&ensp;＋&ensp;${TK5('tat','2²')}`]],0,'fb5') + b5('bl',260,94,170,28,[[8,null,`9&ensp;＝&ensp;${XX} ＋ 4`]]) + at5(262,130,`<span>${XX} ＝</span>`) + b5('bl',306,130,124,28,[[9,null,'9 − 4']]) + at5(262,166,`<span>${XX} ＝</span>`) + b5('bl',306,166,124,28,[[10,null,'5']]) + AR5(357,199)
  + at5(266,215,`${X} ＝`) + b5('yok',306,215,124,28,[[11,null,SQ(5)]]) + at5(238,250,'※図に書くときは，＋・−をつける','nt5')
  + `</div>${'</div>'.repeat(Z5.length+1)}`
  + T5(0,1,'やることは<br><b>④-1 と 同じ</b>',1) + T5(1,2,'2 と 3 は<br>何の 長さ？') + T5(2,3,`${FT('sin')} ＝ ${CC('縦','tat','斜','sha')}`) + T5(3,4,'図に <b>長さ</b> を<br>書く') + T5(4,5,`残った <b class="nm-cos">横</b> を<br>${X} と おく`)
  + T5(6,7,`${X} を 求めたい<br>→ <b>三平方の定理</b>`) + T5(7,8,'<b class="t5-sha">斜</b>² ＝ <b class="t5-yok">横</b>² ＋ <b class="t5-tat">縦</b>²<br><small>左の 図から 入れる</small>') + T5(8,9,'2乗を 計算') + T5(9,10,'4 を 左へ<br>→ <b>引き算</b>') + T5(10,11,'9 − 4 ＝ 5') + T5(11,12,'<b>長さ</b>だから<br>＋ だけ')
  + T5(12,13,'図に もどる',1) + T5(13,14,`${PP} は <b>左</b><br>横は ＋？ −？`) + T5(14,15,`横は <b>−</b><br>つけ忘れ 注意！`,1)
  + T5(16,17,`${FT('cos')} ＝ ${CC('横','yok','斜','sha')}`) + T5(17,18,`${CC('−'+SQ(5),'yok','3','sha')} ＝ −${FRC(SQ(5),'3')}<br><small>− は 前に 出す</small>`) + T5(18,19,`<b class="nm-cos">横</b>分の <b class="nm-sin">縦</b><br>${TF('2','−'+SQ(5))}`) + T5(19,20,`${TF('2','−'+SQ(5))} ＝ −${FRC('2',SQ(5))}`)
  + T5(20,21,'<b>1つ</b> わかれば<br><b>残りの 2つ</b> も<br>求められた！',1), 'uq94 uq5');
/* 問：左に 円（点P から 自分で かく）、右に 計算 4行 → 図に ＋・− → 答え 2つ */
const Q5R = o => { const cx=270, cy=262, R=196, t=o.d*Math.PI/180, PX=cx+R*Math.cos(t), PY=cy-R*Math.sin(t), g=o.g, G5=(k,v)=>k===o.xr?[[3,8,X],[8,null,v]]:v.startsWith('＋')?[[2,8,v.slice(1)],[8,null,v]]:[[2,null,v]];
  const lb=(k,x,y,w,h)=>BX(k,x,y,w,h,G5(k,o.S[k]),o.hi[k],'nb');
  return PG(ptag('プリント問題⑤-5'+UP('A'))+`<div class="uh p h5">${o.n}　${FT(g[0])} ＝ ${g[3]||''}${FRC(g[1],g[2])}<small>${HAN}</small></div>`,
   `<div class="ci5" style="left:10px;top:112px">${CT(cx,cy,R,o.d,1,540,520)}${lb('sha',(cx+PX)/2+12,(cy+PY)/2-62,56,54)}${lb('tat',PX-96,(cy+PY)/2-27,88,54)}${lb('yok',(cx+PX)/2-50,cy+12,100,58)}</div>`
   + `<div class="ueq e5">${o.eq.map((r,i)=>`<div class="ur lh${i===3?' z':''}" data-s="${i+4}"><span class="ul">${r[0]}</span><span>＝</span><span class="uv">${r[1]}</span></div>`).join('')}</div>`
   + `<div class="an5">${o.an.map(([f,v],i)=>`<div><span>${FT(f)} ＝</span><div class="a"><b class="lh" data-s="${9+i}">${v}</b><i class="now gwv" data-wa="${9+i}" data-wb="${10+i}"></i></div></div>`).join('')}</div>` + o.t, 'uq5q'); };
const NQ=(a,b,t)=>N4(a,b,t,600,18,'l'), BQ=(a,b,t)=>B4(a,b,t,600,18,'l');
const QC = (m) => BQ(0,1,`まず ${PP} の <b>場所</b>`) + NQ(1,2,`${HAN} → ${PP} は <b>左</b>`);
const q1 = Q5R({n:'⑴',d:180-Math.asin(3/4)*180/Math.PI,g:['sin','3','4'],xr:'yok',S:{sha:'4',tat:'＋3',yok:'−'+SQ(7)},hi:{sha:[[9,10]],yok:[[9,11]],tat:[[10,11]]},eq:[['4²',`${XX} ＋ 3²`],['16',`${XX} ＋ 9`],[XX,'7'],[X,SQ(7)]],an:[['cos','−'+FRC(SQ(7),'4')],['tan','−'+FRC('3',SQ(7))]],
  t:QC()+NQ(2,3,`${FT('sin')} ＝ ${CC('縦','tat','斜','sha')}`)+NQ(3,4,`残った <b class="nm-cos">横</b> を ${X} と おく`)+NQ(4,5,'斜² ＝ 横² ＋ 縦²')+NQ(6,7,'9 を 左へ：16 − 9')+NQ(7,8,'長さだから ＋ だけ')+BQ(8,9,'図に もどって、横に <b>−</b> を つける')+NQ(9,10,`${CC('横','yok','斜','sha')} ＝ ${CC('−'+SQ(7),'yok','4','sha')}`)+NQ(10,11,`<b class="nm-cos">横</b>分の <b class="nm-sin">縦</b> ＝ ${TF('3','−'+SQ(7))}`)});
const q2 = Q5R({n:'⑵',d:180-Math.acos(3/5)*180/Math.PI,g:['cos','3','5','−'],xr:'tat',S:{sha:'5',tat:'＋4',yok:'−3'},hi:{sha:[[9,10]],yok:[[10,11]],tat:[[9,11]]},eq:[['5²',`3² ＋ ${XX}`],['25',`9 ＋ ${XX}`],[XX,'16'],[X,'4']],an:[['sin',FRC('4','5')],['tan','−'+FRC('4','3')]],
  t:QC()+NQ(2,3,`${CC('横','yok','斜','sha')} ＝ ${CC('−3','yok','5','sha')}　− は <b class="nm-cos">横</b>に`)+NQ(3,4,`残った <b class="nm-sin">縦</b> を ${X} と おく`)+NQ(4,5,'斜² ＝ 横² ＋ 縦²（横の <b>長さ</b> は 3）')+NQ(6,7,'9 を 左へ：25 − 9')+NQ(7,8,'長さだから ＋ だけ')+BQ(8,9,`${PP} は <b>上</b> → 縦は <b>＋</b> の まま`)+NQ(9,10,`${CC('縦','tat','斜','sha')} ＝ ${CC('4','tat','5','sha')}`)+NQ(10,11,`<b class="nm-cos">横</b>分の <b class="nm-sin">縦</b> ＝ ${TF('4','−3')}`)});
const TODO = rows => `<div class="tdh">今から <b>やること</b></div><div class="tdl">${rows.map(([t,sub,items],i)=>`<div class="tdr lh" data-s="${i+1}"><i>${i+1}</i><div class="tdt">${t}${sub?`<small>${sub}</small>`:''}</div>${items.length?`<div class="tdc n${items.length}">${items.map(([n,m])=>`<div><b>${n}</b><span>${m}</span></div>`).join('')}</div>`:''}</div>`).join('')}</div>`;
const todo = PG('', TODO([['プリントの続き',UP('No.15'),[[`⑤-5${UP('A')} ⑴`,`${FN('sin')} から`],[`⑤-5${UP('A')} ⑵`,`${FN('cos')} から`]]],['演習プリント','<em>あとで 提出</em>',[['演習14','三角比の相互関係']]],['問題集','',[]]]));
DECK = {title:'⑤-5 三角比の相互関係', pages:[
  {name:'表紙', html:coverF(KK, '三角比の <span class="mk">相互関係</span>', '90°を 超える 角でも、④-1 と 同じ', 'ちがうのは ＋・− だけ', fpol(FN('sin'), `${FN('cos')}・${FN('tan')}`, '三角形を かく'), '横に − を つける')},
  {name:'ちがうのは ＋・− だけ', html:DIF}, {name:'例', html:EX5R}, {name:'今から やること', html:todo}, {name:'⑤-5A ⑴', html:q1}, {name:'⑤-5A ⑵', html:q2}
]};
'''
