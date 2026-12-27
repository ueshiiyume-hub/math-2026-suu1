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
/* 確率分布の データ：x0＝いちばん 左の X、p＝確率、fr＝分数で 書く とき [分子, 分母]、lab＝横軸の 名前（noX＝X を 書かない）、
   ym＝縦の いちばん 上、pad＝左右の 余白（棒 何本分）、plank＝つり合いの 板（下に 支点）、mini＝棒の 上の 小さな コイン */
const choose = n => { let c = [1]; for(let i=1;i<=n;i++) c.push(c[i-1]*(n-i+1)/i); return c.map(x => x/2**n); };
const D10 = {x0:0, p:choose(10), lab:'表の枚数', mini:true}, D8 = {x0:0, p:choose(8), lab:'表の枚数', ym:.4}, D3 = {x0:0, p:choose(3), fr:[[1,8],[3,8],[3,8],[1,8]], lab:'表の枚数', ym:.6, pad:1.2},
  DI = {x0:1, p:Array(6).fill(1/6), fr:Array(6).fill([1,6]), lab:'サイコロの目', ym:.5, pad:.8}, DD = {x0:2, p:[1,2,3,4,5,6,5,4,3,2,1].map(x => x/36), lab:'2つの目の和', ym:.235};
const val = (d, k) => d.fr ? d.fr[k-d.x0].join('/') : d.p[k-d.x0].toFixed(3);
const chart = (cls, W, H, fv, fx, d = D10) => {
  const n = d.p.length, pad = d.pad || 0, ym = d.ym || YM, b = H - fx*(d.plank ? 4.7 : 2.75), w = W/(n+2*pad), h = i => d.p[i]/ym*(b-10), X = i => (i+pad)*w;
  const bw = Math.min(w*.68, 150), top = i => Math.max(2, Math.min(60, b-h(i)-9-fv*1.2-w*.4)), vl = i => { const x = X(i+.5), y = b-h(i)-9; if(!d.fr) return `<text class="vl" x="${x}" y="${y}" font-size="${fv}">${val(d,i+d.x0)}</text>`;
    const f = fv*1.15; return `<g class="vl" y="${y-f*1.2}"><text x="${x}" y="${y-f*1.15}" font-size="${f}">${d.fr[i][0]}</text><line x1="${x-f*.5}" x2="${x+f*.5}" y1="${y-f*.93}" y2="${y-f*.93}"/><text x="${x}" y="${y-f*.05}" font-size="${f}">${d.fr[i][1]}</text></g>`; };
  return `<svg class="ch ${cls}" viewBox="0 0 ${W} ${H}" data-w="${W}" data-b="${b}" data-f="${fv}" data-cw="${w}" data-x0="${d.x0}" data-pad="${pad}" data-n="${n}" data-fx="${fx}" role="img" aria-label="${d.lab}の確率分布"><g class="bal">
    ${d.plank ? `<rect class="plank" x="0" y="${b}" width="${W}" height="${fx*1.55}" rx="5"/>` : ''}
    ${d.p.map((_,i) => `<g data-k="${i+d.x0}"><rect class="col" x="${X(i)+3}" y="${top(i)}" width="${w-6}" height="${b+fx*1.5+4-top(i)}" rx="8"/>
      <rect class="br" x="${X(i+.5)-bw/2}" y="${b-h(i)}" width="${bw}" height="${h(i)}"/>
      ${vl(i)}
      <text class="xn" x="${X(i+.5)}" y="${b+fx*1.15}" font-size="${fx}">${i+d.x0}</text>${d.mini ? mini(i, X(i+.5), b-h(i)-9-fv*1.12, w*.077) : ''}</g>`).join('')}
    <line class="ax" x1="0" x2="${W}" y1="${b}" y2="${b}"/></g>${d.plank ? `<path class="ful" d="M0 0l${fx*.95} ${fx*1.55}h${-fx*1.9}z"/>` : ''}
    <text ${d.plank ? `class="src" x="${W-6}"` : `x="${W/2}"`} y="${H-8}" font-size="${fx*.78}">${d.lab}${d.noX ? '' : ` <tspan font-style="italic" font-family="Times New Roman,serif" font-size="${fx*.95}">X</tspan>`}</text>${d.plank || d.noX || d.nosrc ? '' : `<text class="src" x="${W-6}" y="${H-8}" font-size="${fx*.7}">高さ：計算した確率</text>`}<g class="mk"></g><g class="cg"></g></svg>`;
};
const charts = d => chart('l', 1240, 532, 25, 30, d) + chart('v', 700, 770, 22, 36, d);
const xAt = (v, k) => (k - v.dataset.x0 + .5 + +v.dataset.pad)*v.dataset.cw;
function call(svg, c){
  const g = svg.querySelector('.cg'), key = c ? c.join() : ''; if(g.dataset.c === key) return; g.dataset.c = key;
  if(!c){ g.innerHTML = ''; return; }
  const [k, t] = c, W = +svg.dataset.w, f = +svg.dataset.f*1.12, x = xAt(svg, k), i = k - svg.dataset.x0, n = +svg.dataset.n;
  const y = +svg.querySelector(`[data-k="${k}"] .vl`).getAttribute('y') - f*1.05, w = [...t].reduce((s,q) => s + (q.charCodeAt(0) < 256 ? .6 : 1), 0)*f + f*1.4, h = f*1.9;
  const cw = +svg.dataset.cw, r = 8, x1 = x-cw/2;
  /* 低い となりの 棒に かからない ように：左の 棒は 右はしを、右の 棒は 左はしを 列に そろえる */
  const l = Math.max(2, Math.min(W-w-2, i <= n*.3 ? x1+cw-3-w : i >= n*.63 ? x1+3 : x-w/2)), u = y-h-12;
  if(u < 2){   // 高い 棒で 上に 入らない：値の 右よこに 出す
    const x0 = x1+cw+14, cy0 = Math.max(h/2+2, y+f*.7);
    /* 右の 棒の 数（実験の 結果で 高さが 変わる）に かからない 高さまで 上げる。矢印の 先は もとの 高さの まま（箱から はみ出さない 所まで） */
    const low = Math.min(...[...svg.querySelectorAll('g[data-k]')].filter(q => +q.dataset.k > k && xAt(svg, +q.dataset.k)-cw/2 < x0+w && q.querySelector('.vl').textContent).map(q => +q.querySelector('.vl').getAttribute('y') - f*1.2));
    const v = Math.max(2, Math.min(cy0-h/2, low-h)), cy = Math.min(cy0, v+h-r-12);
    g.innerHTML = `<g class="call"><path d="M${x0+r} ${v}h${w-2*r}q${r} 0 ${r} ${r}v${h-2*r}q0 ${r} ${-r} ${r}h${-(w-2*r)}q${-r} 0 ${-r} ${-r}V${cy+10}L${x0-14} ${cy}L${x0} ${cy-10}V${v+r}q0 ${-r} ${r} ${-r}z"/><text x="${x0+w/2}" y="${v+h*.68}" font-size="${f}">${t}</text></g>`;
    return;
  }
  g.innerHTML = `<g class="call"><path d="M${l+r} ${u}h${w-2*r}q${r} 0 ${r} ${r}v${h-2*r}q0 ${r} ${-r} ${r}H${x+11}L${x} ${y}L${x-11} ${y-12}H${l+r}q${-r} 0 ${-r} ${-r}v${-(h-2*r)}q0 ${-r} ${r} ${-r}z"/><text x="${l+w/2}" y="${u+h*.68}" font-size="${f}">${t}</text></g>`;
}
/* 平均の 線と σ の 矢印：{m, ml ことば, sd, r 右だけ, sl 矢印の ことば, ll, hl 左右の はしの ことば} */
const MI = t => t.replace(/[mσX]/g, q => q==='σ' ? '<tspan class="mt">σ</tspan>' : `<tspan class="mt" font-style="italic">${q}</tspan>`);
function mark(svg, o){
  const g = svg.querySelector('.mk'), key = o ? JSON.stringify(o) : ''; if(!g || g.dataset.c === key) return; const old = g.dataset.c; g.dataset.c = key; if(!o){ g.innerHTML = ''; return; }
  const b = +svg.dataset.b, f = +svg.dataset.f*1.15, X = k => xAt(svg, k), y1 = f*1.35, ya = f*2.05, tx = (x,y,t,c='') => `<text class="${c}" x="${x}" y="${y}" font-size="${f}">${MI(t)}</text>`;
  const vm = svg.querySelector(`[data-k="${o.m}"] .vl`), y2 = vm && vm.textContent ? vm.getAttribute('y')-f*.95 : b;   // 棒の 上の 数には かけない
  let h = `<line class="ml" x1="${X(o.m)}" x2="${X(o.m)}" y1="${y1}" y2="${y2}"/>${tx(X(o.m), f, o.ml || 'm')}`;
  if(o.sd) for(const d of o.r ? [1] : [1,-1]){ const x = X(o.m+d*o.sd), q = d*13; h += `<line class="sl" x1="${x}" x2="${x}" y1="${y1}" y2="${b}"/>${tx(x, f, d>0 ? o.hl || '' : o.ll || '')}
    <path class="ar" d="M${X(o.m)+d*3} ${ya}H${x-q}M${x-q*1.3} ${ya-9}L${x-d*2} ${ya}L${x-q*1.3} ${ya+9}"/>${o.sl===undefined || d>0 && o.sl ? o.sl && x-X(o.m) < f*7 ? tx(x+f*4, ya+f*.35, o.sl) : tx((X(o.m)+x)/2, ya+f*1.05, o.sl || 'σ', 'sg') : ''}`; }
  g.innerHTML = h;
}
/* つり合い：f＝支点の 場所、tilt＝かたむき（度。右が 重い＝正） */
function balance(svg, o){ const u = svg.querySelector('.ful'); if(!u) return; const G = svg.querySelector('.bal'); u.style.opacity = o ? 1 : 0; const x = o ? xAt(svg, o.f) : svg.dataset.w/2, y = +svg.dataset.b + svg.dataset.fx*1.55;
  if(o) u.style.transform = `translate(${x}px,${y}px)`; G.style.transform = `translate(${x}px,${y}px) rotate(${o && o.tilt || 0}deg) translate(${-x}px,${-y}px)`; }
