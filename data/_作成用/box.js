/* ====== 箱ひげ図の 図（小さい順に 並べる・点と 箱ひげ図・ヒストグラム） ====== */
const DS_ = n => n ? ` data-s="${n}"` : '', TXT = (x, y, t, f, c='', a='middle') => `<text class="${c}" style="text-anchor:${a}" x="${x}" y="${y}" font-size="${f}">${t}</text>`;
/* 上に 落ちて くる 点：data-drop＝その番 */
const dropRun = (el, t, go) => { if(go && !still()) el.querySelectorAll(`[data-drop="${t}"]`).forEach(g => [...g.children].forEach((c,i) => c.animate([{transform:'translateY(-240px)',opacity:0},{opacity:1,offset:.5},{transform:'none',opacity:1}], {duration:520, delay:i*(g.children.length > 20 ? 30 : 90), easing:'cubic-bezier(.4,0,.7,1)', fill:'backwards'}))); };
/* 点・箱ひげ図。o＝{lo, hi, st 目もり, lab, h 箱の 高さの 半分, top, rows:[{n 名前, f:[最小,Q1,中央,Q3,最大], b:[線,箱,ひげ の 番], dots:[…], ds 点の 番, r 点の 半径（数 か {l,v}）, num 点の 中に 値, off うすく する 番}], ex(図の 場所) → 足す 図, bg 同じ（点の 後ろに かく）} */
const BX = o => [['l',1240,532,27],['v',700,770,26]].map(([c,W,H,f]) => {
  const L = o.rows.some(r => r.n) ? (c==='l' ? 130 : 92) : 40, R = W-46, B = H-84, T = o.top ?? 14, X = x => L+(R-L)*(x-o.lo)/(o.hi-o.lo), bd = (B-T)/o.rows.length, Y = i => T+bd*(i+(o.at ?? .5)), h = o.h || Math.min(34, bd*.3);
  let s = o.bg ? o.bg({X, Y, h, B, T, f, W, c, bd}) : ''; for(let x=o.lo;x<=o.hi;x+=o.st) s += `<line class="gd" x1="${X(x)}" x2="${X(x)}" y1="${T}" y2="${B}"/>${c==='v' && (o.hi-o.lo)/o.st > 12 && (x-o.lo)%(o.st*5) ? '' : TXT(X(x), B+f*1.35, x, f)}`;
  s += `<line class="ax" x1="${X(o.lo)}" x2="${X(o.hi)}" y1="${B}" y2="${B}"/>${TXT(R, H-10, o.lab, f*.85, 'src', 'end')}`;
  o.rows.forEach((r,i) => { const y = Y(i), b = r.b || [0,0,0]; s += `<g class="bxg"${r.off ? ` data-off="${r.off}"` : ''}>${r.n ? TXT(L-22, y+f*.35, r.n, f, 'nm', 'end') : ''}`;
    if(r.f){ const [a,q1,m,q3,z] = r.f.map(X), v = (x,k,w='') => `<line class="bl ${w}" x1="${x}" x2="${x}" y1="${y-h*k}" y2="${y+h*k}"/>`;
      s += `<g${DS_(b[1])}><rect class="bx" x="${q1}" y="${y-h}" width="${q3-q1}" height="${h*2}"/></g><g${DS_(b[2])}><path class="bl" d="M${a} ${y}H${q1}M${q3} ${y}H${z}"/></g><g${DS_(b[0])}>${v(a,.62)}${v(q1,1)}${v(m,1,'md')}${v(q3,1)}${v(z,.62)}</g>`; }
    if(r.dots){ const q = (r.r && r.r[c]) || r.r || 11, d = q*2+2, P = [], by = r.f ? y-h-q-12 : B-(o.rows.length-1-i)*bd-q-4;
      s += `<g class="dts"${DS_(r.ds)}${r.ds ? ` data-drop="${r.ds}"` : ''}>${r.dots.map(v => { const x = X(v); let l = 0; while(P.some(p => p[1]===l && Math.abs(p[0]-x) < d)) l++; P.push([x,l]); const C = `<circle cx="${x}" cy="${by-l*d}" r="${q}"/>`; return r.num ? `<g>${C}${TXT(x, by-l*d+q*.4, v, q*1.15, 'dn')}</g>` : C; }).join('')}</g>`; }
    s += '</g>'; });
  return `<svg class="ch bxs ${c}" viewBox="0 0 ${W} ${H}">${s}${o.ex ? o.ex({X, Y, h, B, T, f, W, c, bd}) : ''}</svg>`; }).join('');
