/* ====== コインを 投げる 実験（動く 図） ======
   結果は 毎回 ほんとうに 乱数。もとの 絵（投げ終わった 形）を 先に かいて、動きは その 上に 重ねる
   ＝ 動いて いる 途中で 次へ 進んでも、投げ終わった 形に なる。RUN が 変わったら 前の 動きは やめる */
let RUN = 0;
const halt = el => { RUN++; el.querySelectorAll('.cn,.cn *,.cap,.chip,.blk').forEach(e => e.getAnimations().forEach(a => a.cancel())); };
const wait = ms => new Promise(r => setTimeout(r, ms));
const flip10 = () => Array.from({length:10}, () => Math.random() < .5), heads = a => a.filter(x => x).length;
const COIN = `<div class="cn"><div class="jp"><div class="fl"><i class="fc">表</i><i class="fc u">裏</i></div></div><b class="n"></b></div>`;
/* 表 k枚の コインの 列（動かない 絵。扉・説明で 使う） */
const row = (k, lab) => `<div class="coins">${lab ? `<em>${k}枚</em>` : ''}${Array.from({length:10}, (_,i) => `<s class="${i<k?'h':''}" style="--i:${i}">${i<k?'表':'裏'}</s>`).join('')}</div>`;
const rows = ks => `<div class="cset${ks.length > 1 ? ' m' : ''}">${ks.map(k => row(k, ks.length > 1)).join('')}</div>`;

/* 10枚を arr の 結果に する。anim＝{up 高さ, d 時間, hold 落ちてから 並べかえるまで} */
function setCoins(box, arr, anim){
  const cs = [...box.querySelectorAll('.cn')].slice(0, arr.length), k = sc();
  cs.forEach(c => { c.style.order = 0; c.querySelector('.n').textContent = ''; });
  const from = anim && cs.map(c => { const r = c.getBoundingClientRect(); return [r.left, r.top]; });
  let n = 0;
  cs.forEach((c,i) => { c.classList.toggle('t', !arr[i]); if(arr.length > 1){ c.style.order = arr[i] ? 1 : 2; if(arr[i]) c.querySelector('.n').textContent = ++n; } });
  if(!anim) return;
  const {up, d, hold} = anim, g = Math.min(500, d*.6);
  cs.forEach((c,i) => {
    const r = c.getBoundingClientRect(), off = `translate(${(from[i][0]-r.left)/k}px,${(from[i][1]-r.top)/k}px)`, dl = d*.12*Math.random(), dd = d*.88, sp = d > 500 ? 3 + (Math.random()*2|0) : 1;
    if(arr.length > 1) c.animate([{transform:off, offset:0},{transform:off, offset:(d+hold)/(d+hold+g), easing:'ease-in-out'},{transform:'none'}], d+hold+g);
    const a = 360*Math.random() - 180, sx = (Math.random()-.5)*26, sy = (Math.random()-.5)*34, at = (x,y,q) => `translate(${x}px,${y}px) rotate(${q}deg)`, land = arr.length > 1 ? at(sx,sy,a*.12) : 'none', L = d+hold+g;
    c.querySelector('.jp').animate([{transform:'none', offset:0, easing:'cubic-bezier(.2,.7,.5,1)'},{transform:at(sx/2,-up*(.8+.2*Math.random()),0)+' scale(1.12)', offset:(dl+dd*.48)/L, easing:'cubic-bezier(.5,0,.8,.4)'},
      {transform:land, offset:(dl+dd)/L},{transform:land, offset:(d+hold)/L},{transform:'none', offset:1}], L);
    c.querySelector('.fl').animate([{transform:'rotateX(0deg)'},{transform:`rotateX(${360*sp + (arr[i]?0:180)}deg)`}], {duration:dl+dd, easing:'cubic-bezier(.2,.4,.6,1)'});
    const nn = +c.querySelector('.n').textContent; if(nn && d > 500) c.querySelector('.n').animate([{opacity:0},{opacity:1}], {duration:150, delay:L+nn*160, fill:'backwards'});
  });
  return d + hold + g;
}
/* 扉と 同じ 簡単な 動き：表を 左に そろえた まま、左から 順に くるっと 出る（gap＝1枚ごとの ずれ） */
function turnRow(box, k, ms, gap){ setCoins(box, Array.from({length:10}, (_,i) => i<k));
  box.querySelectorAll('.cn').forEach((c,i) => { const o = {duration:ms, delay:i*gap, fill:'backwards', easing:'ease-out'}, z = i<k ? 0 : 180;
    c.querySelector('.fl').animate([{transform:`rotateX(${z+360}deg)`},{transform:`rotateX(${z}deg)`}], o);
    if(gap) c.querySelector('.jp').animate([{transform:'translateY(-40px)', opacity:0},{transform:'none', opacity:1}], o); }); }