/* 番ごとの 絵。data-s＝その番から 見える（場所は はじめから ある ので、ほかの ものは 動かない） */
let LAST = [-1,-1];
/* 番の はんい：'2-4,6'・'3-'（3番から 後）。data-on＝見える、data-hl＝色、data-off＝うすく */
const inR = (s, t) => s.split(',').some(q => { const [a,b] = q.split('-'); return a !== '' && t >= +a && t <= (b === undefined ? +a : b === '' ? 1e9 : +b); });
function drawStep(el, p, t){
  const s = p.steps[t], i = DECK.pages.indexOf(p), fwd = LAST[0]===i && t===LAST[1]+1, came = LAST[0]!==i; LAST = [i,t];
  el.dataset.t = t; el.dataset.h = s.h || ''; halt(el); if(p.run) p.run(el, t, fwd); link(el); fitCond(el);
  el.querySelectorAll('[data-s]').forEach(e => { const on = +e.dataset.s <= t, was = e.classList.contains('show'); e.classList.toggle('show', on); e.classList.toggle('fd', on && !was && fwd && !e.dataset.fly); });
  for(const [a,c] of [['on','show'],['hl','hl'],['off','offd']]) el.querySelectorAll(`[data-${a}]`).forEach(e => e.classList.toggle(c, inR(e.dataset[a], t)));
  el.querySelectorAll('[data-dim]').forEach(e => e.classList.toggle('dim', +e.dataset.dim <= t));
  setKW(el, t, fwd, came);
  const door = el.querySelector('.door'); const dn = p.doorN || 0; if(door){ door.classList.toggle('on', t<=dn); el.classList.toggle('dr', t<=dn); }
  setAsk(el, s.late && fwd && !still() ? null : s.ask);
  if(t===dn+1 && fwd && door) grow(el.querySelector('.ttl'));
  el.querySelectorAll('svg.ch[data-cw]').forEach(v => {
    v.querySelectorAll('g[data-k]').forEach(g => {
      const k = +g.dataset.k, n = (s.lit||[]).indexOf(k), was = g.classList.contains('lit');
      g.querySelectorAll('rect,text').forEach(q => q.style.transitionDelay = n > 0 && !was ? n*.35+'s' : '0s');
      g.classList.toggle('lit', n >= 0); g.classList.toggle('off', (s.off||[]).includes(k));
    });
    v.classList.toggle('nc', !!s.call || !!p.run || !!s.mk); call(v, s.call); mark(v, s.mk); balance(v, s.bal); v.classList.toggle('nb', !!s.nb);
  });
  if(fwd) el.querySelectorAll(`[data-fly][data-s="${t}"]`).forEach((e,n) => fly(el, e, n));
}
/* .on は 扉 だけ 外す（サイコロの 目・上の ボタンの .on は はじめから 付いて いる もの なので 残す） */
function clearStep(el){ halt(el); el.querySelectorAll('.kw').forEach(e => { e.kwv = false; e.classList.remove('op'); }); el.querySelectorAll('g[data-k] rect,g[data-k] text').forEach(q => q.style.transitionDelay = '0s'); delete el.dataset.t; el.querySelectorAll('.lit,.off,.show,.door.on').forEach(g => g.classList.remove('lit','off','show','on')); el.querySelectorAll('.cg,.mk').forEach(g => { g.innerHTML = ''; g.dataset.c = ''; }); }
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
const FR = o => { const D = o.d || D10, one = o.bars.length === 1, at = one ? o.a : o.v, ab = o.q ? '約' : '';
  return `<div class="fr">${FM(o.ex, o.s)}${one ? '' : `<span class="sbr"></span><span class="eq" data-s="${at}">＝</span><span class="sum mt">${o.bars.map((k,i) => `${i?`<u data-s="${at}">＋</u>`:''}<span class="num" data-s="${at}" data-fly="${k}">${val(D,k)}</span>`).join('')}</span><span class="sbr"></span>`}
  <span class="eq" data-s="${one ? (o.q ? o.s : o.a) : (o.q ? o.v : o.a)}">＝</span><span class="ans mt" data-s="${o.q ? (one ? o.s : o.v) : o.a}"><em>答え${ab ? '　約' : ''}</em><span class="num" data-s="${o.a}"${one ? ` data-fly="${o.bars[0]}"` : ''}>${o.ans}</span></span></div>`; };