/* 足す 図：たての 線と ことば／区間に 色／両はし矢印。w＝見える 番（'2-' のように） */
const on_ = w => w ? ` data-on="${w}"` : '';
const VL = (g, x, t, w, y=g.T+g.f, c='rd') => `<g${on_(w)}><line class="ml" x1="${g.X(x)}" x2="${g.X(x)}" y1="${y+10}" y2="${g.B}"/>${TXT(g.X(x), y, t, g.f*1.05, c)}</g>`;
/* 箱の 下に 値を 書く。j＝5つの 値の 何番目、cut より 小さければ 線の 左に */
const VAL = (g, D, j, u, w, cut=0) => D.map(([n,f],i) => `<g${on_(w)}>${TXT(g.X(f[j])+(f[j]<cut ? 5 : -5), g.Y(i)+g.h+g.f*1.02, f[j]+u, g.f, 'rd', f[j]<cut ? 'end' : 'start')}</g>`).join('');
const SH = (g, a, b, w, y0=g.T, y1=g.B) => `<rect class="shd"${on_(w)} x="${g.X(a)}" y="${y0}" width="${g.X(b)-g.X(a)}" height="${y1-y0}"/>`;
const AR2 = (g, a, b, y, t, w, dy=-14) => { const p = g.X(a)+2, q = g.X(b)-2; return `<g${on_(w)}><path class="ar" d="M${p} ${y}H${q}M${p+12} ${y-8}L${p} ${y}L${p+12} ${y+8}M${q-12} ${y-8}L${q} ${y}L${q-12} ${y+8}"/>${TXT((p+q)/2, y+dy, t, g.f*1.05, 'rd')}</g>`; };

/* 10人を 小さい順に 並べて 半分に 分ける。o＝{v（はじめの 並び）, sort, half の 番, nm:[5つの 名前の 番], va:[5つの 値の 番], ans:[5つの 値]} */
const S5 = ['最小値','第1四分位数','中央値','第3四分位数','最大値'], S5X = [.5,2.5,5.3,8.1,10.1];
const SORT = o => `<div class="srt">${o.v.map(v => `<div class="srtc">${v}</div>`).join('')}<div class="hf"${DS_(o.half)}><i>小さい方の5人</i><i>大きい方の5人</i></div>
  ${S5.map((n,i) => `<div class="s5" style="left:${S5X[i]/10.6*100}%"${DS_(o.nm[i])}><em>${n}</em><b><span${DS_(o.va[i])}>${o.ans[i]}</span></b></div>`).join('')}</div>`;
const sortRun = o => { const id = o.v.map((v,i) => i).sort((a,b) => o.v[a]-o.v[b] || a-b), rk = id.reduce((r,k,i) => (r[k] = i, r), []);
  return (el, t) => { caps(el, t); el.querySelectorAll('.srtc').forEach((c,i) => { const p = t >= o.sort ? rk[i] : i, g = t >= o.half ? (p > 4 ? .6 : 0) : .3; c.style.left = (p+g)/10.6*100+'%'; c.classList.toggle('hl', (o.hl[t] || []).includes(rk[i])); }); }; };

