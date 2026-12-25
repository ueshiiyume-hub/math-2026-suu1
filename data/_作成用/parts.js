/* ====== データ分析の 部品 ======
   ページ＝1つの 例・問（1ページに 2つ 入れない）＝{tag:'例2', name（目次）, t（題）, big（扉の 題）, pre（扉の 小さい 前置き）, pic, q:true（問）, rows（式）か body, steps}
   steps の 0番は 扉（グラフも 式も ない）。{lit, off, call, memo}：lit＝色を つける 棒（左から 順に）／off＝点線で かこむ 棒／
   call＝[棒, ことば]（棒の 上の 吹き出し、1回に 1つ・20字まで）／memo＝先生用メモ（N で 出る）
   ask＝発問（文字か {q 問い, a 答え}、side:'r' で 右）。答えの 図・式は 次の 番に。同じ 聞き方を くり返さない。late＝動きが 終わってから 出す
   扉：dask＝扉の 発問、doorN＝扉の 最後の 番（picS＝図が 出る 番） */
const N10 = [1,10,45,120,210,252,210,120,45,10,1], P10 = N10.map(n => (n/1024).toFixed(3));
const YM = 0.312;
/* 色の ついた 棒の 上に 出る 小さな コイン 10枚（表 k枚）＝この 棒は どんな 結果か */
const mini = (k, x, y, r) => `<g class="mc">${N10.slice(1).map((_,i) => `<circle class="${i<k?'h':''}" cx="${x+(i%5-2)*r*2.3}" cy="${y-r-(i<5?2.3*r:0)}" r="${r}"/>`).join('')}</g>`;
const chart = (cls, W, H, fv, fx) => {
  const b = H - fx*2.75, w = W/11, h = k => N10[k]/1024/YM*(b-10);
  return `<svg class="ch ${cls}" viewBox="0 0 ${W} ${H}" data-w="${W}" data-b="${b}" data-f="${fv}" role="img" aria-label="コイン10枚の表の枚数の確率分布">
    ${N10.map((_,k) => `<g data-k="${k}"><rect class="col" x="${k*w+3}" y="${Math.min(60, b-h(k)-9-fv*1.2-w*.4)}" width="${w-6}" height="${b+fx*1.5+4-Math.min(60, b-h(k)-9-fv*1.2-w*.4)}" rx="8"/>
      <rect class="br" x="${k*w+w*.16}" y="${b-h(k)}" width="${w*.68}" height="${h(k)}"/>
      <text class="vl" x="${(k+.5)*w}" y="${b-h(k)-9}" font-size="${fv}">${P10[k]}</text>
      <text class="xn" x="${(k+.5)*w}" y="${b+fx*1.15}" font-size="${fx}">${k}</text>${mini(k, (k+.5)*w, b-h(k)-9-fv*1.12, w*.077)}</g>`).join('')}
    <line class="ax" x1="0" x2="${W}" y1="${b}" y2="${b}"/>
    <text x="${W/2}" y="${H-8}" font-size="${fx*.78}">表の枚数 <tspan font-style="italic" font-family="Times New Roman,serif" font-size="${fx*.95}">X</tspan></text>${/sim/.test(cls) ? '' : `<text class="src" x="${W-6}" y="${H-8}" font-size="${fx*.7}">高さ：計算した確率</text>`}<g class="cg"></g></svg>`;
};
function call(svg, c){
  const g = svg.querySelector('.cg'), key = c ? c.join() : ''; if(g.dataset.c === key) return; g.dataset.c = key;
  if(!c){ g.innerHTML = ''; return; }
  const [k, t] = c, W = +svg.dataset.w, f = +svg.dataset.f*1.12, x = (k+.5)*W/11;
  const y = +svg.querySelector(`[data-k="${k}"] .vl`).getAttribute('y') - f*1.05, w = [...t].reduce((s,q) => s + (q.charCodeAt(0) < 256 ? .6 : 1), 0)*f + f*1.4, h = f*1.9;
  const cw = W/11, r = 8;
  /* 低い となりの 棒に かからない ように：左の 棒は 右はしを、右の 棒は 左はしを 列に そろえる */
  const l = Math.max(2, Math.min(W-w-2, k <= 3 ? (k+1)*cw-3-w : k >= 7 ? k*cw+3 : x-w/2)), u = y-h-12;
  if(u < 2){   // 高い 棒で 上に 入らない：値の 右よこに 出す
    const x0 = (k+1)*cw+14, cy = Math.max(h/2+2, y+f*.7), v = cy-h/2;
    g.innerHTML = `<g class="call"><path d="M${x0+r} ${v}h${w-2*r}q${r} 0 ${r} ${r}v${h-2*r}q0 ${r} ${-r} ${r}h${-(w-2*r)}q${-r} 0 ${-r} ${-r}V${cy+10}L${x0-14} ${cy}L${x0} ${cy-10}V${v+r}q0 ${-r} ${r} ${-r}z"/><text x="${x0+w/2}" y="${v+h*.68}" font-size="${f}">${t}</text></g>`;
    return;
  }
  g.innerHTML = `<g class="call"><path d="M${l+r} ${u}h${w-2*r}q${r} 0 ${r} ${r}v${h-2*r}q0 ${r} ${-r} ${r}H${x+11}L${x} ${y}L${x-11} ${y-12}H${l+r}q${-r} 0 ${-r} ${-r}v${-(h-2*r)}q0 ${-r} ${r} ${-r}z"/><text x="${l+w/2}" y="${u+h*.68}" font-size="${f}">${t}</text></g>`;
}
/* 番ごとの 絵。data-s＝その番から 見える（場所は はじめから ある ので、ほかの ものは 動かない） */
let LAST = [-1,-1];
function drawStep(el, p, t){
  const s = p.steps[t], i = DECK.pages.indexOf(p), fwd = LAST[0]===i && t===LAST[1]+1; LAST = [i,t];
  el.dataset.t = t; halt(el); if(p.run) p.run(el, t, fwd);
  el.querySelectorAll('[data-s]').forEach(e => { const on = +e.dataset.s <= t, was = e.classList.contains('show'); e.classList.toggle('show', on); e.classList.toggle('fd', on && !was && fwd && !e.dataset.fly); });
  el.querySelectorAll('[data-dim]').forEach(e => e.classList.toggle('dim', +e.dataset.dim <= t));
  const door = el.querySelector('.door'); const dn = p.doorN || 0; if(door){ door.classList.toggle('on', t<=dn); el.classList.toggle('dr', t<=dn); }
  setAsk(el, s.late && fwd && !still() ? null : s.ask);
  if(t===dn+1 && fwd && door) grow(el.querySelector('.ttl'));
  el.querySelectorAll('svg.ch').forEach(v => {
    v.querySelectorAll('g[data-k]').forEach(g => {
      const k = +g.dataset.k, n = (s.lit||[]).indexOf(k), was = g.classList.contains('lit');
      g.querySelectorAll('rect,text').forEach(q => q.style.transitionDelay = n > 0 && !was ? n*.35+'s' : '0s');
      g.classList.toggle('lit', n >= 0); g.classList.toggle('off', (s.off||[]).includes(k));
    });
    v.classList.toggle('nc', !!s.call || !!p.run); call(v, s.call);
  });
  if(fwd) el.querySelectorAll(`[data-fly][data-s="${t}"]`).forEach((e,n) => fly(el, e, n));
}
function clearStep(el){ halt(el); delete el.dataset.t; el.querySelectorAll('.lit,.off,.show,.on').forEach(g => g.classList.remove('lit','off','show','on')); el.querySelectorAll('.cg').forEach(g => { g.innerHTML = ''; g.dataset.c = ''; }); }
/* 動きは 説明の 中身なので、パソコンの「アニメーション効果」が オフでも 動かす（止めるのは 撮影用の ?final だけ） */
const still = () => document.body.classList.contains('final');
const sc = () => stage.getBoundingClientRect().width / (document.body.classList.contains('portrait') ? 720 : 1280);
/* 扉の 題が 左上へ 移る */
function grow(e){ if(still()) return; const r = e.getBoundingClientRect(), b = stage.getBoundingClientRect(), k = sc(), z = Math.min(1.8, b.width*.92/r.width);
  e.animate([{transform:`translate(${(b.left+b.width/2-r.width*z/2-r.left)/k}px,${(b.top+b.height/2-r.top-r.height/2)/k}px) scale(${z})`},{transform:'none'}], {duration:500, easing:'cubic-bezier(.3,.7,.3,1)'}); }
