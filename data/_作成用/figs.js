/* ====== ③-1 の 図（結果を 数に・平均の 実験・散らばり・分散と 標準偏差・サイコロ・くじ・山の 形） ====== */
/* ---- 結果 → 数：コイン 3枚の 8通りを、表の 枚数で 分ける。col＝はじめから 分けて ある */
const O3 = [[0,0,0],[1,0,0],[0,1,0],[0,0,1],[1,1,0],[1,0,1],[0,1,1],[1,1,1]].map((c,i,A) => { const k = c[0]+c[1]+c[2]; return {c, k, r:A.slice(0,i).filter(q => q[0]+q[1]+q[2]===k).length, i}; });
const FRC = (a, b) => `<span class="fq"><i>${a}</i><i>${b}</i></span>`;
const MAP = o => `<div class="map">${O3.map(q => `<div class="oc" style="--c0:${q.i%4};--r0:${q.i>>2};--c1:${q.k};--r1:${2-q.r}">${q.c.map(x => `<s class="${x?'h':''}">${x?'表':'裏'}</s>`).join('')}</div>`).join('')}
  ${[0,1,2,3].map(k => `<div class="xb mt" data-s="${o.x}" style="--c1:${k}"><i>X</i> ＝ ${k}</div>${o.p ? `<div class="pb1 mt" data-s="${o.p}" style="--c1:${k}">${FRC(D3.fr[k][0], 8)}</div>` : ''}`).join('')}${o.p ? `<div class="mbox" data-s="${o.b}"></div>` : ''}</div>${o.caps.map(([a,b,h]) => `<div class="mcap" data-a="${a}" data-b="${b}">${h}</div>`).join('')}`;
const mapRun = col => (el, t) => { el.querySelector('.map').classList.toggle('g', t >= col); caps(el, t); };
const caps = (el, t) => el.querySelectorAll('.mcap').forEach(c => c.style.visibility = t >= +c.dataset.a && t <= +c.dataset.b ? '' : 'hidden');

/* ---- 表と グラフ（列を そろえる） */
const TBL = (d, s) => `<div class="dt"><div class="tw"><b class="mt"><i>X</i></b>${d.p.map((_,i) => `<span>${i+d.x0}</span>`).join('')}</div><div class="tw"><b>確率</b>${d.p.map((_,i) => `<span>${val(d,i+d.x0)}</span>`).join('')}</div></div>`;

/* ---- 平均の 実験：コイン n枚を くり返し 投げて、いままでの 平均を 線で かく（横は 1・10・100・1000） */
const avgHtml = n => `<div class="lab two av" data-n="${n}"><div class="tbl">${COIN.repeat(10)}</div><div class="cap"></div><button class="again">↻ もう一度</button></div>` + [['l',1240,532,25],['v',700,770,24]].map(([c,W,H,f]) => {
  const L = 90, R = W-60, T = 30, B = H-86, y = v => B-(B-T)*v/n;
  return `<svg class="ch ${c} avs" viewBox="0 0 ${W} ${H}" data-l="${L}" data-r="${R}" data-t="${T}" data-bb="${B}">${Array.from({length:n+1}, (_,v) => n > 5 && v%2 && v !== 5 ? '' : `<line class="gd" x1="${L}" x2="${R}" y1="${y(v)}" y2="${y(v)}"/><text x="${L-24}" y="${y(v)+f*.36}" font-size="${f}">${v}</text>`).join('')}
    ${[1,10,100,1000].map((v,i) => `<text x="${L+(R-L)*i/3}" y="${B+f*1.4}" font-size="${f}">${v}回</text>`).join('')}<line class="ax" x1="${L}" x2="${R}" y1="${B}" y2="${B}"/><text x="${(L+R)/2}" y="${H-10}" font-size="${f}">くり返した回数</text>
    <text style="text-anchor:start" x="${L}" y="${T-9}" font-size="${f*.85}">ここまでの平均</text><g class="tg0"><line class="ml" x1="${L}" x2="${R}" y1="${y(n/2)}" y2="${y(n/2)}"/><text class="tv" x="${R-6}" y="${y(n/2)-14}" font-size="${f*1.5}">${n/2}</text></g><path class="pl"/><circle class="pd" r="9"/></svg>`; }).join('');