const later = (e, ms) => e.animate([{opacity:0},{opacity:0, offset:.99},{opacity:1}], ms);

/* ---- 実験1：1枚 → 10枚。投げる たびに 結果が 変わる */
const LAB1 = {one:true, rs:[]};
const lab1Html = `<div class="lab"><div class="tbl">${COIN.repeat(10)}</div><div class="cap"></div><div class="hist"></div><button class="again">↻ もう一度 投げる</button></div>`;
function lab1(el, t, go){
  const box = el.querySelector('.tbl'), cap = el.querySelector('.cap'), hist = el.querySelector('.hist'), A = go && !still(), one = t < 2;
  box.classList.toggle('one', one); el.querySelector('.again').style.visibility = t===1 || t>=3 ? '' : 'hidden';
  hist.innerHTML = '';
  if(t===0){ setCoins(box, [true]); cap.innerHTML = 'コインを1枚、投げる'; return; }
  if(t===1){ if(go) LAB1.one = Math.random() < .5; const ms = setCoins(box, [LAB1.one], A && {up:150, d:1400, hold:0});
    cap.innerHTML = LAB1.one ? '<b>表</b>が出た' : '裏が出た'; if(A) later(cap, 1450); return; }
  if(t===2){ LAB1.rs = []; setCoins(box, Array(10).fill(true)); box.querySelectorAll('.n').forEach(n => n.textContent = ''); cap.innerHTML = '今度は<b>10枚</b>を、<br class="pb">いっぺんに投げる';
    if(A) box.querySelectorAll('.cn').forEach((c,i) => c.animate([{opacity:0, transform:'scale(.5)'},{opacity:1, transform:'none'}], {duration:250, delay:i*60, fill:'backwards'})); return; }
  if(go) LAB1.rs.push(flip10()); else { LAB1.rs.length = Math.min(LAB1.rs.length, t-2); while(LAB1.rs.length < t-2) LAB1.rs.push(flip10()); }
  const R = LAB1.rs, a = R[R.length-1], h = heads(a), ms = setCoins(box, a, A && {up:150, d:1500, hold:600});
  cap.innerHTML = `表は <b>${h}枚</b>` + (t>=5 ? '<small>投げるたびに、結果は変わる</small>' : '');
  hist.innerHTML = R.map((r,i) => `<span class="chip${i===R.length-1?' now':''}">${i+1}回目<b>${heads(r)}枚</b></span>`).slice(-6).join('');
  if(A){ later(cap, ms+200+h*160); later(hist.lastChild, ms+500+h*160); }
}