/* ヒストグラムと 箱ひげ図を 2つ。o＝{D:[データ, …], n:[名前, …], f 5つの 値, hb 色を つける 棒, hw その番, vs 値の 番, pk:[[山の 場所…], …], ps 山の 番} */
const HIST = o => [['l',1240,532,24],['v',700,770,24]].map(([c,W,H,f]) => `<svg class="ch bxs ${c}" viewBox="0 0 ${W} ${H}">${o.D.map((D,k) => {
  const w = c==='l' ? 610 : 690, hh = c==='l' ? 532 : 380, ox = c==='l' ? k*625 : 0, oy = c==='l' ? 0 : k*388, L = 56, B = hh-128, T = 34, X = x => L+(w-L-30)*x/100, Y = v => B-(B-T)*v/15, N = Array.from({length:10}, (_,i) => D.filter(v => v >= i*10 && (v < i*10+10 || i===9 && v===100)).length), y = B+84, h = 17, q = o.f.map(X);
  return `<g transform="translate(${ox},${oy})">${[5,10,15].map(v => `<line class="gd" x1="${L}" x2="${w-30}" y1="${Y(v)}" y2="${Y(v)}"/>${TXT(L-10, Y(v)+f*.35, v, f*.85, '', 'end')}`).join('')}${TXT(L-46, T-14, '（人）', f*.8, '', 'start')}
    <g data-off="${o.fd || ''}">${N.map((n,i) => n ? `<g${i===o.hb ? ` data-hl="${o.hw}"` : ''}><rect class="br" x="${X(i*10)+1}" y="${Y(n)}" width="${X(10)-X(0)-2}" height="${B-Y(n)}"/>${i===o.hb && o.vs ? `<g data-s="${o.vs}">${TXT(X(i*10+5), Y(n)-10, n+'人', f*1.15, 'rd')}</g>` : ''}</g>` : '').join('')}</g>
    ${o.pk ? o.pk[k].map(p => `<g data-s="${o.ps}">${TXT(X(p[0]), Y(p[1])-34, '山', f*1.15, 'rd')}<path class="ar" d="M${X(p[0])} ${Y(p[1])-26}V${Y(p[1])-6}M${X(p[0])-7} ${Y(p[1])-14}L${X(p[0])} ${Y(p[1])-6}L${X(p[0])+7} ${Y(p[1])-14}"/></g>`).join('') : ''}
    <line class="ax" x1="${L}" x2="${w-30}" y1="${B}" y2="${B}"/>${Array.from({length:11}, (_,i) => i%2 && c==='v' ? '' : TXT(X(i*10), B+f*1.15, i*10, f*.85)).join('')}
    ${o.bx ? `<rect class="shd" data-on="${o.bx}" x="${L-10}" y="${y-30}" width="${w-L-10}" height="60" rx="8"/>` : ''}<rect class="bx" x="${q[1]}" y="${y-h}" width="${q[3]-q[1]}" height="${h*2}"/><path class="bl" d="M${q[0]} ${y}H${q[1]}M${q[3]} ${y}H${q[4]}M${q[0]} ${y-11}V${y+11}M${q[4]} ${y-11}V${y+11}"/><line class="bl md" x1="${q[2]}" x2="${q[2]}" y1="${y-h}" y2="${y+h}"/>
    ${TXT(L+24, T+30, o.n[k], f*1.25, 'nm', 'start')}</g>`; }).join('')}</svg>`).join('');