/* 値・記号を 元の 場所から 運ぶ：data-fly＝棒の 番号（棒の 上の 数から）か、元の 要素の セレクタ */
function fly(el, e, n){ if(still()) return; const w = e.dataset.fly, svg = [...el.querySelectorAll('svg.ch')].find(v => v.getBoundingClientRect().width);
  const src = /^\d+$/.test(w) ? svg && svg.querySelector(`[data-k="${w}"] .vl`) : el.querySelector(w); if(!src) return;
  const a = src.getBoundingClientRect(), b = e.getBoundingClientRect(), k = sc(), z = a.height/b.height;
  e.animate([{transform:`translate(${(a.left+a.width/2-b.left-b.width/2)/k}px,${(a.top+a.height/2-b.top-b.height/2)/k}px) scale(${z})`},{transform:'none'}],
    {duration:800, delay:n*300, easing:'cubic-bezier(.4,0,.2,1)', fill:'backwards'}); }

/* ---- 上の 段 */
const it = t => t.replace(/X/g, '<i>X</i>').split(' ').map(q => `<span>${q}</span>`).join('');
const FM = (ex, s) => `<span class="fm mt"${s==null?'':` data-s="${s}"`}><i class="p">P</i>(<span class="c">${it(ex)}</span>)</span>`;
/* 式の 1行：o = {ex, s（式が 出る番）, bars（値を 読む 棒）, v（たす 番）, a（答えの 番）, ans, q（問：答えの 枠は はじめから・約）} */
const FR = o => { const one = o.bars.length === 1, at = one ? o.a : o.v, ab = o.q ? '約' : '';
  return `<div class="fr">${FM(o.ex, o.s)}${one ? '' : `<span class="sbr"></span><span class="eq" data-s="${at}">＝</span><span class="sum mt">${o.bars.map((k,i) => `${i?`<u data-s="${at}">＋</u>`:''}<span class="num" data-s="${at}" data-fly="${k}">${P10[k]}</span>`).join('')}</span><span class="sbr"></span>`}
  <span class="eq" data-s="${one ? (o.q ? o.s : o.a) : (o.q ? o.v : o.a)}">＝</span><span class="ans mt" data-s="${o.q ? (one ? o.s : o.v) : o.a}"><em>答え${ab ? '　約' : ''}</em><span class="num" data-s="${o.a}"${one ? ` data-fly="${o.bars[0]}"` : ''}>${o.ans}</span></span></div>`; };
