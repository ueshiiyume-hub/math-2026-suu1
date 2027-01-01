/* ====== 学年末考査まで（三角比）：共通の 小道具（2026-12-10） ======
   build_gakunen.py が core.js・kimatsu.js の 後ろに つなぐ。２学期期末の デッキでは 使わない */
const GK = '数学Ⅰ　学年末考査まで';
/* sin・cos・tan は 立体（<i> の 中は 自動の 斜体に ならない） */
const FN = t => `<i class="fn">${t}</i>`;
const SIN = (a='A') => `${FN('sin')}${a}`, COS = (a='A') => `${FN('cos')}${a}`, TAN = (a='A') => `${FN('tan')}${a}`;
const UP = t => `<i class="up">${t}</i>`;                 // ABC など 立体の 英字
const XV = `<i class="v">x</i>`;                           // SVG・foreignObject の 中の 斜体の x
const FRC = (n,d,cls='') => `<span class="gfr ${cls}"><span>${n}</span><span>${d}</span></span>`;
const ROLE = {sha:'斜', tat:'縦', yok:'横'};

/* ---- 直角三角形 ----
   TRI({P:{A:[x,y],B:[x,y],C:[x,y]}, w, h, x, y,             … 頂点の 位置（svg の 中）と svg の 大きさ・置き場所
        right:'C',                                           … 直角の 頂点（オレンジの 四角）
        sides:[['A','B','5','sha'], …],                      … 辺の 両端・長さの 文字（HTML、SQ も 可）・役割（sha 斜／tat 縦／yok 横）
        angs:[{v:'A', lab:'A', cls:'', s:番}],               … 角の 印（青い 扇形）
        tags:{sha:番, …},                                    … 「斜」「縦」「横」の 字（番 0 は はじめから）
        hl:[['sha',a,b], …],                                 … a 番〜b 番の 前 まで その 辺を 色で 光らせる
        on:{sha:番}, vx:true }                               … その 番から ずっと 色 */
const _V=(a,b)=>[b[0]-a[0],b[1]-a[1]], _L=v=>Math.hypot(v[0],v[1]), _U=v=>{const l=_L(v)||1;return[v[0]/l,v[1]/l]};
const _p=p=>p.map(n=>(+n).toFixed(1)).join(',');
function TRI(o){
  const P=o.P, W=o.w||480, H=o.h||360, ks=['A','B','C'];
  const cen=ks.reduce((s,k)=>[s[0]+P[k][0]/3,s[1]+P[k][1]/3],[0,0]);
  const out=(p,d)=>{const u=_U(_V(cen,p));return[p[0]+u[0]*d,p[1]+u[1]*d]};
  const sout=(s,d)=>{ const a=P[s[0]], b=P[s[1]], r=P[ks.find(k=>k!==s[0]&&k!==s[1])], m=[(a[0]+b[0])/2,(a[1]+b[1])/2], t=_U(_V(a,b)); let n=[-t[1],t[0]];
    if(n[0]*(r[0]-m[0])+n[1]*(r[1]-m[1])>0) n=[-n[0],-n[1]]; return [m[0]+n[0]*d, m[1]+n[1]*d]; };
  const sideOf=(p,q)=>(o.sides||[]).find(s=>(s[0]===p&&s[1]===q)||(s[0]===q&&s[1]===p));
  const roleSide=r=>(o.sides||[]).find(s=>s[3]===r);
  let ov='', g='', lab='', tg='';
  const line=(s,cls,attr)=>`<line class="${cls}" x1="${P[s[0]][0]}" y1="${P[s[0]][1]}" x2="${P[s[1]][0]}" y2="${P[s[1]][1]}"${attr}/>`;
  (o.hl||[]).forEach(([r,a,b])=>{ const s=roleSide(r); if(s) ov+=line(s,`gsd gsd-${r}`,` data-wa="${a}" data-wb="${b}"`); });
  Object.entries(o.on||{}).forEach(([r,n])=>{ const s=roleSide(r); if(s) ov+=line(s, n?`gsd gsd-${r}`:`gsd gsd-${r} on`, n?` data-o="${n}"`:''); });
  { const rv=o.right||'C', ot=ks.filter(k=>k!==rv), v=P[rv], u1=_U(_V(v,P[ot[0]])), u2=_U(_V(v,P[ot[1]])), k=o.rk||17;
    g+=`<polygon class="grt" points="${[v,[v[0]+u1[0]*k,v[1]+u1[1]*k],[v[0]+(u1[0]+u2[0])*k,v[1]+(u1[1]+u2[1])*k],[v[0]+u2[0]*k,v[1]+u2[1]*k]].map(_p).join(' ')}"/>`; }
  (o.angs||[]).forEach(a=>{ const v=P[a.v], ot=ks.filter(k=>k!==a.v), u1=_U(_V(v,P[ot[0]])), u2=_U(_V(v,P[ot[1]])), r=a.r||32;
    const p1=[v[0]+u1[0]*r,v[1]+u1[1]*r], p2=[v[0]+u2[0]*r,v[1]+u2[1]*r], sw=(u1[0]*u2[1]-u1[1]*u2[0])>0?1:0;
    const at=a.s!=null?` class="sv" data-s="${a.s}"`:'';
    g+=`<g${at}><path class="gang ${a.cls||''}" d="M${_p(v)} L${_p(p1)} A${r} ${r} 0 0 ${sw} ${_p(p2)} Z"/>`;
    if(a.lab){ const bi=_U([u1[0]+u2[0],u1[1]+u2[1]]), d=a.ld||r+20; g+=`<text class="galab${/[°]/.test(a.lab)?' deg':''}" x="${(v[0]+bi[0]*d).toFixed(1)}" y="${(v[1]+bi[1]*d).toFixed(1)}">${a.lab}</text>`; }
    g+='</g>'; });
  (o.sides||[]).forEach(s=>{ if(s[2]==null||s[2]==='') return; const q=sout(s, s[4]||(o.ld||28));
    lab+=SVL(q[0], q[1], s[2], s[5]||''); });
  Object.entries(o.tags||{}).forEach(([r,n])=>{ const s=roleSide(r); if(!s) return; const q=sout(s, (o.tdr&&o.tdr[r])||o.td||70);
    tg+=`<text class="gtag gtag-${r}${n?' sv':''}"${n?` data-s="${n}"`:''} x="${q[0].toFixed(1)}" y="${q[1].toFixed(1)}">${ROLE[r]}</text>`; });
  const vx = o.vx===false ? '' : ks.map(k=>{ const q=out(P[k], o.vd||24); return `<text class="gvx" x="${q[0].toFixed(1)}" y="${q[1].toFixed(1)}">${k}</text>`; }).join('');
  const st = `left:${o.x||0}px;top:${o.y||0}px` + (o.style?';'+o.style:'');
  const sv = o.s!=null ? ` sv" data-s="${o.s}` : '';
  return `<svg class="gtri ${o.cls||''}${sv}" viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" style="${st}">${ov}<polygon class="gedge" points="${ks.map(k=>_p(P[k])).join(' ')}"/>${g}${lab}${tg}${vx}${o.extra?o.extra(P,cen):''}</svg>`;
}