/* 小テストの 場面：受ける（0）→ 1人目を 採点（1）→ 全員の 点（2）→ 絵の まま ひとこと（3）→ 点が 表に 入る（4〜）。o＝{A, B 点（番号順）} */
const SEAT = (v, i) => `<svg class="seat" viewBox="0 0 100 122" style="--i:${i}"><path class="bd" d="M16 74q0-32 34-32t34 32z"/><circle class="hd0" cx="50" cy="24" r="18"/><text class="sn" x="50" y="60">${i%10+1}</text><rect class="dk" x="2" y="68" width="96" height="52" rx="6"/><rect class="pp" x="22" y="72" width="56" height="44" rx="3"/><path class="wr" pathLength="1" d="M29 82H71M29 91H66M29 100H71M29 109H58"/><g class="pc"><path d="M52 98l4-12 22-22 8 8-22 22z"/></g><text class="sv" x="50" y="106">${v}</text></svg>`;
const NGQ = [4,7,8,12,15,18,19];   // 1人目（13点）の まちがい
const QUIZ = o => `<div class="qz0">${[['A組',o.A,0],['B組',o.B,10]].map(([n,D,k]) => `<div class="room"><b>${n}</b>${D.map((v,i) => SEAT(v, i+k)).join('')}</div>`).join('')}
  <div class="sheet"><h4>小テスト　<span>A組 1番</span><small>1問1点・20問</small></h4><div class="ms">${Array.from({length:20}, (_,i) => `<i class="${NGQ.includes(i) ? 'n' : ''}" style="--i:${i}"><s>${i+1}</s>${NGQ.includes(i) ? '×' : '○'}</i>`).join('')}</div><div class="tot"><b>${o.A[0]}</b>点</div></div></div>`;
const quizRun = (el, t, go) => { const q = el.querySelector('.qz0'), A = go && !still(), k = sc(), was = q.dataset.t; q.dataset.t = t; q.classList.toggle('mv', !still());
  const seats = [...q.querySelectorAll('.seat')], sh = q.querySelector('.sheet');
  if(!A || was === undefined) return;
  if(t === 1){ const a = seats[0].querySelector('.pp').getBoundingClientRect(), b = sh.getBoundingClientRect(); sh.animate([{transform:`translate(${(a.left+a.width/2-b.left-b.width/2)/k}px,${(a.top+a.height/2-b.top-b.height/2)/k}px) scale(${a.width/b.width})`, opacity:.4},{transform:'none', opacity:1}], {duration:380, easing:'ease-out'}); }
  if(t === 4){ const R = seats.map(s => s.querySelector('.pp').getBoundingClientRect());
    el.querySelectorAll('.ptb.wide td').forEach((c,i) => { const b = c.getBoundingClientRect(), a = R[i], s = c.firstElementChild; s.animate([{transform:`translate(${(a.left+a.width/2-b.left-b.width/2)/k}px,${(a.top+a.height/2-b.top-b.height/2)/k}px)`, color:'var(--acc)'},{transform:'none', color:'var(--ink)'}], {duration:620, delay:i*22, easing:'cubic-bezier(.4,0,.2,1)', fill:'backwards'}); }); } };

/* ---- 分散と 標準偏差（①-2） */
const RT = t => `<span class="rt">√<i>${t}</i></span>`, sg_ = v => v > 0 ? '＋'+v : v < 0 ? '−'+(-v) : '0', mn_ = v => v < 0 ? '−'+(-v) : v;
/* プリントの 表：番号・点・偏差・偏差の2乗・合計。o＝{n, v, sum 合計の 番, d／q:[1人目, 2人目, 残り, 合計] の 番（ない ときは 空らん）} */
const DEVT = o => { const m = o.v.reduce((a,b) => a+b)/o.v.length, D = o.v.map(v => v-m), R = (A, s, f, K) => A.map((v,i) => `<td class="wb">${s ? `<span data-c="${K}${i}"${at_(s[Math.min(i, 2)])}>${f(v)}</span>` : ''}</td>`).join('') + `<td class="wb">${s ? `<span${at_(s[3])}>${f(A.reduce((a,b) => a+b))}</span>` : ''}</td>`;
  return `<table class="dvt"><tr><th>番号</th>${o.v.map((_,i) => `<th>${i+1}</th>`).join('')}<th>合計</th></tr><tr><th>${o.n}（点）</th>${o.v.map(v => `<td>${v}</td>`).join('')}<td><span${at_(o.sum)}>${o.v.reduce((a,b) => a+b)}</span></td></tr><tr><th>偏差</th>${R(D, o.d, mn_, 'd')}</tr><tr><th>偏差の2乗</th>${R(D.map(d => d*d), o.q, v => v, 'q')}</tr></table>`; };
