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
/* 題の 下の「いま すること」。go＝[[番, 文], …] */
const GOL = go => `<div class="gol"><b>いま</b>${go.map(([k,t]) => `<p data-on="${k}">${t}</p>`).join('')}</div>`;
/* 表を 出した まま うめる（①-2 A組）。図は 表の 列の 真下：点 → 平均からの 矢印 → 矢印が 一辺の 正方形。o＝{n, v, avg, sd, go:[[番, いま すること], …]}
   番：1・2 平均値、3 1人目・4 2人目・5 残りの 偏差、7・8 平均すると 0、9 1・2人目・10 残りの 2乗、11 分散、12〜15 正方形を 2つ 大きく（12 面積・13 単位・14 一辺は？・15 √）、16 もとの 図 */
const DEVP = o => { const m = 12, D = o.v.map(v => v-m), w = i => i < 2 ? 3+i : 5, q = i => i < 2 ? 9 : 10, up = D.filter(d => d > 0).reduce((a,b) => a+b, 0);
  const fig = [['l',1208,250,158,104,20,15,24],['v',696,330,86,62,13,12,22]].map(([c,W,H,L,Z,u,r,f]) => { const cw = (W-L-Z)/o.v.length, M = H/2, zx = W-Z/2, a = o.sd*u;
    return `<svg class="ch dvf ${c}" viewBox="0 0 ${W} ${H}"><g class="zm0" data-off="12-15"><g data-on="2-"><line class="ml" x1="${L-6}" x2="${W}" y1="${M}" y2="${M}"/>${TXT(L-14, M+f*.35, '平均 '+m, f, 'rd', 'end')}</g>${D.map((d,i) => { const x = L+cw*(i+.5), y = M-d*u, s = d < 0 ? 1 : -1, A = Math.abs(d)*u, org = `style="transform-origin:${x}px ${M}px"`, ly = k => s < 0 ? y-k-7 : y+k+f*.85+5;
      return `<g data-on="${q(i)}-">${d ? `<rect class="sqr" data-grow="${q(i)}" ${org} x="${x-A/2}" y="${Math.min(y,M)}" width="${A}" height="${A}"/>` : ''}<g data-lb="q${i}">${TXT(x, ly(0), d*d, f*1.1, 'nm')}</g></g>
      ${d ? `<g data-on="${w(i)}-"><line class="ml dva" data-grow="${w(i)}" ${org} x1="${x}" x2="${x}" y1="${M}" y2="${y}"/></g>` : ''}<g data-on="0-${q(i)-1}"><g class="dts"><circle cx="${x}" cy="${y}" r="${r}"/>${TXT(x, y+r*.4, o.v[i], r*1.15, 'dn')}</g></g><g data-on="${w(i)}-${q(i)-1}"><g data-lb="d${i}">${TXT(x, ly(r), sg_(d), f, 'rd')}</g></g>`; }).join('')}
      <g data-on="7-8">${TXT(zx, M-f*1.6, '＋'+up, f*1.35, 'rd')}${TXT(zx, M+f*2.4, '−'+up, f*1.35, 'rd')}</g>
      <g data-on="11-"><rect class="sqr av" x="${zx-a/2}" y="${M-a}" width="${a}" height="${a}"/>${TXT(zx, c==='l' ? M-a/2+f*.33 : M-a-8, o.avg, f*.9, 'rd')}${TXT(zx, c==='l' ? M-a-12 : M-a-34, '平均', f*.9, 'nm')}</g>
      <g data-on="15-"><line class="ml dva" x1="${zx-a/2}" x2="${zx+a/2}" y1="${M}" y2="${M}"/>${TXT(zx, M+f*1.35, '一辺', f*.9, 'rd')}${TXT(zx, M+f*2.4, o.sd+'点', f, 'rd')}</g></g>${UNT(c, W, H, L+cw*1.5, zx, M, u)}</svg>`; }).join('');
  const F = (c, h, a) => `<div class="${c}"${a}>${h}</div>`;
  return `<div class="dvp">${GOL(o.go)}${DEVT({n:o.n, v:o.v, sum:2, d:[3,4,5,7], q:[9,9,10,11]})}${fig}<div class="dvq">
    ${F('f1', TK(`平均値 ＝ ${FRC('120', 10)} ＝`) + AN(m, 2, 1) + '<span class="un">点</span>', ' data-s="1"')}${F('f2', TK(`偏差の平均 ＝ ${FRC('0', 10)} ＝ <b class="z0">0</b>`), ' data-on="7-8"')}
    ${F('f2', TK(`分散 ＝ ${FRC('44', 10)} ＝`) + AN(o.avg, 11) + '<span class="un" data-s="13">点²</span>', ' data-s="11"')}${F('f3', TK(`標準偏差 ＝ ${RT(o.avg)} ≒`) + AN(o.sd, 15) + '<span class="un">点</span>', ' data-s="15"')}</div></div>`; };