/* ---- 右の 欄 ----
   ROWS([[左の 式, 右の 中身], …], {x, y, gap}) … 「sin A ＝ □」の 並び
   BOX(中身, 番, cls) … プリントの 水色の 枠（中身は その 番で 出る）
   DEF(上, 下, 番1, 番2, 上の色, 下の色) … 定義の 色の 枠（上・下） */
const BOX = (t, s, cls='') => `<span class="gbx ${cls}">${s!=null?`<span class="lh" data-s="${s}">${t}</span>`:t}</span>`;
const DEF = (a, b, s1, s2, c1, c2) => `<span class="gdf"><span class="gdb gc-${c1}">${s1!=null?`<span class="lh" data-s="${s1}">${a}</span>`:a}</span><span class="gdl"></span><span class="gdb gc-${c2}">${s2!=null?`<span class="lh" data-s="${s2}">${b}</span>`:b}</span></span>`;
/* o.bg：プリントの 書きこむ 枠（色の 四角）を はじめから 出し、中の 式だけ その 番で 出す。r[4]＝枠の 幅（px） */
const ROWS = (rows, o={}) => o.bg ? `<div class="gpan gbg ${o.pc||'pr1'}" style="left:${o.x||620}px;top:${o.y||40}px;gap:${o.gap||26}px${o.fs?';font-size:'+o.fs+'px':''}">${rows.map(r=>{ const a=r[3]!=null?` class="lh" data-s="${r[3]}"`:''; return `<div class="grw${r[2]?' '+r[2]:''}" style="${r[4]?'width:'+r[4]+'px':''}"><span class="gl"><span${a}>${r[0]}</span></span><span class="geq">＝</span><span class="gr"><span${a}>${r[1]}</span></span></div>`; }).join('')}</div>`
  : `<div class="gpan ${o.pc||'pr1'}" style="left:${o.x||620}px;top:${o.y||40}px;gap:${o.gap||26}px${o.fs?';font-size:'+o.fs+'px':''}">${rows.map(r=>`<div class="grw${r[2]?' '+r[2]:''}"${r[3]!=null?` data-s="${r[3]}"`:''}><span class="gl">${r[0]}</span><span class="geq">＝</span><span class="gr">${r[1]}</span></div>`).join('')}</div>`;