const NAV = me => { let g = ''; return DECK.pages.map((p,i) => { if(p.cover) return ''; const c = p.q ? 'q' : p.lab ? 'l' : 'e', b = g && g !== c ? '<i></i>' : ''; g = c;
  return `${b}<button class="${c}${p===me?' me':''}" data-go="${i}">${p.tag}</button>`; }).join(''); };
const pageHtml = p => p.cover ? p.body : `<header class="hd"><b>${DECK.no}</b><h2>${DECK.part}</h2><div class="nav">${NAV(p)}</div></header>
  <div class="ttl${[...p.t.replace(/<[^>]+>/g,'')].length > 17 ? ' s' : ''}"><span class="tg">${p.tag}</span><span>${p.t}</span></div>
  ${p.body ? p.body : `<div class="rows">${p.rows}</div>` + chart('l', 1240, 532, 25, 30) + chart('v', 700, 770, 22, 36)}
  ${p.nodoor ? '' : `<div class="door"><span class="tg">${p.tag}</span>${p.pre ? `<div class="pre">${p.pre}</div>` : ''}<div class="qq">${p.big || p.t}</div>${p.dask ? ASK(p.dask, ' data-s="1"') : ''}${p.pic ? `<div class="pic" data-s="${p.picS || 0}">${p.pic}</div>` : ''}</div>`}<div class="aq"></div>`;