/* 2番の人の 正方形（一辺 4点 → 16点²）と 平均の 正方形（4.4点² → 一辺 2.1点）。x1・x2・M・u＝もとの 図の 場所（そこから 大きく なる） */
const UNT = (c, W, H, x1, x2, M, u) => { const l = c==='l', U = l ? 40 : 38, f = l ? 27 : 23, B = l ? 206 : 240, g = (sd, t, cx, z0, area, un, side, w, c2) => { const a = sd*U, x = cx-a/2;
    return `<g data-on="12-15"><g data-zm="${z0-cx},${M-B},${u/U}" style="transform-origin:${cx}px ${B}px"><rect class="sqr ${c2}" x="${x}" y="${B-a}" width="${a}" height="${a}"/></g>${TXT(cx, B-a-14, t, f*.95, 'nm')}</g>
      <g data-on="12">${TXT(cx, B-a/2+f*.35, area, f*1.15, 'rd')}</g><g data-on="13-15">${TXT(cx, B-a/2+f*.35, area+'点²', f*(sd < 3 ? .92 : 1.15), 'rd')}</g><g data-on="12-15"><line class="ml dva" x1="${x}" x2="${x+a}" y1="${B}" y2="${B}"/></g>${side.map(([k,s]) => `<g data-on="${k}">${TXT(cx, B+f*1.3, '一辺 '+s, f, 'rd')}</g>`).join('')}`; };
  const c1 = l ? 190 : 120, c3 = l ? 800 : 470, t1 = l ? 300 : 210, y = B-(l ? 74 : 70);
  return g(4, '2番の人', c1, x1, '16', '', [['12-15','4点']], 0, '') + g(2.1, '10人の平均', c3, x2, '4.4', '', [['12-14','？'],['15','約2.1点']], 0, 'av')
    + `<g data-on="13-15">${l ? TXT(t1, y, '4点 × 4点 ＝ 16点²', f*1.05, 'nm', 'start') + TXT(t1, y+f*1.5, '一辺 → 2乗 → 面積', f*.9, '', 'start') : TXT(t1, y, '4点 × 4点', f, 'nm', 'start') + TXT(t1, y+f*1.4, '＝ 16点²', f, 'nm', 'start')}</g>
    <g data-on="15">${l ? TXT(c3+76, y+6, '√4.4 ≒ 2.1点', f*1.05, 'rd', 'start') + TXT(c3+76, y+6+f*1.5, '面積 → √ → 一辺', f*.9, '', 'start') : TXT(c3+58, y+10, '√4.4', f, 'rd', 'start') + TXT(c3+58, y+10+f*1.4, '≒ 2.1点', f, 'rd', 'start')}</g>`; };