const BTN = (p, me, t) => `<button class="${p.q ? 'q' : p.lab ? 'l' : 'e'}${p===me ? ' me' : ''}" data-go="${DECK.pages.indexOf(p)}">${t || p.nv || p.tag}</button>`;
/* 上の ボタン：ふつうは その 部の ページ。問題演習では 問 A・B・C… の 一覧＋いまの 問の 小問 */
const NAV = me => { if(me.sec.prac) return me.sec.prac.map(g => `<span class="g${g===me.sec.g ? ' on' : ''}">${BTN(g.solo ? g.all[0] : g.intro, me, g.q.slice(-1))}${g===me.sec.g && g.all.length > 1 ? g.all.map(p => BTN(p, me)).join('') : ''}</span>`).join('');
  let g = ''; return DECK.pages.map(p => { if(p.cover || p.sec !== me.sec) return ''; const c = p.q ? 'q' : p.lab ? 'l' : 'e', b = g && g !== c ? '<i></i>' : ''; g = c; return b + BTN(p, me); }).join(''); };
/* スマホの 扉：いちばん 長い 行が 1行に 入る 大きさ */
const doorFz = h => Math.min(58, Math.floor(680/Math.max(...h.split(/<br>/).map(l => [...l.replace(/<[^>]+>/g,'').replace(/ /g,'')].reduce((s,c) => s + (c.charCodeAt(0) < 256 ? .62 : 1), .6)))));
/* 場面・条件：扉の あとも 題の 右（スマホは 題の 下）に 小さく 出した まま に する。cd（問は かならず 書く）が なければ pre */
const condOf = p => p.cd ?? (p.q ? '' : p.pre || '');
const pageHtml = p => p.cover ? (p.body.call ? p.body() : p.body) : `<header class="hd${p.sec.prac ? ' prac' : ''}"><b>${p.sec.no}</b><h2>${p.sec.t}</h2><div class="nav${!p.sec.prac && DECK.pages.filter(q => q.sec === p.sec).length > 11 ? ' many' : ''}">${NAV(p)}</div></header>
  <div class="ttl${[...p.t.replace(/<[^>]+>/g,'')].length > 17 ? ' s' : ''}"><span class="tg">${p.tag}</span><span>${p.t}</span></div>${condOf(p) ? `<div class="cond"><span>${condOf(p).replace(/<br>/g,'　')}</span></div>` : ''}
  ${p.body ? (p.body.call ? p.body() : p.body) : `${p.tbl ? TBL(p.d) : ''}<div class="rows">${p.rows}</div>` + charts(p.d)}
  ${p.nodoor ? '' : `<div class="door"><span class="tg">${p.q ? 'プリント ' : ''}${p.tag}</span>${p.pre || (p.q && p.cd) ? `<div class="pre">${[...(p.pre || '').split('　').filter(q => q).map(q => `<span>${q}</span>`), ...(p.q && p.cd ? [`${p.pre ? '<br>' : ''}<span>${p.cd}</span>`] : [])].join('　')}</div>` : ''}<div class="qq" style="--fz:${doorFz(p.big || p.t)}px">${p.big || p.t}</div>${p.dask ? ASK(p.dask, ' data-s="1"') : ''}${p.pic ? `<div class="pic" data-s="${p.picS || 0}">${p.pic}</div>` : ''}</div>`}<div class="aq"></div>`;