const AV = {};
function avgPaint(el, n, k){ const q = AV[n]; el.querySelectorAll('.avs').forEach(v => { const {l,r,t,bb} = Object.fromEntries(Object.entries(v.dataset).map(([a,b]) => [a,+b])), X = i => l+(r-l)*Math.log10(i)/3, Y = a => bb-(bb-t)*a/n;
  let d = ''; for(let i=1;i<=k;i++) if(i<60 || i%Math.ceil(i/60)===0 || i===k) d += `${d?'L':'M'}${X(i).toFixed(1)} ${Y(q.a[i-1]).toFixed(1)}`;
  v.querySelector('.pl').setAttribute('d', d); const c = v.querySelector('.pd'); c.style.display = k ? '' : 'none'; if(k){ c.setAttribute('cx', X(k)); c.setAttribute('cy', Y(q.a[k-1])); } }); }
/* plan：番ごとの 回数（0＝まだ）、line＝平均の 線が 出る 番 */
const avgLab = (n, plan, line) => async (el, t, go, again) => {
  const box = el.querySelector('.tbl'), cap = el.querySelector('.cap'), my = RUN, ok = () => my === RUN, A = go && !still(), K = plan[Math.min(t, plan.length-1)], was = again ? 0 : plan[Math.max(0, Math.min(t, plan.length)-1)];
  el.querySelectorAll('.tg0').forEach(g => g.style.visibility = t >= line ? '' : 'hidden'); el.querySelector('.again').style.visibility = K && t < line ? '' : 'hidden';
  if(!AV[n] || (go && was === 0 && K)){ const h = Array.from({length:1000}, () => { let c = 0; for(let i=0;i<n;i++) c += Math.random() < .5; return c; }); let s = 0; AV[n] = {h, a:h.map((x,i) => (s += x)/(i+1))}; }
  const q = AV[n], ord = (k) => { const a = Array.from({length:n}, (_,i) => i<k); return a; };
  const say = i => cap.innerHTML = `<i>${i}回目</i>　表は <b class="k">${q.h[i-1]}枚</b><br class="pb"><span class="mv">ここまでの平均 <b>${q.a[i-1].toFixed(2)}</b></span>`;
  if(again) setAsk(el, null);
  if(K === 0){ setCoins(box, ord(0).concat(Array(Math.max(0, n-0-ord(0).length)).fill(false))); cap.innerHTML = ''; avgPaint(el, n, 0); return; }
  if(A && was < K){
    if(K <= 20) for(let i=was+1;i<=K;i++){ if(i === 1 && !again){ const m = setCoins(box, ord(q.h[0]), {up:22, d:900, hold:200}); cap.innerHTML = ''; avgPaint(el, n, 0); await wait(m+100); } else { turnRow(box, q.h[i-1], again ? 110 : 260, 0); trim(box, n); await wait(again ? 90 : 300); }
      if(!ok()) return; say(i); avgPaint(el, n, i); await wait(again ? 60 : 200); if(!ok()) return; }
    else { const T0 = performance.now(), D = again ? 2500 : 4000, w0 = Math.max(1, was); let lc = 0; await new Promise(done => { const f = now => { if(!ok()) return done(); const s = Math.min(1, Math.max(0, (now-T0)/D)), i = Math.max(1, Math.round(w0*Math.pow(K/w0, s)));
      avgPaint(el, n, i); say(i); if(now-lc > 110){ lc = now; setCoins(box, ord(q.h[i-1])); } s < 1 ? requestAnimationFrame(f) : done(); }; requestAnimationFrame(f); }); if(!ok()) return; }
  }
  setCoins(box, ord(q.h[K-1])); say(K); avgPaint(el, n, K);
  const s = DECK.pages[si].steps[t]; if(s.late) setAsk(el, s.ask);
};
const trim = (box, n) => [...box.querySelectorAll('.cn')].slice(n).forEach(c => c.getAnimations().forEach(a => a.cancel()));