/* 小さな 見出し（カードの 左上）と メモ */
const GHD = (t, s) => `<div class="gh"${s!=null?` data-s="${s}"`:''}>${t}</div>`;
const NOTE = (t, s, css='') => `<div class="gknote lh" data-s="${s}" style="${css}">${t}</div>`;
/* 1枚の 型：カード（dcard）＋ 下の 説明欄 */
const GSL = (body, cms, cls='') => `<div class="card abs dcard gkcard ${cls}">${body}</div>${cbar(cms)}`;
/* 向きを そろえる 矢印（左の 図 → 右の 図） */
const TURN = (x, y, s, t='向きを そろえる') => `<div class="gturn lh" data-s="${s}" style="left:${x}px;top:${y}px"><svg width="96" height="40" viewBox="0 0 96 40"><path d="M4 26 Q48 -6 88 22" fill="none" stroke="var(--accent)" stroke-width="4" stroke-linecap="round"/><path d="M78 12 L90 23 L75 28" fill="none" stroke="var(--accent)" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg><span>${t}</span></div>`;

/* 辺に そった 矢印（覚え方の 書き順）：p → q を 図の 外側へ off ずらし、両端を 少し 縮める。番で 線が 引かれる */
function SEGARR(p, q, cen, off, cls, s, late){
  const d=_U(_V(p,q)); let n=[-d[1],d[0]]; const m=[(p[0]+q[0])/2,(p[1]+q[1])/2];
  if((m[0]+n[0]-cen[0])**2+(m[1]+n[1]-cen[1])**2 < (m[0]-cen[0])**2+(m[1]-cen[1])**2) n=[-n[0],-n[1]];
  const a=[p[0]+n[0]*off+d[0]*16, p[1]+n[1]*off+d[1]*16], b=[q[0]+n[0]*off-d[0]*16, q[1]+n[1]*off-d[1]*16];
  const h1=[b[0]-d[0]*14+n[0]*8, b[1]-d[1]*14+n[1]*8], h2=[b[0]-d[0]*14-n[0]*8, b[1]-d[1]*14-n[1]*8];
  const at=` data-s="${s}"`;
  return `<g class="garr ${cls}${late?' late':''}"${at}><path pathLength="1" class="gdraw" d="M${_p(a)} L${_p(b)}"/><path class="ghead" d="M${_p(h1)} L${_p(b)} L${_p(h2)}"/></g>`;
}

/* 図の 中の 長さの 文字（SVG の 文字。√ は 線で かく：文字の √ だと 上の 棒が 出ない）。'13'・'√7'・'2√3'・'x' */
function SVL(x, y, t, cls=''){
  const fs=30, dw=fs*0.5, m=String(t).match(/^(\d*)√(\d+)$/);
  if(m){ const pre=m[1], r=m[2], w=pre.length*dw + fs*0.62 + r.length*dw; let x0=x-w/2;
    let s=`<g class="gsl ${cls}">`;
    if(pre){ s+=`<text class="gln st" x="${x0.toFixed(1)}" y="${y.toFixed(1)}">${pre}</text>`; x0+=pre.length*dw; }
    const top=y-fs*0.46, bot=y+fs*0.38, x1=x0+fs*0.62+r.length*dw+2;
    s+=`<path class="grad" d="M${(x0+1).toFixed(1)} ${(y+3).toFixed(1)} L${(x0+fs*0.15).toFixed(1)} ${(y-1).toFixed(1)} L${(x0+fs*0.31).toFixed(1)} ${bot.toFixed(1)} L${(x0+fs*0.53).toFixed(1)} ${top.toFixed(1)} L${x1.toFixed(1)} ${top.toFixed(1)}"/>`;
    return s + `<text class="gln st" x="${(x0+fs*0.62).toFixed(1)}" y="${y.toFixed(1)}">${r}</text></g>`; }
  return `<text class="gln${/^[xy]$/.test(t)?' it':''} ${cls}" x="${x.toFixed(1)}" y="${y.toFixed(1)}">${t}</text>`;
}

/* ====== ② 以降の 共通（下の 説明欄なし。PG＝1枚の 型、BUB＝吹き出し、AT＝出す 番、VALT＝三角比の 表の 値） ====== */
const FNN = ['sin','cos','tan'];
const VALT = (f,d) => (f==='tan'&&d===90) ? '―' : (Math.round(Math[f](d*Math.PI/180)*1e4)/1e4).toFixed(4);   // 教科書の 表と 同じ（四捨五入 4けた）
/* 出す 番：a だけ＝その 番から ずっと、a,b＝a 番〜b 番の 前、a が 0 で b なし＝はじめから */
const AT = (a,b) => b!=null ? {c:' gwv', t:` data-wa="${a}" data-wb="${b}"`} : a ? {c:' sv', t:` data-s="${a}"`} : {c:'', t:''};
/* 吹き出し：一度に 1つ。[文, a, b]、q＝問いかけ */
const BUB = l => l.map(([t,a,b,q])=>{ const v=AT(a,b); return `<div class="tbub${q?' q':''}${v.c}"${v.t}>${t}</div>`; }).join('');
const PG = (hd, body, cls='') => `<div class="card abs dcard gkcard tcard ${cls}">${hd}${body}</div>`;

