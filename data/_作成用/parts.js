/* ====== データ分析の 部品 ======
   ページ＝{name, steps:[{top, lit, off, call, memo}, …]}（→ で 1番ずつ）
   top＝上の 式・ことば（前の 番と 同じなら 動かない）／lit＝色を つける 棒（左から 順に つく）／off＝点線で かこむ 棒（入らない）
   call＝[棒, ことば]：棒の 上の 吹き出し（1回に 1つ・20字まで）／memo＝先生用メモ（N で 出る） */
const N10 = [1,10,45,120,210,252,210,120,45,10,1], P10 = N10.map(n => (n/1024).toFixed(3));
const YM = 0.29;
const chart = (cls, W, H, fv, fx) => {
  const b = H - fx*2.75, w = W/11, h = k => N10[k]/1024/YM*(b-10);
  return `<svg class="ch ${cls}" viewBox="0 0 ${W} ${H}" data-w="${W}" data-b="${b}" data-f="${fv}" role="img" aria-label="コイン10枚の表の枚数の確率分布">
    ${N10.map((_,k) => `<g data-k="${k}"><rect class="col" x="${k*w+3}" y="4" width="${w-6}" height="${b+fx*1.5}" rx="8"/>
      <rect class="br" x="${k*w+w*.16}" y="${b-h(k)}" width="${w*.68}" height="${h(k)}"/>
      <text class="vl" x="${(k+.5)*w}" y="${b-h(k)-9}" font-size="${fv}">${P10[k]}</text>
      <text class="xn" x="${(k+.5)*w}" y="${b+fx*1.15}" font-size="${fx}">${k}</text></g>`).join('')}
    <line class="ax" x1="0" x2="${W}" y1="${b}" y2="${b}"/>
    <text x="${W/2}" y="${H-8}" font-size="${fx*.78}">表の枚数 <tspan font-style="italic" font-family="Times New Roman,serif" font-size="${fx*.95}">X</tspan></text><g class="cg"></g></svg>`;
};
const pageHtml = p => `<header class="hd"><b>${DECK.no}</b><h2>${p.name}</h2><span>${p.no||''}</span></header><div class="top"></div>`
  + chart('l', 1240, 512, 25, 30) + chart('v', 700, 790, 22, 36);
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
function drawStep(el, p, t){
  const s = p.steps[t], top = el.querySelector('.top');
  if(top._h !== s.top){ top._h = s.top; top.innerHTML = s.top; top.classList.remove('in'); void top.offsetWidth; top.classList.add('in'); }
  el.dataset.t = t;
  el.querySelectorAll('svg.ch').forEach(v => {
    v.querySelectorAll('g[data-k]').forEach(g => {
      const k = +g.dataset.k, i = (s.lit||[]).indexOf(k), was = g.classList.contains('lit');
      g.querySelectorAll('rect,text').forEach(q => q.style.transitionDelay = i > 0 && !was ? i*.35+'s' : '0s');
      g.classList.toggle('lit', i >= 0); g.classList.toggle('off', (s.off||[]).includes(k));
    });
    call(v, s.call);
  });
}
function clearStep(el){ delete el.dataset.t; el.querySelectorAll('.lit,.off').forEach(g => g.classList.remove('lit','off')); el.querySelectorAll('.cg').forEach(g => { g.innerHTML = ''; g.dataset.c = ''; }); el.querySelector('.top')._h = null; }
/* 式：PX('X ≧ 8')＝P は えんじ・かっこの 中は 灰色の 面。X は 斜体 */
const it = t => t.replace(/X/g, '<i>X</i>');
const PX = t => `<i class="p">P</i>(<span class="c">${it(t)}</span>)`;