/* ---- 散らばり：平均は 5 の まま、棒の 並びが 広がる／せまく なる */
const SP = {m:[Object.fromEntries(D10.p.map((p,k) => [k, p])), 1.58], n:[{4:.25,5:.5,6:.25}, .71], w:[Object.fromEntries(Array.from({length:11}, (_,k) => [k, 1/11])), 3.16]};
const DS = {x0:0, p:Array.from({length:11}, (_,k) => SP.m[0][k] || 0), lab:'', nosrc:true, ym:.6};
/* plan：番ごとの [形, 矢印を 出すか] */
const spread = plan => (el, t, go) => { const my = RUN, [f, ar] = plan[Math.min(t, plan.length-1)], was = plan[Math.max(0, t-1)][0], P = x => DS.p.map((_,k) => SP[x][0][k] || 0), a = P(was), b = P(f), A = go && !still() && f !== was;
  const paint = s => el.querySelectorAll('svg.ch').forEach(v => { const B = +v.dataset.b, sd = SP[was][1]+(SP[f][1]-SP[was][1])*s; v.querySelectorAll('g[data-k]').forEach(g => { const k = +g.dataset.k, h = (a[k]+(b[k]-a[k])*s)/DS.ym*(B-10), r = g.querySelector('.br'); r.setAttribute('y', B-h); r.setAttribute('height', h); g.querySelector('.vl').textContent = ''; });
    mark(v, t ? {m:5, ml:'平均 5', ...(ar ? {sd, sl:'標準偏差 '+(s<1 ? sd : SP[f][1]).toFixed(2)} : {})} : null); });
  if(!A){ setTimeout(() => my === RUN && paint(1), 0); paint(1); return; }
  const T0 = performance.now(), fr = now => { if(my !== RUN) return; const s = Math.min(1, Math.max(0, (now-T0)/1100)), e = s<.5 ? 2*s*s : 1-2*(1-s)*(1-s); paint(e); if(s < 1) requestAnimationFrame(fr); }; paint(0); requestAnimationFrame(fr); };

/* ---- 標準偏差 ⇄ 分散：2乗する・√ を とる。o＝{sd, v 値, sq 「2乗する」, rt 「√ を とる」 の 番（ない ときは 出さない）}、値は [数, 番]、box＝答えの 枠の ある 側 */
const REL = o => { const c = (k, n, y, q) => `<div class="rc ${k}"><small>${n}</small><span class="mt">${y}(<i>X</i>) ${o.eq || '＝'} </span>${o.box===k ? AN(q[0], q[1], 1) : `<b class="mt" data-s="${q[1]}">${q[0]}</b>`}</div>`, r = (k, t, s) => s ? `<div class="rr ${k}" data-s="${s}"><span>${t}</span><svg viewBox="0 0 300 30"><path d="${k==='sq' ? 'M4 15H294M276 4L294 15L276 26' : 'M296 15H6M24 4L6 15L24 26'}"/></svg></div>` : '';
  return `<div class="rel">${c('sd',o.kw ? KW('標準偏差') : '標準偏差','σ',o.sd)}${c('v',o.kw ? `<span data-s="${o.kw}">${KW('分散')}</span>` : '分散','<i>V</i>',o.v)}${r('sq','2乗する',o.sq)}${r('rt','<span class="mt">√</span> をとる',o.rt)}</div>`; };

/* ---- サイコロ 2つ */
const PIP = [0,[4],[0,8],[0,4,8],[0,2,6,8],[0,2,4,6,8],[0,2,3,5,6,8]];
const DIE = k => `<div class="die">${Array.from({length:9}, (_,i) => `<i class="${PIP[k].includes(i)?'on':''}"></i>`).join('')}</div>`;
const DL = {rs:[]}, d6 = () => 1+(Math.random()*6|0);
const diceHtml = `<div class="lab dl"><div class="dz"></div><div class="cap"></div><div class="hist"></div><button class="again">↻ もう一度 投げる</button></div>`;
async function diceLab(el, t, go){ const z = el.querySelector('.dz'), cap = el.querySelector('.cap'), H = el.querySelector('.hist'), my = RUN; el.querySelector('.again').style.visibility = t >= 1 ? '' : 'hidden';
  if(t===0){ DL.rs = []; z.innerHTML = DIE(3)+DIE(5); cap.innerHTML = 'サイコロを<b>2つ</b>投げる'; H.innerHTML = ''; return; }
  const roll = go && t === 1; if(roll || !DL.rs.length) DL.rs.push([d6(),d6()]);
  const [a,b] = DL.rs[DL.rs.length-1], done = () => { z.innerHTML = DIE(a)+DIE(b); cap.innerHTML = `目の和 <span class="mt"><i>X</i></span> ＝ ${a} ＋ ${b} ＝ <b>${a+b}</b>`; H.innerHTML = DL.rs.map((r,i) => `<span class="chip${i===DL.rs.length-1?' now':''}">${i+1}回目<b>${r[0]+r[1]}</b></span>`).slice(-6).join(''); };
  if(!roll || still()) return done();
  cap.innerHTML = ''; for(let i=0;i<9;i++){ z.innerHTML = DIE(d6())+DIE(d6()); [...z.children].forEach((d,j) => { const s = Math.sin((i+1)/9*Math.PI)*90; d.style.transform = `translateY(${-s}px) rotate(${(i-8)*(j?26:-22)}deg)`; }); await wait(85); if(my !== RUN) return; }
  done(); }