/* 表を 出した まま うめる（①-2 A組）。図は 表の 列の 真下：点 → 平均からの 矢印 → 矢印が 一辺の 正方形。o＝{n, v, avg, sd, go:[[番, いま すること], …]}
   番：1・2 平均値、3 1人目・4 2人目・5 残りの 偏差、7・8 平均すると 0、9 1・2人目・10 残りの 2乗、11 分散、13 標準偏差 */
const DEVP = o => { const m = 12, D = o.v.map(v => v-m), w = i => i < 2 ? 3+i : 5, q = i => i < 2 ? 9 : 10, up = D.filter(d => d > 0).reduce((a,b) => a+b, 0);
  const fig = [['l',1208,250,158,104,20,15,24],['v',696,330,86,62,13,12,22]].map(([c,W,H,L,Z,u,r,f]) => { const cw = (W-L-Z)/o.v.length, M = H/2, zx = W-Z/2, a = o.sd*u;
    return `<svg class="ch dvf ${c}" viewBox="0 0 ${W} ${H}"><g data-on="2-"><line class="ml" x1="${L-6}" x2="${W}" y1="${M}" y2="${M}"/>${TXT(L-14, M+f*.35, '平均 '+m, f, 'rd', 'end')}</g>${D.map((d,i) => { const x = L+cw*(i+.5), y = M-d*u, s = d < 0 ? 1 : -1, A = Math.abs(d)*u, org = `style="transform-origin:${x}px ${M}px"`, ly = k => s < 0 ? y-k-7 : y+k+f*.85+5;
      return `<g data-on="${q(i)}-">${d ? `<rect class="sqr" data-grow="${q(i)}" ${org} x="${x-A/2}" y="${Math.min(y,M)}" width="${A}" height="${A}"/>` : ''}<g data-lb="q${i}">${TXT(x, ly(0), d*d, f*1.1, 'nm')}</g></g>
      ${d ? `<g data-on="${w(i)}-"><line class="ml dva" data-grow="${w(i)}" ${org} x1="${x}" x2="${x}" y1="${M}" y2="${y}"/></g>` : ''}<g data-on="0-${q(i)-1}"><g class="dts"><circle cx="${x}" cy="${y}" r="${r}"/>${TXT(x, y+r*.4, o.v[i], r*1.15, 'dn')}</g></g><g data-on="${w(i)}-${q(i)-1}"><g data-lb="d${i}">${TXT(x, ly(r), sg_(d), f, 'rd')}</g></g>`; }).join('')}
      <g data-on="7-8">${TXT(zx, M-f*1.6, '＋'+up, f*1.35, 'rd')}${TXT(zx, M+f*2.4, '−'+up, f*1.35, 'rd')}</g>
      <g data-on="11-"><rect class="sqr av" x="${zx-a/2}" y="${M-a}" width="${a}" height="${a}"/>${TXT(zx, c==='l' ? M-a/2+f*.33 : M-a-8, o.avg, f*.9, 'rd')}${TXT(zx, c==='l' ? M-a-12 : M-a-34, '平均', f*.9, 'nm')}</g>
      <g data-on="13-"><line class="ml dva" x1="${zx-a/2}" x2="${zx+a/2}" y1="${M}" y2="${M}"/>${TXT(zx, M+f*1.35, '一辺', f*.9, 'rd')}${TXT(zx, M+f*2.4, o.sd+'点', f, 'rd')}</g></svg>`; }).join('');
  const F = (c, h, a) => `<div class="${c}"${a}>${h}</div>`;
  return `<div class="dvp"><div class="gol"><b>いま</b>${o.go.map(([k,t]) => `<p data-on="${k}">${t}</p>`).join('')}</div>${DEVT({n:o.n, v:o.v, sum:2, d:[3,4,5,7], q:[9,9,10,11]})}${fig}<div class="dvq">
    ${F('f1', TK(`平均値 ＝ ${FRC('120', 10)} ＝`) + AN(m, 2, 1) + '<span class="un">点</span>', ' data-s="1"')}${F('f2', TK(`偏差の平均 ＝ ${FRC('0', 10)} ＝ <b class="z0">0</b>`), ' data-on="7-8"')}
    ${F('f2', TK(`分散 ＝ ${FRC('44', 10)} ＝`) + AN(o.avg, 11), ' data-s="11"')}${F('f3', TK(`標準偏差 ＝ ${RT(o.avg)} ≒`) + AN(o.sd, 13) + '<span class="un">点</span>', ' data-s="13"')}</div></div>`; };