/* ====== 数が 飛んで くる（③-1・⑥-2）：SK6＝もとの 場所（名前 k。図の svg の 文字は data-key だけでも よい）、FL6＝行き先（w＝待ち 秒、c＝飛ぶ 間の 色、n＝この 番で 出す）。
   AR6＝その 矢印 [名前, L 左から 回る／R 右から 回る／D まっすぐ 下／S 右はし → 左はし, 色]。同じ カードの 中で 名前を 合わせる。場所は 画面で 測る（flyRun6） ====== */
const SK6 = (k,h) => `<span class="sk6" data-key="${k}">${h}</span>`;
const FL6 = (k,h,w=0,c='',n) => { const f=`<span class="fl6${n==null?'':' own'}" data-fr="${k}" style="--w:${w}s${c?`;--c:${c}`:''}">${h}</span>`; return n==null?f:`<span class="lh" data-s="${n}">${f}</span>`; };
const OR6 = '#e07b00', BU6 = '#2a8bd0', FLC = {sha:'#d0504c', tat:'#6b9a16', yok:'#1f9d63'};
const AR6 = (a,b,L) => `<svg class="gwv gsw3 ar6" data-wa="${a}" data-wb="${b}" width="10" height="10">${L.map(([k,d,c])=>`<g data-ar="${k}" data-d="${d}"><path class="dr" pathLength="1" d="" stroke="${c}"/><path class="hd" d="" style="fill:${c};stroke:none"/></g>`).join('')}</svg>`;
const flyRun6 = root => root.querySelectorAll('.tcard').forEach(P=>{ if(!P.querySelector('.fl6')||!P.offsetWidth) return;
  const box=e=>{ if(e.ownerSVGElement){ const r=e.getBoundingClientRect(), p=P.getBoundingClientRect(), k=p.width/P.offsetWidth||1, x=(r.left-p.left)/k, y=(r.top-p.top)/k, w=r.width/k, h=r.height/k; return {x,y,w,h,cx:x+w/2,cy:y+h/2}; }
    let x=0,y=0,w=e.offsetWidth,h=e.offsetHeight; for(let q=e;q&&q!==P;q=q.offsetParent){ x+=q.offsetLeft; y+=q.offsetTop; } return {x,y,w,h,cx:x+w/2,cy:y+h/2}; };
  const fl={}; P.querySelectorAll('.fl6').forEach(e=>{ const k=e.dataset.fr, o=P.querySelector(`[data-key="${k}"]`); if(!o||!e.offsetWidth) return; const a=box(o), b=box(e); fl[k]=[a,b]; e.style.setProperty('--dx',(a.cx-b.cx).toFixed(1)+'px'); e.style.setProperty('--dy',(a.cy-b.cy).toFixed(1)+'px'); });
  P.querySelectorAll('[data-ar]').forEach(g=>{ const f=fl[g.dataset.ar]; if(!f) return; const [a,b]=f, d=g.dataset.d, u=d==='L'?-1:1, O=box(g.closest('svg').parentElement);
    const S=d==='D'?[a.cx,a.y+a.h-2]:d==='S'?[a.x+a.w+10,a.cy]:[a.cx+u*(a.w/2+3),a.cy], E=d==='D'?[b.cx,b.y+1]:d==='S'?[b.x-8,b.cy]:[b.cx+u*(b.w/2+5),b.cy], C=d==='D'?[(S[0]+E[0])/2,(S[1]+E[1])/2]:d==='S'?[(S[0]+E[0])/2,Math.max(S[1],E[1])+30]:[u*Math.max(u*S[0],u*E[0])+u*34,(S[1]+E[1])/2+8];
    const t=[E[0]-C[0],E[1]-C[1]], L=Math.hypot(...t)||1, ux=t[0]/L, uy=t[1]/L, B=[E[0]-ux*11,E[1]-uy*11], q=(x,y)=>`${(x-O.x).toFixed(1)} ${(y-O.y).toFixed(1)}`, [dr,hd]=g.children;
    dr.setAttribute('d',`M${q(...S)}Q${q(...C)} ${q(...B)}`); hd.setAttribute('d',`M${q(...E)}L${q(E[0]-ux*14-uy*7,E[1]-uy*14+ux*7)}L${q(E[0]-ux*14+uy*7,E[1]-uy*14-ux*7)}Z`); }); });
{ const old=layoutExtra; layoutExtra = r => { old(r); flyRun6(r); }; }