document.addEventListener('click', e => { const b = e.target.closest('button[data-go]'); if(!b) return; stopAuto(); si = +b.dataset.go; st = 0; render(); b.blur(); });

/* 発問：説明の 吹き出し（黒）・答えの 枠（赤）と ちがう 形＝黄色の 箱に 大きな「？」 */
const ASK = (a, at) => { const q = a.q || a; return `<div class="ask${a.side ? ' '+a.side : ''}"${at || ''}><i>？</i><p>${q}${a.a ? `<b>→ ${a.a}</b>` : ''}</p></div>`; };
function setAsk(el, a){ const g = el.querySelector('.aq'); if(!g) return; const q = a ? a.q || a : '', same = g.dataset.q === q; g.dataset.q = q; g.innerHTML = a ? ASK(a) : ''; if(a && !same && !still()) g.firstChild.classList.add('new'); }
/* 表紙（動かさない）。o = {no, t, sub, print}。コインの 山＝1回 投げる ごとに 1枚 積んだ 形 */
const COVER = o => `<div class="cv"><div class="ct"><div class="k">大学で使うデータ分析</div><div class="no">${o.no}</div><h1>${o.t}</h1><p>${o.sub}</p></div>
  ${o.art ? `<div class="pile art">${o.art}</div>` : `<div class="pile">${[1,3,5,7,5,3,1].map(n => `<div>${'<s></s>'.repeat(n)}</div>`).join('')}</div>`}<div class="cb"><b>${o.print}</b><span>${VER}</span></div></div>`;