/* 矢印が 平均の 線から のびる・矢印が 正方形に ひろがる・数が 表へ 上がる */
const devRun = (el, t, go) => { if(!go || still()) return; const k = sc(), E = {duration:380, easing:'ease-out', fill:'backwards'}, f = [...el.querySelectorAll('.dvf')].find(s => s.getBoundingClientRect().width);
  el.querySelectorAll(`[data-grow="${t}"]`).forEach(g => g.animate([{transform:g.tagName === 'rect' ? 'scaleX(0)' : 'scaleY(0)'},{transform:'none'}], E));
  if(t === 12) f.querySelectorAll('[data-zm]').forEach(g => { const [x,y,z] = g.dataset.zm.split(','); g.animate([{transform:`translate(${x}px,${y}px) scale(${z})`},{transform:'none'}], {duration:750, easing:'cubic-bezier(.4,0,.2,1)', fill:'backwards'}); });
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

/* ---- 偏差値（①-3）。図は .dvp の 中（表の 下）に 置く：横 1208×290・縦 696×410 */
const KD = [['数学',70,60,10,'＋10','1','60'],['英語',80,70,20,'＋10','0.5','55']];
/* 表：w＝科目ごとに [得点, 平均, 標準偏差, 差, 何個分, 偏差値] の 見える 番（null＝空らん） */
const KAB = [['A組',16,12,'2.1','＋4','1.9','69'],['B組',16,12,'5.8','＋4','0.7','57']];
const KTB = (w, T=KD) => `<table class="kst"><tr>${['','得点','平均','標準偏差','平均との差','標準偏差<br>何個分','偏差値'].map(t => `<th>${t}</th>`).join('')}</tr>${T.map((R,i) => `<tr><th>${R[0]}</th>${R.slice(1).map((v,j) => `<td class="${j > 2 ? 'wb' : ''}">${w[i][j] == null ? '' : `<span data-s="${w[i][j]}">${v}</span>`}</td>`).join('')}</tr>`).join('')}</table>`;
const KSV = f => [['l',1208,290,25],['v',696,410,23]].map(([c,W,H,z]) => `<svg class="ch kfg ${c}" viewBox="0 0 ${W} ${H}">${f(c,W,H,z)}</svg>`).join('');
const ARH = (a, b, y) => { const s = Math.sign(b-a); return `<path class="ar" d="M${a} ${y}H${b}M${b-s*11} ${y-8}L${b} ${y}L${b-s*11} ${y+8}"/>`; };
const KDT = (x, y, v, r=20, c='', mv) => `<g class="dts ${c}"${mv ? ` data-mv="${mv}"` : ''}><circle cx="${x}" cy="${y}" r="${r}"/>${TXT(x, y+r*.38, v, r*1.05, 'dn')}</g>`;
const KAX = (a, b, y) => `<line class="ax" x1="${a}" x2="${b}" y1="${y}" y2="${y}"/>`;
/* 2科目を 0〜100点の 目もりに：得点 0 → 平均 1 → 差 2 → 標準偏差の 帯 4 */
const KTF = () => KSV((c,W,H,f) => { const L = c==='l' ? 110 : 76, R = W-30, B = H-40, X = v => L+(R-L)*v/100, bd = (B-6)/2;
  return [0,20,40,60,80,100].map(v => `<line class="gd" x1="${X(v)}" x2="${X(v)}" y1="4" y2="${B}"/>${TXT(X(v), B+f*1.25, v, f*.9)}`).join('') + KAX(L, R, B) + KD.map(([n,x,m,sd,d],i) => { const y0 = 6+bd*i, y = y0+bd*.58;
    return TXT(L-18, y+f*.35, n, f*1.05, 'nm', 'end') + `<rect class="shd" data-on="4-" x="${X(m-sd)}" y="${y0+f*1.35}" width="${X(m+sd)-X(m-sd)}" height="${bd-f*1.35-8}"/><g data-on="1-"><line class="ml" x1="${X(m)}" x2="${X(m)}" y1="${y0+f*1.3}" y2="${y0+bd-6}"/>${TXT(X(m), y0+f, '平均 '+m, f, 'rd')}</g><g data-on="2-">${ARH(X(m), X(x)-22, y)}${TXT((X(m)+X(x))/2-8, y-12, d, f*.95, 'rd')}</g><g data-on="4-">${TXT(X(m-sd)-8, y+f*.35, '標準偏差 '+sd, f*.9, 'rd', 'end')}</g>` + KDT(X(x), y, x); }).join(''); });
/* 1科目を 大きく：点の 目もり → 差 → ものさし → 偏差値の 目もり。o＝{n, m, sd, x, w:[差, ものさし, 偏差値の 目もり, 40・50・60 の ことば, 答え]} */
const KRL = (X, z, y, h, f, t='個') => { const s = Math.sign(z), A = Math.abs(z), P = []; for(let k=0;k<A;k++){ const e = Math.min(1, A-k), a = X(s*k), b = X(s*(k+e)); P.push(`<rect class="rul" style="transform-origin:${X(s*k)}px ${y}px" x="${Math.min(a,b)}" y="${y}" width="${Math.abs(b-a)}" height="${h}"/>${TXT((a+b)/2, y+h/2+f*.36, +e.toFixed(1)+t, f, 'rd')}`); } return P.join(''); };
const KSC = o => KSV((c,W,H,f) => { const l = c==='l', L = l ? 150 : 96, R = W-14, X = k => L+(R-L)*(k+2.25)/4.5, z = (o.x-o.m)/o.sd, d = o.x-o.m, y1 = l ? 78 : 100, yr = l ? 135 : 178, y3 = l ? 214 : 300, K = [-2,-1,0,1,2];
  const tk = (y, g) => K.map(k => { const t = g(k); return t == null ? '' : `<path class="ax" d="M${X(k)} ${y-9}v18"/>${TXT(X(k), y+f*1.75, t, f, k ? '' : 'rd')}`; }).join('');
  return `<line class="ml" x1="${X(0)}" x2="${X(0)}" y1="${y1-34}" y2="${y1}"/>` + TXT(L-14, y1+f*.35, o.n, f*1.05, 'nm', 'end') + KAX(L, R, y1) + tk(y1, k => o.m+k*o.sd > 100 ? null : o.m+k*o.sd) + TXT(X(0)-10, y1-20, '平均', f*.95, 'rd', 'end')
    + `<g data-on="${o.w[0]}-">${ARH(X(0), X(z), y1-32)}${TXT((X(0)+X(z))/2, y1-44, '＋'+d+'点', f*1.05, 'rd')}</g><line class="sl" data-on="${o.w[4]}-" x1="${X(z)}" x2="${X(z)}" y1="${y1}" y2="${y3}"/>` + KDT(X(z), y1, o.x, l ? 20 : 18)
    + `<g data-on="${o.w[1]}-">${TXT(L-14, yr+17+f*.35, '何個分', f*.9, '', 'end')}${KRL(X, z, yr, 36, f*.95)}</g><g data-on="${o.w[2]}-">${TXT(L-14, y3+f*.35, '偏差値', f*1.05, 'nm', 'end')}${KAX(L, R, y3)}${tk(y3, k => 50+10*k)}</g>
    <g data-on="${o.w[3]}-">${[[-1,'1個分下'],[0,'平均'],[1,'1個分上']].map(([k,t]) => TXT(X(k), y3+f*2.75, t, f*.85, 'rd')).join('')}</g><g data-on="${o.w[4]}-">${KDT(X(z), y3, 50+10*z, l ? 24 : 21, 'hot', `0,${y1-y3}`)}</g>`; });
/* 得点の 順と 偏差値の 順が 入れかわる */
const KCR = () => KSV((c,W,H,f) => { const l = c==='l', L = l ? 150 : 96, R = W-24, y1 = l ? 74 : 90, y3 = l ? 214 : 300, X = v => L+(R-L)*v/100, Z = v => L+(R-L)*(v-40)/30;
  const tk = (y, V, g) => V.map(v => `<path class="ax" d="M${g(v)} ${y-9}v18"/>${TXT(g(v), y+f*1.75, v, f*.9)}`).join('');
  return TXT(L-14, y1+f*.35, '得点', f*1.05, 'nm', 'end') + KAX(L, R, y1) + tk(y1, [0,20,40,60,80,100], X) + `<g data-on="1-">${TXT(L-14, y3+f*.35, '偏差値', f*1.05, 'nm', 'end')}${KAX(L, R, y3)}${tk(y3, [40,50,60,70], Z)}</g>`
    + KD.map(([n,x,,,,,h],i) => `<g data-on="1-"><line class="${i ? 'kln' : 'sl'}" x1="${X(x)}" x2="${Z(+h)}" y1="${y1}" y2="${y3}"/></g>${KDT(X(x), y1, x)}${TXT(X(x), y1-30, n, f, 'nm')}<g data-on="1-">${KDT(Z(+h), y3, h, 24, i ? '' : 'hot', `${X(x)-Z(+h)},${y1-y3}`)}${TXT(Z(+h), y3-34, n, f, i ? 'nm' : 'rd')}</g>`).join(''); });
/* 問①-3A ⑴：同じ 長さの 差に、長さの ちがう ものさし。o＝{rows:[[科目, 平均, 標準偏差, 得点, ものさしの 番]], a 差の 番, e ひとことの 番} */
const KRU = o => [['l',1240,532,27],['v',700,770,25]].map(([c,W,H,f]) => { const l = c==='l', L = l ? 230 : 120, u = l ? 58 : 38, bd = l ? 225 : 300;
  return `<svg class="ch bxs ${c}" viewBox="0 0 ${W} ${H}">${o.rows.map(([n,m,sd,x,s],i) => { const y = bd*i+92, X = k => L+k*sd*u, z = (x-m)/sd; return TXT(L-(l ? 60 : 34), y+f*.35, n, f*1.25, 'nm', 'end') + `<line class="ml" x1="${L}" x2="${L}" y1="${y-34}" y2="${y+92}"/>${TXT(L, y-46, '平均 '+m, f, 'rd')}<g data-on="${o.a}-">${ARH(L, X(z)-26, y)}${TXT((L+X(z))/2, y-14, '＋'+(x-m)+'点', f*1.1, 'rd')}</g>${KDT(X(z), y, x, 24)}<g data-on="${s}-">${KRL(X, z, y+38, 46, f)}${TXT(L, y+f+94, `標準偏差 ${sd}点　→　${z}個分`, f, 'nm', 'start')}</g>`; }).join('')}<g data-on="${o.e}-">${TXT(W/2, l ? 500 : 700, l ? '同じ12点上でも、散らばりが小さい数学の方が、偏差値は高い' : '散らばりが小さい数学の方が、偏差値は高い', f*1.1, 'rd')}</g></svg>`; }).join('');
/* 問①-3A ⑵⑶：偏差値の 目もりに ものさし */
const KHS = o => [['l',1240,532,30],['v',700,770,27]].map(([c,W,H,f]) => { const l = c==='l', y = l ? 330 : 400, X = k => W/2+k*(l ? 215 : 122), v = 50+10*o.z;
  return `<svg class="ch bxs ${c}" viewBox="0 0 ${W} ${H}">${KAX(X(-2.4), X(2.4), y)}${[-2,-1,0,1,2].map(k => `<path class="ax" d="M${X(k)} ${y-12}v24"/>${TXT(X(k), y+f*2, 50+10*k, f*1.15, k ? '' : 'rd')}`).join('')}${TXT(X(0), y+f*3.3, '平均', f, 'rd')}<line class="ml" x1="${X(0)}" x2="${X(0)}" y1="${y-190}" y2="${y}"/><g data-on="2-">${ARH(X(0), X(o.z), y-150)}${TXT((X(0)+X(o.z))/2, y-168, (o.z < 0 ? '−' : '＋')+Math.abs(o.z*10), f*1.2, 'rd')}</g><g data-on="3-">${KRL(X, o.z, y-110, 56, f*1.1)}</g>${KDT(X(o.z), y, v, 27)}</svg>`; }).join('');
/* ものさしが 1個ずつ のびる・点が 得点の 目もりから 偏差値の 目もりへ 動く */
const kRun = (el, t, go) => { if(!go || still()) return; const q = c => el.querySelectorAll(`[data-on="${t}-"] ${c}`);
  el.querySelectorAll('svg').forEach(v => v.querySelectorAll(`[data-on="${t}-"] .rul`).forEach((g,i) => g.animate([{transform:'scaleX(0)'},{transform:'none'}], {duration:420, delay:i*420, easing:'ease-out', fill:'backwards'})));
  q('[data-mv]').forEach(g => { const [x,y] = g.dataset.mv.split(','); g.animate([{transform:`translate(${x}px,${y}px)`},{transform:'none'}], {duration:800, easing:'cubic-bezier(.4,0,.2,1)', fill:'backwards'}); }); };
/* 偏差値の 前：①-2 の A組・B組に いる 16点の 2人（差が 同じでも 順位が ちがう）。10人の 点 0 → 平均と 差 1 → 順位 3 → 標準偏差の 帯 4 */
const KPT = {A組:[13,8,12,11,10,14,12,11,13], B組:[17,5,13,20,7,15,3,18,6]};
const KRK = () => KSV((c,W,H,f) => { const l = c==='l', L = l ? 110 : 70, R = W-(l ? 40 : 24), B = H-40, X = v => L+(R-L)*v/20, bd = B/2, q = l ? 9 : 8;
  return [0,5,10,15,20].map(v => TXT(X(v), B+f*1.3, v, f*.9)).join('') + KAB.map(([n,x,m,sd],i) => { const y = bd*(i+1)-10, y0 = y-(l ? 100 : 130), n_ = {}, P = KPT[n], up = P.filter(v => v > x).sort((a,b) => b-a);
    return `<rect class="shd" data-on="4-" x="${X(m-sd)}" y="${y0}" width="${X(m+ +sd)-X(m-sd)}" height="${y-y0}"/>` + TXT(L-18, y-8, n, f*1.05, 'nm', 'end') + KAX(L, R, y)
      + P.map(v => { n_[v] = (n_[v]||0)+1; return `<circle class="kpt" cx="${X(v)}" cy="${y-q-3-(n_[v]-1)*(q*2+2)}" r="${q}"/>`; }).join('') + KDT(X(x), y-18, x, l ? 18 : 16, 'hot')
      + `<g data-on="1-"><line class="ml" x1="${X(m)}" x2="${X(m)}" y1="${y0+4}" y2="${y}"/>${ARH(X(m), X(x), y0+24)}${TXT((X(m)+X(x))/2-4, y0+16, '＋4', f, 'rd')}</g><g data-on="1-3">${TXT(X(m)-9, y0+26, '平均 12', f*.95, 'rd', 'end')}</g>
      <g data-on="3-">${up.map((v,k) => TXT(X(v), y-q*2-10, k+1, f*.85)).join('')}${TXT(X(x)+(i ? 0 : 10), y-40, up.length+1+'位', f, 'rd', i ? 'middle' : 'start')}</g><g data-on="4-">${TXT(X(m-sd)-8, y0+26, '標準偏差 '+sd, f*.9, 'rd', 'end')}</g>`; }).join(''); });
/* 同じ 4点に、長さの ちがう ものさし（標準偏差）。A組 1・B組 2 */
const KR2 = () => KSV((c,W,H,f) => { const l = c==='l', L = l ? 150 : 96, u = l ? 168 : 96, bd = l ? 145 : 190; return KAB.map(([n,x,m,sd],i) => { const y = bd*i+(l ? 40 : 60), X = k => L+k*sd*u, z = 4/sd;
    return TXT(L-24, y+42, n, f*1.15, 'nm', 'end') + `<line class="ml" x1="${L}" x2="${L}" y1="${y-16}" y2="${y+92}"/>${ARH(L, X(z)-22, y)}${TXT((L+X(z))/2, y-10, '＋4点', f, 'rd')}${KDT(X(z), y, x, 20, 'hot')}<g data-on="${i+1}-">${i ? `<rect class="kgh" x="${L}" y="${y+28}" width="${X(1)-L}" height="42"/>${TXT((X(z)+X(1))/2, y+57, 'あと0.3個', f*.85)}` : ''}${KRL(X, z, y+28, 42, f)}${TXT(L+6, y+70+f, `1個 ＝ ${n}の標準偏差 ${sd}点`, f*.88, '', 'start')}</g>`; }).join(''); });
/* 何個分 → 10倍 → 50を たす（＝偏差値）。目もりが 1段ずつ ふえ、点が 下りる */
const K50 = () => KSV((c,W,H,f) => { const l = c==='l', L = l ? 190 : 124, R = W-14, X = k => L+(R-L)*(k+2.3)/4.6, d = l ? 96 : 140, y0 = l ? 46 : 50, Y = i => y0+d*i, M = [k => k, k => k*10, k => 50+10*k];
  return ['何個分','10倍する','50をたす'].map((t,i) => `<g data-on="${i}-">${TXT(L-14, Y(i)+f*.35, t, f*.98, i ? 'rd' : 'nm', 'end')}${i === 2 ? TXT(L-14, Y(i)+f*1.55, '＝偏差値', f*.98, 'rd', 'end') : ''}${KAX(L, R, Y(i))}${[-2,-1,0,1,2].map(k => `<path class="ax" d="M${X(k)} ${Y(i)-9}v18"/>${TXT(X(k), Y(i)+f*1.75, String(M[i](k)).replace('-','−'), f, k ? '' : 'rd')}`).join('')}${[1.9,.7].map((z,j) => KDT(X(z), Y(i), Math.round(M[i](z)*10)/10, l ? 22 : 20, j ? '' : 'hot', i ? `0,${-d}` : '')).join('')}</g>`).join('')
    + TXT(X(1.9), y0-28, 'A組', f*.9, 'rd') + TXT(X(.7), y0-28, 'B組', f*.9, 'nm') + TXT(X(0), y0-18, '平均の人', f*.85, 'rd'); });
/* ---- 散布図（②）。SCT(o)：o＝{x:[下, 上, 刻み, 名前], y:[…], pts, sz:[横用 [W,H], 縦用 [W,H]], cls, on:i → 点が 出る 番, hot:i → 赤く する 番, bg・ex:g → 足す 図}。g＝{X, Y, f, l, L, R, T, B} */
const SCT = o => [['l',...o.sz[0],25],['v',...o.sz[1],23]].map(([c,W,H,f]) => { const l = c==='l', L = l ? 118 : 84, R = W-26, T = 20, B = H-f*2.9, [x0,x1,xs,xn] = o.x, [y0,y1,ys,yn] = o.y, X = v => L+(R-L)*(v-x0)/(x1-x0), Y = v => B-(B-T)*(v-y0)/(y1-y0), g = {X,Y,f,l,L,R,T,B}, up = (a,b,s) => Array.from({length:Math.round((b-a)/s)+1}, (_,i) => a+i*s), yl = yn.replace(/（.*/,'');
  return `<svg class="ch ${o.cls} ${c}" viewBox="0 0 ${W} ${H}"><g${o.ax ? ` data-on="${o.ax}-"` : ''}>${up(x0,x1,xs).map(v => `<line class="gd" x1="${X(v)}" x2="${X(v)}" y1="${T}" y2="${B}"/>${TXT(X(v), B+f*1.15, v, f*.9)}`).join('')}${up(y0,y1,ys).map(v => `<line class="gd" x1="${L}" x2="${R}" y1="${Y(v)}" y2="${Y(v)}"/>${TXT(L-9, Y(v)+f*.32, v, f*.9, '', 'end')}`).join('')}${KAX(L,R,B)}<line class="ax" x1="${L}" x2="${L}" y1="${T}" y2="${B}"/>${TXT((L+R)/2, B+f*2.45, xn, f, 'nm')}${[...yl].map((k,i) => TXT(l ? 26 : 16, (T+B)/2+(i-(yl.length-1)/2)*f*1.15+f*.35, k, f, 'nm')).join('')}</g>${o.bg ? o.bg(g) : ''}
    ${o.pts.map(([x,y],i) => { const n = o.on ? o.on(i) : 0, h = o.hot && o.hot(i); return `<g class="spt"${n ? ` data-on="${n}-"` : ''}><circle class="kdot" cx="${X(x)}" cy="${Y(y)}" r="${l ? 9.5 : 9}"/>${h ? `<circle class="kdot h" data-on="${h}" cx="${X(x)}" cy="${Y(y)}" r="${l ? 11 : 10}"/>` : ''}</g>`; }).join('')}${o.ex ? o.ex(g) : ''}</svg>`; }).join('');
const ARS = (x1,y1,x2,y2,c='sar') => { const a = Math.atan2(y2-y1,x2-x1), p = d => `${x2-22*Math.cos(a+d)} ${y2-22*Math.sin(a+d)}`; return `<path class="${c}" d="M${x1} ${y1}L${x2} ${y2}M${p(.45)}L${x2} ${y2}L${p(-.45)}"/>`; };
/* 点が 1つずつ 出る（.pop の 番 t） */
const popRun = n => (el, t, go) => { if(t !== n || !go || still()) return; el.querySelectorAll('svg').forEach(v => v.querySelectorAll(`.spt[data-on="${n}-"]`).forEach((g,i) => g.animate([{opacity:0,transform:'translateY(-46px)'},{opacity:1,transform:'none'}], {duration:300, delay:i*130, easing:'ease-out', fill:'backwards'}))); };
/* 正・負・なし の 3つの 図（プリント No.6 の 枠と 同じ 点）。k 番目の 名前は 番 k+2 */
const C3D = [[[77,76],[18,37],[56,52],[43,42],[45,53],[48,41],[24,26],[48,54],[39,45],[94,86],[54,57],[46,24],[47,55],[42,35],[37,25],[46,48],[57,60],[48,44],[63,52],[48,48],[51,50],[71,77],[58,61],[44,46],[48,56]],[[77,30],[18,93],[56,42],[43,53],[45,62],[48,44],[24,69],[48,58],[39,63],[94,12],[54,51],[46,31],[47,60],[42,49],[37,48],[46,55],[57,49],[48,48],[63,30],[48,51],[51,48],[71,42],[58,48],[44,56],[48,59]],[[77,56],[18,78],[56,44],[43,45],[45,64],[48,36],[24,45],[48,62],[39,57],[94,48],[54,58],[46,7],[47,64],[42,35],[37,24],[46,53],[57,59],[48,42],[63,32],[48,49],[51,48],[71,69],[58,59],[44,52],[48,65]]];
const COR3 = () => { const N = [['正の相関','一方が大きいほど、','もう一方も大きい',1],['負の相関','一方が大きいほど、','もう一方は小さい',-1],['相関がない','どちらとも','言えない',0]];
  return [['l',1240,532,27],['v',700,770,25]].map(([c,W,H,f]) => { const l = c==='l', w = l ? 372 : 330, h = l ? 300 : 222; return `<svg class="ch bxs ${c}" viewBox="0 0 ${W} ${H}">${C3D.map((P,k) => { const x0 = l ? 26+k*418 : 14, y0 = l ? 24 : 12+k*256, X = v => x0+w*v/100, Y = v => y0+h-h*v/100, [n,a,b,s] = N[k], tx = l ? x0+w/2 : x0+w+26, ty = l ? y0+h+56 : y0+78, an = l ? 'middle' : 'start';
    return `<path class="ax" fill="none" d="M${x0} ${y0}V${y0+h}H${x0+w}"/>${P.map(([x,y]) => `<circle class="kdot" cx="${X(x)}" cy="${Y(y)}" r="${l ? 7.5 : 6.5}"/>`).join('')}<g data-on="${k+2}-">${s ? ARS(X(12), Y(50-38*s), X(88), Y(50+38*s)) : ''}${TXT(tx, ty, n, f*1.45, s ? 'rd' : 'nm', an)}${TXT(tx, ty+f*1.75, a, f, '', an)}${TXT(tx, ty+f*3.1, b, f, '', an)}</g>`; }).join('')}</svg>`; }).join(''); };
/* アイスと 水の事故（問②-1C）。o＝{x:「原因では ない」の 番, h:[気温, → アイス, → 事故] の 番} */
const ICE = o => [['l',1240,532,29],['v',700,770,25]].map(([c,W,H,f]) => { const l = c==='l', bw = l ? 300 : 236, bh = 92, A = [l ? 250 : 142, l ? 390 : 520], C = [l ? 990 : 558, A[1]], K = [W/2, l ? 90 : 130], bx = ([x,y],t,k='') => `<rect class="cbx ${k}" x="${x-bw/2}" y="${y-bh/2}" width="${bw}" height="${bh}" rx="14"/>${TXT(x, y+f*.38, t, f*1.1, k ? 'dn' : 'nm')}`, lb = (x,y,t,a) => TXT(x, y, t, f, 'rd', a);
  return `<svg class="ch bxs ${c}" viewBox="0 0 ${W} ${H}"><line class="kln" x1="${A[0]+bw/2}" x2="${C[0]-bw/2}" y1="${A[1]}" y2="${A[1]}"/>${TXT(W/2, A[1]+(l ? 70 : 84), '正の相関', f, 'nm')}${bx(A,'アイスの売上')}${bx(C,'水の事故')}
    ${o.x ? `<g data-on="${o.x}-">${ARS(A[0]+bw/2+6, A[1], C[0]-bw/2-8, A[1])}<path class="xx" d="M${W/2-26} ${A[1]-26}l52 52m0 -52l-52 52"/>${lb(W/2, A[1]-(l ? 62 : 84), l ? 'アイスが事故を起こすわけではない' : 'アイスは原因ではない')}</g>` : ''}
    ${o.h ? `<g data-on="${o.h[0]}-">${bx(K,'暑い日','k')}</g><g data-on="${o.h[1]}-">${ARS(K[0]-bw/2+20, K[1]+bh/2+6, A[0]+30, A[1]-bh/2-10)}${lb((K[0]+A[0])/2-(l ? 60 : 40), (K[1]+A[1])/2-6, 'よく売れる', 'end')}</g><g data-on="${o.h[2]}-">${ARS(K[0]+bw/2-20, K[1]+bh/2+6, C[0]-30, C[1]-bh/2-10)}${lb((K[0]+C[0])/2+(l ? 60 : 40), (K[1]+C[1])/2-6, '水遊びが増える', 'start')}</g>` : ''}</svg>`; }).join('');