/* ---- 小さな グラフ 4つ（問③-1B）。番：2 全部の 平均 → 3 平均が ちがう 2つに × → 4 のこりの 標準偏差 → 5 ちがう 1つに ×・答え */
const G4 = [['ア',7,{'-1':.25,0:.5,1:.25}],['イ',3,{'-3':.1,'-2':.15,'-1':.15,0:.2,1:.15,2:.15,3:.1}],['ウ',3,{'-1':.25,0:.5,1:.25}],['エ',7,{'-3':.1,'-2':.15,'-1':.15,0:.2,1:.15,2:.15,3:.1}]];
const four = (m, wide) => `<div class="g4">${G4.map(([n,c,p]) => { const w = Object.keys(p).length > 3, W = 600, b = 190, cw = W/11, sd = w ? 1.8 : .7, X = k => (k+.5)*cw, y = 52, k = c!==m ? 3 : w!==wide ? 5 : 0, vx = c > 5 ? 120 : 480;
  return `<div class="gb"${k ? ` data-off="${k}-"` : ' data-hl="5"'}><b>${n}</b><svg viewBox="0 0 ${W} 236"><g class="in">${Object.entries(p).map(([k,v]) => `<rect class="br" x="${X(c+ +k)-cw*.32}" y="${b-v*230}" width="${cw*.64}" height="${v*230}"/>`).join('')}<line class="ax" x1="0" x2="${W}" y1="${b}" y2="${b}"/>${Array.from({length:11}, (_,k) => `<text x="${X(k)}" y="${b+34}" font-size="26">${k}</text>`).join('')}</g>
    <g data-s="2"><line class="ml" x1="${X(c)}" x2="${X(c)}" y1="34" y2="${b}"/><text class="v" x="${X(c)}" y="25" font-size="28">平均 ${c}</text></g>
    ${c===m ? `<g data-s="4"><path class="ar" d="M${X(c-sd)} ${y}H${X(c+sd)}M${X(c-sd)+10} ${y-8}L${X(c-sd)} ${y}L${X(c-sd)+10} ${y+8}M${X(c+sd)-10} ${y-8}L${X(c+sd)} ${y}L${X(c+sd)-10} ${y+8}"/><text class="v" x="${X(c+sd)+8}" y="${y+10}" font-size="28" style="text-anchor:start">約${sd}</text></g>` : ''}
    ${k ? `<g class="ng" data-s="${k}"><path d="M${vx-22} 78l44 44m0 -44l-44 44"/><text x="${vx}" y="154" font-size="25">${k===3 ? `平均が ${m} でない` : `約${wide ? 1.8 : .7} でない`}</text></g>` : ''}</svg></div>`; }).join('')}</div>`;

/* ---- くじ：100本 引いたと すると */
const LOT = [{n:'くじA', g:[[0,50,'z'],[100,40,'s'],[500,10,'l']]}, {n:'くじB', g:[[0,91,'z'],[1000,9,'h']]}];
const lots = (fa, fb) => `<div class="lots">${LOT.map((L,i) => `<div class="lot"><h3>${L.n}<small>100本引いたとすると</small></h3><div class="tks">${L.g.flatMap(([v,n,c]) => Array(n).fill(`<i class="${c}">${v}</i>`)).join('')}</div><div class="lg">${L.g.map(([v,n,c]) => `<span><i class="${c}">${v}</i>${n}本</span>`).join('')}</div><div class="lt">${[fa,fb][i]}</div></div>`).join('')}</div>`;