/* ことば ⇔ 記号 の 対応：左の 列＝確率（赤）、右の 列＝どうなる（灰）。上下で 同じ 列に そろえる。
   back＝記号が 上（記号 → ことば）。s＝[X の 番, P の 番] か、back の とき ことばの 番 */
const TR = (k, o) => { const w = `<div class="r1${o.back ? ' sw' : ''}"><div class="cd e"${o.back ? ` data-s="${o.back}"` : ''}>${row(k)}<span>表が${k}枚になる</span></div><div class="cd p"${o.back ? ` data-s="${o.back}"` : ''}><span>確率</span></div></div>`,
    a = o.s ? [` data-s="${o.s[0]}"`, ` data-s="${o.s[1]}"`] : ['',''], f = c => o.s ? ` data-fly=".r1 .${c} > span"` : '',
    ar = o.back ? [` data-s="${o.back}"`, ` data-s="${o.back}"`] : a;
  const arrow = ARW(ar[1], ar[0]);
  const g = `<div class="r2 mt"><div class="p"><i${a[1]}${f('p')}>P</i></div><div class="e"><span${a[1]}>(</span><span class="x"${a[0]}${f('e')}><i>X</i><span>＝</span><span>${k}</span></span><span${a[1]}>)</span></div></div>`;
  const n = o.back ? '' : `<div class="rn"><span${a[1]}><b>P</b>robability（確率）の頭文字</span><span${a[0]}><i class="mt">X</i> は、表の枚数</span></div>`;
  return `<div class="tr">${o.back ? g + arrow + w : w + arrow + g + n}</div>`; };