/* 矢印が 平均の 線から のびる・矢印が 正方形に ひろがる・数が 表へ 上がる */
const devRun = (el, t, go) => { if(!go || still()) return; const k = sc(), E = {duration:380, easing:'ease-out', fill:'backwards'}, f = [...el.querySelectorAll('.dvf')].find(s => s.getBoundingClientRect().width);
  el.querySelectorAll(`[data-grow="${t}"]`).forEach(g => g.animate([{transform:g.tagName === 'rect' ? 'scaleX(0)' : 'scaleY(0)'},{transform:'none'}], E));
  const m = {3:['d',0,1], 4:['d',1,2], 5:['d',2,10], 9:['q',0,2], 10:['q',2,10]}[t]; if(!m) return;
  for(let i=m[1];i<m[2];i++){ const a = f.querySelector(`[data-lb="${m[0]}${i}"]`), c = el.querySelector(`[data-c="${m[0]}${i}"]`), A = a.getBoundingClientRect(), C = c.getBoundingClientRect(), dl = 380+(i-m[1])*45;
    a.animate([{opacity:0},{opacity:1}], {duration:200, delay:180, fill:'backwards'});
    c.animate([{transform:`translate(${(A.left+A.width/2-C.left-C.width/2)/k}px,${(A.top+A.height/2-C.top-C.height/2)/k}px)`, opacity:0},{opacity:1, offset:.15},{transform:'none', opacity:1}], {duration:520, delay:dl, easing:'cubic-bezier(.4,0,.2,1)', fill:'backwards'}); } };