/* ---- 山の 形：cs＝[{m, s, n 名前, c a|b, lx 名前の 場所}]、ad＝[{s 番, i どの 山, a, b（ぬる）, c}|{s, x, t（たての 線と ことば）}|{s, bt:[x0,x1,ことば,段]}|{s, br:[x0,x1,ことば]}（はなれた 2か所を まとめる）] */
const HILL = o => [['l',1240,532,28],['v',700,770,27]].map(([c,W,H,f]) => { const B = H-90, T = 150, X = x => 40+(W-80)*(x-o.lo)/(o.hi-o.lo), pk = Math.max(...o.cs.map(q => 1/q.s)), Y = (q,x) => B-(B-T)*Math.exp(-(((x-q.m)/q.s)**2)/2)/q.s/pk;
  const path = (q,a,b) => { let d = ''; for(let i=0;i<=240;i++){ const x = a+(b-a)*i/240; d += `${i?'L':'M'}${X(x).toFixed(1)} ${Y(q,x).toFixed(1)}`; } return d; };
  return `<svg class="ch ${c}" viewBox="0 0 ${W} ${H}">${o.ad.filter(a => a.a != null).map(a => `<path class="sh ${a.c||''}" data-s="${a.s}" d="${path(o.cs[a.i],a.a,a.b)}L${X(a.b)} ${B}L${X(a.a)} ${B}z"/>`).join('')}
    ${o.cs.map(q => `<path class="cu ${q.c}" d="${path(q,o.lo,o.hi)}"/>${q.n ? `<text class="cn1 ${q.c}" style="text-anchor:end" x="${X(q.lx)-14}" y="${Y(q,q.lx)}" font-size="${f}">${q.n}</text>` : ''}`).join('')}<line class="ax" x1="0" x2="${W}" y1="${B}" y2="${B}"/>
    ${o.tk.map(x => `<line class="ax" x1="${X(x)}" x2="${X(x)}" y1="${B}" y2="${B+8}"/><text x="${X(x)}" y="${B+f*1.35}" font-size="${f}">${x}</text>`).join('')}<text x="${W/2}" y="${H-8}" font-size="${f*.9}">${o.lab}</text>
    ${o.ad.filter(a => a.x != null).map(a => `<g data-s="${a.s}"><line class="ml" x1="${X(a.x)}" x2="${X(a.x)}" y1="${T-20-(a.r||0)*48}" y2="${B}"/><text class="rd" x="${X(a.x)}" y="${T-32-(a.r||0)*48}" font-size="${f*1.1}">${MI(a.t)}</text></g>`).join('')}
    ${o.ad.filter(a => a.bt).map(a => { const [p,q,t,yy] = a.bt, y = B-(B-T)*yy, m = (X(p)+X(q))/2; return `<g data-s="${a.s}"><path class="ar" d="M${X(p)+3} ${y}H${X(q)-3}M${X(p)+14} ${y-8}L${X(p)+3} ${y}L${X(p)+14} ${y+8}M${X(q)-14} ${y-8}L${X(q)-3} ${y}L${X(q)-14} ${y+8}"/><text class="rd" x="${m}" y="${y-12}" font-size="${f}">${t}</text></g>`; }).join('')}
    ${o.ad.filter(a => a.br).map(a => { const [p,q,t] = a.br, e = B-(B-T)*.62; return `<g data-s="${a.s}"><path class="ar" d="M${X(p)} ${e}V72H${X(q)}V${e}${[p,q].map(v => `M${X(v)-9} ${e-13}L${X(v)} ${e}L${X(v)+9} ${e-13}`).join('')}"/><text class="rd" x="${(X(p)+X(q))/2}" y="54" font-size="${f*1.05}">${t}</text></g>`; }).join('')}
    ${o.ad.filter(a => a.tx).map(a => `<g data-s="${a.s}"><text class="rd" x="${X(a.tx[0])}" y="${B-(B-T)*a.tx[1]}" font-size="${f}">${a.tx[2]}</text></g>`).join('')}</svg>`; }).join('');

/* ---- ○× */
const TF = (st, a, why, pic='') => `<div class="tf"><div class="st">${st}</div><div class="ox"><span data-s="1" class="bx"></span><b class="${a==='○'?'o':''}" data-s="2">${a}</b></div><div class="wy" data-s="3">${pic}${why}</div></div>`;
const TFL = L => `<div class="tfl">${L.map(([t,a,w],i) => `<div data-s="${i*2+1}"><span>${t}</span><b class="${a==='○'?'o':''}" data-s="${i*2+2}">${a}</b><em data-s="${i*2+2}">${w}</em></div>`).join('')}</div>`;