/* 一般の 対応：o = {w ことば, W 赤い ことば（確率・平均・標準偏差）, y 赤い 記号, x かっこの 中, s:[かっこの 番, 赤の 番], sw（はじめから 2つに 分けて おく）, back, no 頭文字の 説明, nx}
   記号は 1つの 式に 見える ように 字を つめ、上の ことばとは 矢印（ARW・link）で 結ぶ */
const TX = o => { const at = n => ` data-s="${n}"`, S = o.s || [0,0], fy = c => ` data-fly=".r1 .${c} > span"`, bk = o.back ? at(o.back) : '', q = o.back ? ['',''] : [at(S[0])+fy('e'), at(S[1])+fy('p')], b0 = o.back ? '' : at(S[1]);
  const n0 = [...o.w.replace(/<[^>]+>/g,'')].reduce((s,c) => s + (c.charCodeAt(0) < 256 ? .55 : 1), 0).toFixed(1);
  const w = `<div class="r1${o.sw || o.back ? ' sw' : ''}"><div class="cd e"${bk}><span>${o.w}</span></div><div class="cd p${o.W.length>3 ? ' lw' : ''}"${bk}><span>${o.W}</span></div></div>`;
  const g = `<div class="r2 mt"><div class="p"><i${q[1]}${o.y==='σ' ? ' style="font-style:normal"' : ''}>${o.y}</i></div><div class="e"><span${b0}>(</span><span class="x"${q[0]}>${it(o.x)}</span><span${b0}>)</span></div></div>`;
  const ar = ARW(o.back ? bk : at(S[1]), o.back ? bk : at(S[0])), n = o.no ? `<div class="rn"><span${b0}>${o.no}</span>${o.nx ? `<span${at(S[0])}>${o.nx}</span>` : ''}</div>` : '';
  return `<div class="tr tx" style="--n:${n0}">${o.back ? g + ar + w : w + ar + g + n}</div>`; };
/* 場面の 文が 題に かかる ときは、のこりの 幅で 2行に する（横長の 画面だけ） */
function fitCond(el){ const c = el.querySelector('.cond'), t = el.querySelector('.ttl span:last-child'); if(!c || !t || c.dataset.f || document.body.classList.contains('portrait')) return; c.dataset.f = 1; const k = sc(), S = stage.getBoundingClientRect().left, r = t.getBoundingClientRect().right; if(c.getBoundingClientRect().left < r+14*k){ c.style.left = (r-S)/k+22+'px'; c.classList.add('two'); } }
/* 上の 段と 下の 段の、同じ 色の ものどうしを 矢印で 結ぶ（場所は 出る たびに はかる） */
const ARW = (p, e) => `<div class="ra"><svg><path data-c="p"${p}/><path data-c="e"${e}/></svg></div>`;
function link(el){ const ra = el.querySelector('.ra'); if(!ra) return; const k = sc(), R = ra.getBoundingClientRect(), c = q => { const r = el.querySelector(q).getBoundingClientRect(); return (r.left+r.width/2-R.left)/k; }, up = ra.previousElementSibling.classList.contains('r1');
  ra.querySelectorAll('path').forEach(p => { const w = c('.r1 .'+p.dataset.c), s = c('.r2 .'+p.dataset.c), [a,b] = up ? [w,s] : [s,w], H = R.height/k, y0 = 8, y1 = H-6, L = Math.hypot(b-a, y1-y0), u = (b-a)/L, v = (y1-y0)/L, h = 15;
    p.setAttribute('d', `M${a} ${y0}L${b} ${y1}M${b-h*u-h*.6*v} ${y1-h*v+h*.6*u}L${b} ${y1}L${b-h*u+h*.6*v} ${y1-h*v-h*.6*u}`); }); }