/* 求め方の 流れ（1つずつ 出る） */
const FLOW = A => `<div class="flw">${A.map(([h,a,b,c],i) => `<div class="fb"><h3>${h}</h3><div${at_(i+1)}><p class="w">${c}</p><p>${a}</p><p class="mt v">${b}</p></div></div>`).join('')}</div>`;
/* 3科目の ヒストグラム（プリント 問①-2A）。o＝{w:{科目:答えの 番}, m 平均の 線の 番} */
const H3D = {国語:[0,0,0,3,10,15,10,2,0,0], 数学:[0,1,3,5,7,8,7,5,3,1], 英語:[0,0,0,0,6,28,6,0,0,0]}, H3S = {国語:10, 数学:20, 英語:5};
const HIST3 = o => [['l',1240,532,24],['v',700,770,22]].map(([c,W,H,f]) => `<svg class="ch bxs ${c}" viewBox="0 0 ${W} ${H}">${Object.entries(H3D).map(([n,N],k) => { const l = c==='l', w = l ? 400 : 690, h = l ? 500 : 252, L = 50, Rr = w-16, T = l ? 74 : 40, B = h-46, X = x => L+(Rr-L)*x/100, Y = v => B-(B-T)*v/30, sd = H3S[n], y = T+(l ? 16 : 1), s = o.w[n];
  return `<g transform="translate(${l ? k*420 : 0},${l ? 0 : k*258})">${[10,20,30].map(v => `<line class="gd" x1="${L}" x2="${Rr}" y1="${Y(v)}" y2="${Y(v)}"/>${TXT(L-8, Y(v)+f*.35, v, f*.85, '', 'end')}`).join('')}${TXT(L-48, T-14, '（人）', f*.8, '', 'start')}${TXT(l ? 110 : 120, T-(l ? 38 : 8), n, f*1.4, 'nm')}
    <g data-hl="${s}">${N.map((v,i) => v ? `<rect class="br" x="${X(i*10)+1}" y="${Y(v)}" width="${X(10)-X(0)-2}" height="${B-Y(v)}"/>` : '').join('')}</g><line class="ax" x1="${L}" x2="${Rr}" y1="${B}" y2="${B}"/>${[0,20,40,60,80,100].map(v => TXT(X(v), B+f*1.2, v, f*.85)).join('')}
    <g data-on="${o.m}-"><line class="ml" x1="${X(55)}" x2="${X(55)}" y1="${T-8}" y2="${B}"/>${TXT(X(55), T-16, '平均 55', f, 'rd')}</g><g data-on="${s}-"><path class="ar" d="M${X(55-sd)} ${y}H${X(55+sd)}M${X(55-sd)} ${y-9}v18M${X(55+sd)} ${y-9}v18"/>${TXT(X(55+sd)+8, y+f*.38, '±'+sd, f*1.15, 'rd', 'start')}</g></g>`; }).join('')}</svg>`).join('');
/* 5人の 冊数。o＝{v, hi, st, m:[平均, 番], md 中央値の 番, grow 最後の 1人の はじめの 値} */
const BOOK = o => [['l',1240,532,27],['v',700,770,26]].map(([c,W,H,f]) => { const L = 76, R = W-(c==='l' ? 190 : 120), T = 44, B = H-60, Y = v => B-(B-T)*v/o.hi, bw = (R-L)/5; let g = ''; for(let v=0;v<=o.hi;v+=o.st) g += `<line class="gd" x1="${L}" x2="${R}" y1="${Y(v)}" y2="${Y(v)}"/>${TXT(L-12, Y(v)+f*.35, v, f*.9, '', 'end')}`;
  return `<svg class="ch bxs ${c}" viewBox="0 0 ${W} ${H}">${g}${TXT(L-70, T-20, '（冊）', f*.85, '', 'start')}${o.v.map((v,i) => { const x = L+bw*(i+.5); return `<g${i===2 ? ` data-hl="${o.md}-"` : ''}${i===4 && o.grow ? ` class="gw" style="--k:${o.grow/v}"` : ''}><rect class="br" x="${x-bw*.3}" y="${Y(v)}" width="${bw*.6}" height="${B-Y(v)}"/></g><g${i===4 && o.grow ? ' class="gt"' : ''}>${TXT(x, Y(v)-10, v, f*1.15, 'nm')}</g>${TXT(x, B+f*1.3, i+1+'人目', f*.85)}`; }).join('')}<line class="ax" x1="${L}" x2="${R}" y1="${B}" y2="${B}"/>
    <g data-on="${o.md}-">${TXT(L+bw*2.5, (y => o.m[0] > 5 && y-f < Y(o.m[0]) && y > Y(o.m[0])-8 ? Y(o.m[0])-12 : y)(Y(5)-f*1.75), '真ん中の人', f, 'rd')}</g><g data-on="${o.m[1]}-"><line class="ml" x1="${L}" x2="${R}" y1="${Y(o.m[0])}" y2="${Y(o.m[0])}"/>${TXT(R+8, Y(o.m[0])+f*.35, '平均 '+o.m[0], f, 'rd', 'start')}</g></svg>`; }).join('');
const growRun = (el, t, go) => { const on = !still() && t === 1 && go; el.querySelectorAll('.gw,.gt').forEach(g => g.classList.toggle('go', on)); };