document.addEventListener('click', e => { const b = e.target.closest('.nav button'); if(!b) return; stopAuto(); si = +b.dataset.go; st = 0; render(); b.blur(); });

/* 発問：説明の 吹き出し（黒）・答えの 枠（赤）と ちがう 形＝黄色の 箱に 大きな「？」 */
const ASK = (a, at) => { const q = a.q || a; return `<div class="ask${a.side ? ' '+a.side : ''}"${at || ''}><i>？</i><p>${q}${a.a ? `<b>→ ${a.a}</b>` : ''}</p></div>`; };
function setAsk(el, a){ const g = el.querySelector('.aq'); if(!g) return; const q = a ? a.q || a : '', same = g.dataset.q === q; g.dataset.q = q; g.innerHTML = a ? ASK(a) : ''; if(a && !same && !still()) g.firstChild.classList.add('new'); }
/* 表紙（動かさない）。o = {no, t, sub, print}。コインの 山＝1回 投げる ごとに 1枚 積んだ 形 */
const COVER = o => `<div class="cv"><div class="ct"><div class="k">大学で使うデータ分析</div><div class="no">${o.no}</div><h1>${o.t}</h1><p>${o.sub}</p></div>
  <div class="pile">${[1,3,5,7,5,3,1].map(n => `<div>${'<s></s>'.repeat(n)}</div>`).join('')}</div><div class="cb"><b>${o.print}</b><span>${VER}</span></div></div>`;
/* ことば ⇔ 記号 の 対応：左の 列＝確率（赤）、右の 列＝どうなる（灰）。上下で 同じ 列に そろえる。
   back＝記号が 上（記号 → ことば）。s＝[X の 番, P の 番] か、back の とき ことばの 番 */
const TR = (k, o) => { const w = `<div class="r1${o.back ? ' sw' : ''}"><div class="cd e"${o.back ? ` data-s="${o.back}"` : ''}>${row(k)}<span>表が${k}枚になる</span></div><div class="cd p"${o.back ? ` data-s="${o.back}"` : ''}><span>確率</span></div></div>`,
    a = o.s ? [` data-s="${o.s[0]}"`, ` data-s="${o.s[1]}"`] : ['',''], f = c => o.s ? ` data-fly=".r1 .${c} > span"` : '',
    ar = o.back ? [` data-s="${o.back}"`, ` data-s="${o.back}"`] : a;
  const arrow = `<div class="ra"><span${ar[1]}>↓</span><span${ar[0]}>↓</span></div>`;
  const g = `<div class="r2 mt"><div class="p"><i${a[1]}${f('p')}>P</i></div><div class="e"><span${a[1]}>(</span><span class="x"${a[0]}${f('e')}><i>X</i><span>＝</span><span>${k}</span></span><span${a[1]}>)</span></div></div>`;
  const n = o.back ? '' : `<div class="rn"><span${a[1]}><b>P</b>robability（確率）の頭文字</span><span${a[0]}><i class="mt">X</i> は、表の枚数</span></div>`;
  return `<div class="tr">${o.back ? g + arrow + w : w + arrow + g + n}</div>`; };
/* 「表が4枚になる 確率」→ 2つに 分けて、確率を 前へ */
function swap(el, t, go){ const r = el.querySelector('.r1'), cs = [...r.children], A = go && t===2 && !still(), k = sc();
  const at = c => { const q = c.querySelector(':scope > span').getBoundingClientRect(); return [q.left+q.width/2, q.top]; };   // 箱ではなく 文字の 場所で 合わせる
  const f = cs.map(at); r.classList.toggle('sw', t>=2);
  if(A) cs.forEach((c,i) => { const n = at(c); c.animate([{transform:`translate(${(f[i][0]-n[0])/k}px,${(f[i][1]-n[1])/k}px)`},{transform:'none'}], {duration:1000, easing:'cubic-bezier(.5,0,.2,1)'}); }); }