/* 1つの 値に 名前が 2つ：E(X) と m */
const TWO = o => `<div class="two2"><div class="vv0" data-s="1"><small>${o.cap}</small><b class="mt">${o.v}</b></div>
  <svg viewBox="0 0 700 90"><path data-s="2" d="M150 84L292 12M274 12L292 12L283 27"/><path data-s="3" d="M550 84L408 12M426 12L408 12L417 27"/></svg>
  <div class="nn"><div data-s="2"><b class="mt">${o.a}</b><small>${o.an}</small></div><div data-s="3"><b class="mt">${o.b}</b><small>${o.bn}</small></div></div><div class="eq2" data-s="4">${o.end}</div></div>`;
/* 式の 1行を 自由に：RW(部品…)。TK＝文字、AN＝答えの 枠（box＝枠の 番、s＝答えの 番）、BR＝スマホで 改行 */
/* 大事な ことばの 穴うめ（プリントの 書きこみの 欄と 同じ ことば）：KW('正規分布')。出た ときは 空の 枠、次の → か 枠を 押すと ことばが 出る（番号は ふえない）。戻った とき・?final では はじめから 出す。図（svg）の 中は KWT(TXT と 同じ) */
const KW = w => `<b class="kw">${w}</b>`;
const KWT = (x, y, t, f, c='', a='middle') => { const w = [...t].length*f, x0 = a === 'middle' ? x-w/2 : a === 'end' ? x-w : x; return `<g class="kw"><rect x="${x0-f*.3}" y="${y-f*1.02}" width="${w+f*.6}" height="${f*1.36}" rx="6"/>${TXT(x, y, t, f, c, a)}</g>`; };
const kwVis = e => getComputedStyle(e).visibility === 'visible';
function setKW(el, t, fwd, came){ el.querySelectorAll('.kw').forEach(e => { const v = kwVis(e), was = e.kwv; e.kwv = v; if(!v) e.classList.remove('op'); else if(still() || (was ? !fwd : !(fwd || came && !t))) e.classList.add('op'); }); }
const openKW = el => { const k = [...el.querySelectorAll('.kw:not(.op)')].filter(kwVis); k.forEach(e => e.classList.add('op')); return k.length > 0; };
document.addEventListener('click', e => { if(!e.target.closest('.kw:not(.op)')) return; e.stopPropagation(); stopAuto(); openKW(e.target.closest('.slide')); }, true);
const RW = (...a) => `<div class="fr">${a.join('')}</div>`, BR = '<span class="sbr"></span>', at_ = s => s == null ? '' : ` data-s="${s}"`;
const TK = (h, s, c='mt') => `<span class="tk ${c}"${at_(s)}>${h}</span>`, AN = (v, s, box, lab='答え', c='') => `<span class="ans mt ${c}"${at_(box ?? s)}><em>${lab}</em><span class="num" data-s="${s}">${v}</span></span>`;
const ms = q => `<i>m</i> ${q} σ`;
const RG = (m, sd, lo, hi, a, b, bx) => RW(TK(`${ms('−')} ＝ ${m} − ${sd} ＝`, a), AN(lo, b, bx ?? a, '答え', 'sm'), BR, TK(`<u></u>${ms('＋')} ＝ ${m} ＋ ${sd} ＝`, a), AN(hi, b, bx ?? a, '答え', 'sm'));
/* 部の はじまり（動かさない）と、部ごとの まとめ */
const SECP = (no, t, sub) => ({tag:no, name:t, cover:true, head:true, body:`<div class="cv sc"><div class="ct"><div class="no">${no}</div><h1>${t}</h1><p>${sub}</p></div></div>`, steps:[{memo:'ここからプリントの '+no+'。'}]});
const SEC = (no, t, sub, pages, first) => { const s = {no, t}; return [...(first || []), ...(sub ? [SECP(no, t, sub)] : []), ...names_(pages)].map(p => (p.sec = s, p)); };
/* 名前：番号が つくのは プリントに ある もの だけ。実験1 → 実験、問は プリントの 番号（例題6 ⑴①・問③-1A ⑴） */
const names_ = pages => { let last = ''; return pages.map(p => { const m = p.q && (p.pre || '').match(/^プリント No\.\d+　(例題\d+|問[①-⑳]-\d[A-Z]) ?([⑴-⒇]*) ?([①-⑳]?)(.*)$/);
  if(m){ p.pre = m[4].trim(); p.tag = `${m[1]} ${m[2]}${m[3]}`; const k = m[3] ? m[1]+m[2] : m[1]; p.nv = p.nv && / /.test(p.nv) ? p.nv : m[1][0] === '問' || k === last ? m[3] || m[2] || '問' : p.tag; last = k; }
  else p.tag = p.tag.replace(/^(実験|説明)\d$/, '$1'); return p; }); };