/* ---- 実験2：くり返して 積む → 1000回 → 割合＝確率。グラフは 例の ページと 同じ 場所・同じ 大きさ */
const NT = 1000, U0 = 34, LAB2 = {seq:[], cnt:[]};
const lab2Html = `<div class="lab two"><div class="tbl">${COIN.repeat(10)}</div><div class="cap"></div><button class="again">↻ もう一度</button><div class="kind"></div></div>` + chart('l sim', 1240, 532, 25, 30, {...D10, noX:true}) + chart('v sim', 700, 770, 22, 36, {...D10, noX:true});
const svgs = el => [...el.querySelectorAll('svg.sim')];
const tally = n => { const c = Array(11).fill(0); for(let i=0;i<n;i++) c[LAB2.seq[i]]++; return c; };
/* mode：blk＝1回 1つの 箱、bar＝棒（u＝1回の 高さ）、r＝実験の 割合、p＝計算した 確率 */
function paint2(el, mode, c, u){
  svgs(el).forEach(v => { const b = +v.dataset.b, W = +v.dataset.w/11;
    v.querySelectorAll('g[data-k]').forEach(g => { const k = +g.dataset.k, r = g.querySelector('.br'), x = g.querySelector('.vl');
      const uu = mode==='blk' ? U0 : u ?? (b-10)/YM/NT, h = mode==='p' ? N10[k]/1024/YM*(b-10) : c[k]*uu;
      r.style.opacity = mode==='blk' ? 0 : 1; r.setAttribute('y', b-h); r.setAttribute('height', h);
      x.setAttribute('y', b-9-(mode==='p' && c ? Math.max(h, c[k]*uu) : h));   // 点線（実験）と 数字が 重ならない ように
      x.textContent = mode==='p' ? P10[k] : mode==='r' ? (c[k]/NT).toFixed(3) : mode==='bar' ? c[k]+'回' : c[k] || '';
    });
    const B = v.querySelector('.blks') || (() => { const q = document.createElementNS('http://www.w3.org/2000/svg','g'); q.setAttribute('class','blks'); v.querySelector('.ax').before(q); return q; })();
    B.innerHTML = mode==='blk' ? c.map((n,k) => Array.from({length:n}, (_,j) => `<rect class="blk" data-b="${k}" x="${k*W+W*.16}" y="${b-(j+1)*U0+1.5}" width="${W*.68}" height="${U0-3}" rx="3"/>`).join('')).join('') : '';
  });
}
const arrOf = h => { const a = Array.from({length:10}, (_,i) => i<h); for(let i=9;i>0;i--){ const j = Math.random()*(i+1)|0; [a[i],a[j]] = [a[j],a[i]]; } return a; };
async function lab2(el, t, go, again){
  const box = el.querySelector('.tbl'), cap = el.querySelector('.cap'), my = RUN, ok = () => my === RUN, A = go && !still(), S = LAB2;
  const need = t<=1 ? 1 : t===2 ? 20 : NT;
  if(t===0 || (go && t===1)) S.seq = [];
  if(go && t===2) S.seq.length = again ? 0 : Math.min(1, S.seq.length);
  if(go && t===3) S.seq.length = Math.min(20, S.seq.length);
  while(S.seq.length < need) S.seq.push(heads(flip10()));
  el.querySelector('.again').style.visibility = t>=1 && t<=3 ? '' : 'hidden';
  const kd = el.querySelector('.kind'); kd.className = 'kind' + (t===7 ? ' c' : ''); kd.innerHTML = t<3 ? '' : t<7 ? '<b>実験の値</b>' : '<b>計算した値</b><span>点線は、さっきの実験</span>';
  const say = (n) => cap.innerHTML = `<i>${n}回目</i>　表は <b>${S.seq[n-1]}枚</b>`;
  const drop = (k, ms) => svgs(el).forEach(v => { const q = [...v.querySelectorAll(`.blk[data-b="${k}"]`)].pop(); if(q) q.animate([{transform:'translateY(-260px)', opacity:.3},{transform:'none', opacity:1}], {duration:ms, easing:'cubic-bezier(.5,0,.9,.6)'}); if(q) q.animate([{fill:'var(--acc)'},{fill:'var(--acc)', offset:.7},{fill:'var(--bar)'}], ms*1.8); });
  if(t<=1){
    if(t===0 || !A){ paint2(el, 'blk', tally(t)); setCoins(box, arrOf(S.seq[0])); if(t) say(1); return; }
    paint2(el, 'blk', tally(0)); cap.innerHTML = '';
    const ms = setCoins(box, arrOf(S.seq[0]), {up:22, d:900, hold:300}); await wait(ms+S.seq[0]*160+200); if(!ok()) return;
    say(1); paint2(el, 'blk', tally(1)); drop(S.seq[0], 600); return;
  }
  if(t===2){ const q = DECK.pages[si].steps[2].ask;
    if(A){ setAsk(el, null); if(again) paint2(el, 'blk', tally(0)); }
    if(A) for(let n=again ? 1 : 2;n<=20;n++){ const slow = n<=3 && !again, k = S.seq[n-1];   // 3回目までは ゆっくり、あとは 一気に。「もう一度」は はじめから 一気に
      turnRow(box, k, slow ? 450 : 130, slow ? 45 : 0); say(n); await wait(slow ? 900 : 110); if(!ok()) return;
      paint2(el, 'blk', tally(n)); drop(k, slow ? 500 : 150); await wait(slow ? 800 : 110); if(!ok()) return; }
    else { setCoins(box, arrOf(S.seq[19])); say(20); paint2(el, 'blk', tally(20)); }
    setAsk(el, q); return;
  }
  if(t===3 && A){
    const T0 = performance.now(), D = 4500; let lc = 0;
    await new Promise(done => { const f = now => { if(!ok()) return done(); const s = Math.min(1, Math.max(0, (now-T0)/D)), n = Math.round(20*Math.pow(NT/20, s)), c = tally(n);
      svgs(el).length && paint2(el, 'bar', c, s < 1 ? U0*Math.pow((+svgs(el)[0].dataset.b-10)/YM/NT/U0, s) : undefined);
      if(now-lc > 110){ lc = now; setCoins(box, arrOf(S.seq[n-1])); box.querySelectorAll('.n').forEach(q => q.textContent = ''); }
      cap.innerHTML = `<b>${n}回</b> くり返した`; s < 1 ? requestAnimationFrame(f) : done(); }; requestAnimationFrame(f); });
    if(!ok()) return;
  }
  setCoins(box, arrOf(t===3 ? S.seq[NT-1] : t===5 ? 9 : 5));   // まとめの 番は 話して いる 枚数の 絵 box.querySelectorAll('.n').forEach(q => q.textContent = '');
  const c0 = tally(NT);
  if(t<6){ paint2(el, 'bar', c0); cap.innerHTML = `<b>${NT}回</b> くり返した`; return; }
  if(t===6){ paint2(el, 'r', c0); cap.innerHTML = `1000回中 <b>${c0[5]}回</b> → <b>${(c0[5]/NT).toFixed(3)}</b>`; return; }
  /* 実験の 値 → 計算した 値。さっきの 実験の 高さを 点線で 残して、入れかわった ことを 見せる */
  cap.innerHTML = `<span class="mt cal"><sub>10</sub>C<sub>5</sub> × <q>(</q><span class="fr2"><i>1</i><i>2</i></span><q>)</q><sup>10</sup> ＝ <b>0.246</b></span>`;
  const end = () => { paint2(el, 'p', c0); ghost(el, c0); };
  if(!A){ end(); return; }
  const T0 = performance.now(), f = now => { if(!ok()) return; const s = Math.min(1, Math.max(0, (now-T0-700)/1000)); if(s >= 1) return end();
    paint2(el, 'bar', c0.map((n,k) => n + (N10[k]/1024*NT-n)*s)); svgs(el).forEach(v => v.querySelectorAll('.vl').forEach(q => q.textContent = '')); ghost(el, c0); requestAnimationFrame(f); };
  f(T0);
}
const ghost = (el, c) => svgs(el).forEach(v => { const b = +v.dataset.b, W = +v.dataset.w/11, u = (b-10)/YM/NT;
  v.querySelector('.blks').innerHTML = c.map((n,k) => `<rect class="gh" x="${k*W+W*.1}" y="${b-n*u}" width="${W*.8}" height="${n*u}"/>`).join(''); });
document.addEventListener('click', e => { const b = e.target.closest('.again'); if(!b) return; stopAuto(); const el = els[si]; halt(el); DECK.pages[si].run(el, DECK.pages[si].redo ?? st, true, true); b.blur(); });
