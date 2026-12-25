/* ====== 箱ひげ図の 図（小さい順に 並べる・点と 箱ひげ図・ヒストグラム） ====== */
const DS_ = n => n ? ` data-s="${n}"` : '', TXT = (x, y, t, f, c='', a='middle') => `<text class="${c}" style="text-anchor:${a}" x="${x}" y="${y}" font-size="${f}">${t}</text>`;
/* 上に 落ちて くる 点：data-drop＝その番 */
const dropRun = (el, t, go) => { if(go && !still()) el.querySelectorAll(`[data-drop="${t}"]`).forEach(g => [...g.children].forEach((c,i) => c.animate([{transform:'translateY(-240px)',opacity:0},{opacity:1,offset:.5},{transform:'none',opacity:1}], {duration:520, delay:i*(g.children.length > 20 ? 30 : 90), easing:'cubic-bezier(.4,0,.7,1)', fill:'backwards'}))); };
/* 点・箱ひげ図。o＝{lo, hi, st 目もり, lab, h 箱の 高さの 半分, top, rows:[{n 名前, f:[最小,Q1,中央,Q3,最大], b:[線,箱,ひげ の 番], dots:[…], ds 点の 番, r 点の 半径（数 か {l,v}）, num 点の 中に 値, off うすく する 番}], ex(図の 場所) → 足す 図} */
const BX = o => [['l',1240,532,27],['v',700,770,26]].map(([c,W,H,f]) => {
  const L = o.rows.some(r => r.n) ? (c==='l' ? 130 : 92) : 40, R = W-46, B = H-84, T = o.top ?? 14, X = x => L+(R-L)*(x-o.lo)/(o.hi-o.lo), bd = (B-T)/o.rows.length, Y = i => T+bd*(i+(o.at ?? .5)), h = o.h || Math.min(34, bd*.3);
  let s = ''; for(let x=o.lo;x<=o.hi;x+=o.st) s += `<line class="gd" x1="${X(x)}" x2="${X(x)}" y1="${T}" y2="${B}"/>${c==='v' && (o.hi-o.lo)/o.st > 12 && (x-o.lo)%(o.st*5) ? '' : TXT(X(x), B+f*1.35, x, f)}`;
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