const PTB = R => `<table class="ptb">${R.map((r,i) => `<tr>${r.map((c,j) => i && j ? `<td>${c}</td>` : `<th>${c}</th>`).join('')}</tr>`).join('')}</table>`;
/* 問題演習：PRAC([{no:'No.16', q:'③-1A', t:'題', st:'問題文', tb:表など, lab:[問題文の あとに 見せる 実験], pages:[小問]}, …])
   li:[[番, 小問の 文, pages の 何番目か]]＝1ページに 小問が いくつか ある ときの 一覧
   solo:true＝問題文の ページを 省く（小問が 1画面に 収まる とき。n＝見出しに 出す 問の 数）
   見出し（問の 一覧）→ 問ごとに「問題文と 小問の 一覧」→ 実験 → 小問。小問の li＝一覧に 出す 文（なければ big。前の 問の 答えが 入って いる ときは かならず 書く） */
const PRAC = G => { G.forEach(g => { g.all = names_([...(g.lab || []), ...g.pages]); const flat = h => h.replace(/<br>/g,'').replace(/○・×・△？$/,'');
    g.intro = {tag:'問'+g.q, name:g.t, q:true, head:true, nodoor:true, cd:'', t:g.t, body:() => `<div class="pst">${g.st}</div>${g.tb || ''}<div class="pls${g.li ? ' exl n'+g.li.length : ''}">${(g.li ? g.li.map(([k,q,i]) => [k,q,g.pages[i]]) : g.pages.map(p => [p.nv, flat(p.li || p.big || p.t), p])).map(([k,q,p]) => `<button data-go="${DECK.pages.indexOf(p)}"><b>${k}</b><span>${q}</span></button>`).join('')}</div>`, steps:[{memo:'問題文を読む。下は小問の一覧で、押すとその問に進む。'}]};
    [g.intro, ...g.all].forEach(p => p.sec = {no:g.no, t:'問題演習', prac:G, g}); });
  const top = {tag:'問題演習', name:'ここから問題演習', cover:true, head:true, sec:{}, body:() => `<div class="cv pr"><div class="ct"><h1>問題演習</h1><p>ここからは、<br>プリントの問を解く</p></div><div class="prl">${G.map(g => `<button data-go="${DECK.pages.indexOf(g.solo ? g.all[0] : g.intro)}"><b>問${g.q}</b><span>${g.t}</span><em>${g.no}　${g.n || g.pages.length}問</em></button>`).join('')}</div></div>`, steps:[{memo:'ここから問題演習。押すと、その問に進む。'}]};
  return [top, ...G.flatMap(g => g.solo ? g.all : [g.intro, ...g.all])]; };
/* 「表が4枚になる 確率」→ 2つに 分けて、確率を 前へ */
function swap(el, t, go){ const r = el.querySelector('.r1'), cs = [...r.children], A = go && t===2 && !still(), k = sc();
  const at = c => { const q = c.querySelector(':scope > span').getBoundingClientRect(); return [q.left+q.width/2, q.top]; };   // 箱ではなく 文字の 場所で 合わせる
  const f = cs.map(at); r.classList.toggle('sw', t>=2);
  if(A) cs.forEach((c,i) => { const n = at(c); c.animate([{transform:`translate(${(f[i][0]-n[0])/k}px,${(f[i][1]-n[1])/k}px)`},{transform:'none'}], {duration:1000, easing:'cubic-bezier(.5,0,.2,1)'}); }); }
