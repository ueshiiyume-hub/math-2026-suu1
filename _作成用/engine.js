/* ====== 組み立て・操作 ====== */
const stage = document.getElementById('stage');
/* プリントの No.（数学Ⅲ と 同じ ように、2026-11-25 先生の 指示）：デッキ番号（DECK.title の はじめ）→ プリント右上の No.。
   表紙の 見出し（kicker）の 後ろと、左下の ページ番号の 右に 出す。新しい プリントを 足したら ここにも 足す */
/* 学年末考査まで など ほかの 考査の デッキは PNO_OVERRIDE（デッキの JS で 定義）を 使う（デッキ番号が かさなる ため、2026-12-10） */
const PNO = (typeof PNO_OVERRIDE!=='undefined') ? PNO_OVERRIDE : {'①-1':'1','①-2':'1・2','①-3':'2','①-4':'3・4','①-5':'5','①-6':'6','②-1':'7','②-2':'8','②-3':'9','③-1':'10・11','③-2':'12','③-3':'13〜15','③-4':'16'};
const DNO = (DECK.title||'').split(/[\s　]/)[0], PN = PNO[DNO];
if(PN && DECK.pages[0]) DECK.pages[0].html = DECK.pages[0].html.replace(/(<div class="kicker">[\s\S]*?)(<\/div>)/, `$1<span class="pnk">プリント No.${PN}</span>$2`);
(()=>{ const st=document.createElement('style'); st.textContent=`.pnk{display:inline-block;margin-left:.7em;padding:0 .55em;border:2px solid currentColor;border-radius:6px;font-size:.82em;line-height:1.35;vertical-align:.08em}
#jump .pnob{margin-left:8px;padding:1px 7px;border:1.5px solid #7d8fb3;border-radius:5px;font-size:11px;font-weight:700;color:#5b6f96;background:rgba(255,255,255,.75);white-space:nowrap}
body.dark #jump .pnob,[data-theme="dark"] #jump .pnob{color:#b9c6e2;border-color:#7d8fb3;background:rgba(30,34,44,.7)}`; document.head.appendChild(st); })();
const pages = DECK.pages.map(x=>x.html), names = DECK.pages.map(x=>x.name);
document.title = DECK.title;
/* スライドの種類（スマホの縦レイアウトで使う） */
const kind = h => /pgcard|ptcard|dcard|dsum/.test(h)?'pg' : /kcard/.test(h)?'k' : /kfcard/.test(h)?'f' : /qecard/.test(h)?'q' : /ncard/.test(h)?'n' : /class="pcards/.test(h)?'p' : /fxcard/.test(h)?'x' : /class="hrows/.test(h)?'h' : /class="graph"/.test(h)?'g' : /wcard/.test(h)?'w' : /fcard/.test(h)?'b' : 'c';
stage.innerHTML = pages.map(h=>`<section class="slide t-${kind(h)}">${h}</section>`).join('');
(function italicVars(){
  const w=document.createTreeWalker(stage,NodeFilter.SHOW_TEXT);
  const nodes=[]; while(w.nextNode()) nodes.push(w.currentNode);
  nodes.forEach(n=>{
    if(!/[A-Za-z]/.test(n.nodeValue)) return;
    if(n.parentNode.closest && (n.parentNode.closest('svg')||n.parentNode.closest('i')||n.parentNode.closest('.pnk'))) return;   // プリントの No. は 斜体に しない
    const f=document.createDocumentFragment();
    n.nodeValue.split(/([A-Za-z])/).forEach(t=>{
      if(/^[A-Za-z]$/.test(t)){const i=document.createElement('i');i.className='v';i.textContent=t;f.appendChild(i);}
      else if(t) f.appendChild(document.createTextNode(t));
    });
    n.parentNode.replaceChild(f,n);
  });
})();
(function backdrop(){
  const bg=document.getElementById('bg');
  const items=[['dot',3,12,1.6,'#f5c2cc'],['star',6,80,2.6,'#f8e2a2'],['dot',95,8,1.2,'#bfe5d0'],['star',92,60,2.2,'#d8cdf1'],
               ['dot',50,4,1,'#c4d8f2'],['star',30,94,1.8,'#f5c2cc'],['dot',70,95,1.4,'#f8e2a2'],['dot',97,90,2,'#f5c2cc'],['star',2,45,1.6,'#c4d8f2']];
  items.forEach(([k,l,t,z,c],i)=>{
    const d=document.createElement('div'); d.className='deco '+k;
    d.style.cssText=`left:${l}%;top:${t}%;width:${z}vmin;height:${z}vmin;--c:${c};--t:${5+(i%3)}s;--d:${-i*.9}s`;
    bg.appendChild(d);
  });
})();

const els = [...stage.querySelectorAll('.slide')];
const stepAttr = e => [e.dataset.s,e.dataset.o,e.dataset.m,e.dataset.f,e.dataset.a,e.dataset.wa].filter(v=>v!==undefined).map(Number).filter(v=>v<90);
const maxStep = els.map(el => Math.max(0,...[...el.querySelectorAll('[data-s],[data-o],[data-m],[data-f],[data-a],[data-wa]')].flatMap(stepAttr)));

/* 飛んでくる数：出発点までの距離を測る */
function pos(el){
  let x=0,y=0;
  while(el && !el.classList.contains('slide')){
    x+=el.offsetLeft; y+=el.offsetTop;
    const p=el.offsetParent;
    if(p && !p.classList.contains('slide')){ x+=p.clientLeft; y+=p.clientTop; }
    el=p;
  }
  return [x,y];
}
function layoutFly(root){
  root.querySelectorAll('.fly').forEach(e=>{
    const src=e.closest('.slide').querySelector(`[data-k="${e.dataset.src}"]`);
    if(!src) return;
    const [sx,sy]=pos(src), [tx,ty]=pos(e);
    e.style.setProperty('--fx',((sx+src.offsetWidth/2)-(tx+e.offsetWidth/2))+'px');
    e.style.setProperty('--fy',((sy+src.offsetHeight/2)-(ty+e.offsetHeight/2))+'px');
  });
}
/* 分配線：かっこの外の数の上から、かっこの中の2つの上へ アーチを描く */
function layoutDist(root){
  root.querySelectorAll('.dist').forEach(svg=>{
    const sl=svg.closest('.slide'), base=pos(svg.parentElement);
    const rel=el=>{ const [x,y]=pos(el); return [x-base[0], y-base[1], el.offsetWidth, el.offsetHeight]; };
    svg.querySelectorAll('.dg').forEach(g=>{
      const fr=sl.querySelector(`[data-k="${g.dataset.fr}"]`), to=sl.querySelector(`[data-k="${g.dataset.to}"]`);
      if(!fr||!to) return;
      const [fx,fy,fw]=rel(fr), [tx,ty,tw]=rel(to), H=+g.dataset.h, dx=+g.dataset.dx;
      const x1=fx+fw/2+dx, y1=fy-2, x2=tx+tw/2, y2=ty-4;
      g.querySelector('path').setAttribute('d',`M${x1} ${y1} C${x1} ${y1-H} ${x2} ${y2-H-10} ${x2} ${y2-14}`);
      g.querySelector('polygon').setAttribute('points',`${x2-8},${y2-15} ${x2+8},${y2-15} ${x2},${y2}`);
    });
  });
}
const relayout = r => { layoutFly(r); layoutDist(r); if(typeof layoutExtra==='function') layoutExtra(r); };
if(document.fonts&&document.fonts.ready) document.fonts.ready.then(()=>relayout(stage));
const bar = document.getElementById('bar'), ui = document.getElementById('ui');
const jump = document.getElementById('jump');
/* 目次パネル：ふだんは 左下の「≡ 目次」と ページ番号 だけ。押すと 左から パネルが 出る */
const GRP = /^([⑴⑵⑶⑷⑸⑹⑺⑻⑼⑽①②③④⑤⑥⑦⑧⑨])\s*(.*)$/;
const tocRows = (()=>{ let h='', g=null;
  names.forEach((n,i)=>{ const m=n.match(GRP);
    if(m){ if(m[1]!==g){ g=m[1]; h+=`<div class="tg">${(DECK.groups&&DECK.groups[g])||g}</div>`; } h+=`<button class="ti in" data-i="${i}">${m[2]||n}</button>`; }
    else { g=null; h+=`<button class="ti" data-i="${i}">${n}</button>`; } });
  return h; })();
jump.innerHTML = `<button id="fsbtn" title="全画面（F）"></button><button class="tocbtn" title="目次">≡ 目次</button><span class="pgno"></span>${PN ? `<span class="pnob">${DNO}　No.${PN}</span>` : ''}
  <div class="tocp"><div class="toch"><b>${DECK.title||''}</b><button class="tocx" title="閉じる">✕</button></div>
  <a class="home" href="目次.html">← ほかの プリントへ</a><div class="tocl">${tocRows}</div></div><div class="tocbg"></div>`;
/* ====== 全画面（数学Ⅲ と 同じ しくみを この 科目用に 写した もの、2026-10-27） ======
   ボタン（左下）か F キーで 切りかえ。ブラウザの きまりで、ページを 移ったり 読み込み直したり すると 全画面は いったん 解除される。
   そこで 全画面の まま 移った ことを 覚えておき（sessionStorage）、次の ページで 最初に 画面に ふれた ときに 自動で 全画面に 戻す。
   iPhone の Safari は 全画面に できないので ボタンは 出さない */
const FSD = document.documentElement;
const fsOn = () => !!(document.fullscreenElement || document.webkitFullscreenElement);
const fsCan = !!(FSD.requestFullscreen || FSD.webkitRequestFullscreen);
let leaving = false;
const fsSave = v => { try{ sessionStorage.setItem('fs', v ? '1' : '0'); }catch(_){} };
const fsWanted = () => { try{ return sessionStorage.getItem('fs')==='1'; }catch(_){ return false; } };
function fsReq(){ const f = FSD.requestFullscreen || FSD.webkitRequestFullscreen; try{ const p = f && f.call(FSD); if(p && p.catch) p.catch(()=>{}); }catch(_){} }
function fsExit(){ const f = document.exitFullscreen || document.webkitExitFullscreen; try{ const p = f && f.call(document); if(p && p.catch) p.catch(()=>{}); }catch(_){} }
function toggleFS(){ fsHint(false); if(fsOn()) fsExit(); else fsReq(); }
function paintFS(){ const b = document.getElementById('fsbtn'); if(!b) return;
  b.style.display = fsCan ? '' : 'none';
  b.innerHTML = fsOn() ? '<svg viewBox="0 0 24 24"><path d="M9 4v5H4M15 4v5h5M9 20v-5H4M15 20v-5h5"/></svg>'
                       : '<svg viewBox="0 0 24 24"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg>';
  b.title = fsOn() ? '全画面を やめる（F）' : '全画面（F）'; }
['fullscreenchange','webkitfullscreenchange'].forEach(ev=>document.addEventListener(ev, ()=>{ if(!leaving) fsSave(fsOn()); paintFS(); setTimeout(()=>{ fit(); portraitFit(); }, 50); }));
/* ページを 離れる とき（次の プリント・目次・読み込み直し）：全画面だったか どうかを 覚える */
addEventListener('pagehide', ()=>{ leaving = true; });
addEventListener('beforeunload', ()=>{ leaving = true; fsSave(fsOn()); });
document.addEventListener('click', e=>{ if(e.target.closest('a[href]')){ leaving = true; fsSave(fsOn()); } }, true);
/* 全画面の まま 来た ときは、最初の タップ・キーで 全画面に 戻す（ブラウザは 操作なしの 全画面を 許さない） */
const fsh = document.createElement('div'); fsh.id = 'fshint'; fsh.textContent = '画面に ふれると 全画面に 戻ります'; document.body.appendChild(fsh);
function fsHint(on){ fsh.classList.toggle('show', on); }
if(fsCan && fsWanted() && !fsOn()){
  fsHint(true);
  let swallow = false;   // 戻す ための タップでは ページを 進めない
  addEventListener('click', e=>{ if(swallow){ swallow = false; if(!e.target.closest('a,button')){ e.stopPropagation(); e.stopImmediatePropagation(); e.preventDefault(); } } }, true);
  const back = e => { if(e.type==='pointerdown') swallow = true;
    if(e.type==='keydown' && e.key==='Escape'){ fsSave(false); } else fsReq();
    fsHint(false); ['pointerdown','keydown'].forEach(t=>removeEventListener(t, back, true)); };
  ['pointerdown','keydown'].forEach(t=>addEventListener(t, back, true));
}
paintFS();
const tocOpen = on => { jump.classList.toggle('open', on); if(on){ const c=jump.querySelector('.ti.on'); if(c) c.scrollIntoView({block:'center'}); } };
jump.addEventListener('click',e=>{
  if(e.target.closest('a')) return;
  e.stopPropagation();
  if(e.target.closest('#fsbtn')) return toggleFS();
  if(e.target.closest('.tocbtn')) return tocOpen(!jump.classList.contains('open'));
  if(e.target.closest('.tocx,.tocbg')) return tocOpen(false);
  const b=e.target.closest('.ti'); if(!b) return;
  stopAuto(); if(endOpen()) endShow(false); si=+b.dataset.i; st=0; render(); tocOpen(false);
});
/* 左上の 現在地（❶ 式 ／ ❷ 塗る ／ ❸ 答える）も 押すと 飛べる */
document.addEventListener('click',e=>{
  const n=e.target.closest('.v2n'); if(!n) return;
  e.stopImmediatePropagation();
  const k='❶❷❸'[[...n.parentNode.children].indexOf(n)], m=names[si].match(GRP), pre=m?m[1]:'';
  const i=names.findIndex(x=>x.startsWith(pre) && x.includes(k)); if(i>=0){ stopAuto(); si=i; st=0; render(); }
}, true);
let si = 0, st = 0, timer = null, layoutTimer = null;

function render(){
  relayout(els[si]);
  clearTimeout(layoutTimer); layoutTimer=setTimeout(()=>relayout(els[si]),700);
  els.forEach((el,i)=>{
    const past=i<si, now=i===si;
    el.querySelectorAll('[data-f]').forEach(e=>e.classList.toggle('go', past || (now && +e.dataset.f<=st)));
    el.querySelectorAll('[data-a]').forEach(e=>e.classList.toggle('ul-on', past || (now && +e.dataset.a<=st)));
    el.querySelectorAll('[data-wa]').forEach(e=>e.classList.toggle('wv-on', now && +e.dataset.wa<=st && st<+e.dataset.wb));
    el.classList.toggle('active', now);
    el.classList.toggle('past', past);
    el.querySelectorAll('[data-s]').forEach(e=>e.classList.toggle('show', past || (now && +e.dataset.s<=st)));
    el.querySelectorAll('[data-o]').forEach(e=>{ e.classList.toggle('on', past || (now && +e.dataset.o<=st)); e.classList.toggle('cur', now && +e.dataset.o===st); });
    el.querySelectorAll('[data-m]').forEach(e=>e.classList.toggle('cur', now && +e.dataset.m===st));
  });
  const total = maxStep.reduce((a,m)=>a+m+1,0);
  const done = maxStep.slice(0,si).reduce((a,m)=>a+m+1,0)+st+1;
  bar.style.width = (done/total*100)+'%';
  [...jump.querySelectorAll('.ti')].forEach(b=>b.classList.toggle('on',+b.dataset.i===si));
  jump.querySelector('.pgno').textContent = `${si+1} / ${els.length}`;
  ui.textContent = `${si+1} / ${els.length}　←→ 進む・戻る　P 自動再生　Home 最初から　F 全画面　H 表示を隠す　T 明暗${typeof INK!=='undefined'?'　W 書きこむ':''}`;
}
function next(){ if(endOpen()) return; if(st<maxStep[si]) st++; else if(si<els.length-1){si++;st=0;} else { stopAuto(); return endShow(true); } render(); }
function prev(){ if(endOpen()) return endShow(false); if(st>0) st--; else if(si>0){si--;st=maxStep[si];} render(); }

/* 終わりの パネル：最後の ページの 先で 出す。次の プリント・もう一度・目次 を 選ぶ（並びは build_kimatsu.py の SERIES） */
const endp = document.createElement('div'); endp.id = 'endp'; document.body.appendChild(endp);
(function(){
  const S = typeof SERIES!=='undefined' ? SERIES : [], me = typeof ME!=='undefined' ? ME : '';
  const i = S.findIndex(d=>d.f===me), nx = i>=0 ? S[i+1] : null, pv = i>0 ? S[i-1] : null;
  const url = d => `${d.f}.html?v=${encodeURIComponent(d.v)}`;
  endp.innerHTML = `<div class="ein">
    <div class="ek">${DECK.title||''}</div><div class="eh">おわり</div>
    ${nx ? `<a class="enext" href="${url(nx)}"><span class="el">次の プリントへ</span><span class="en">${nx.no}</span><span class="et">${nx.t}</span><span class="ea">→</span></a>`
         : `<div class="elast">${i>=0 ? 'いま ある スライドは ここまで です' : ''}</div>`}
    <div class="ebtns"><button class="eagain">↺ もう一度 最初から</button>
      ${pv ? `<a href="${url(pv)}">← 前の プリント（${pv.no}）</a>` : ''}<a href="目次.html">≡ スライドの 目次へ</a></div>
    ${S.length ? `<div class="elist">${S.map(d=>`<a class="${d.f===me?'me':''}" href="${url(d)}"><b>${d.no}</b>${d.t}</a>`).join('')}</div>` : ''}
    <button class="eback">← 最後の ページに 戻る</button></div>`;
  endp.querySelector('.eagain').addEventListener('click', e=>{ e.stopPropagation(); endShow(false); si=0; st=0; render(); });
  endp.querySelector('.eback').addEventListener('click', e=>{ e.stopPropagation(); endShow(false); });
})();
function endOpen(){ return endp.classList.contains('open'); }
function endShow(on){ endp.classList.toggle('open', on); document.body.classList.toggle('ending', on); if(on){ bar.style.width='100%'; jump.querySelector('.pgno').textContent='おわり'; } else render(); }
function stopAuto(){ if(timer){ clearInterval(timer); timer=null; } }
function toggleAuto(){ if(timer) stopAuto(); else timer=setInterval(next,4000); }

document.addEventListener('keydown',e=>{
  const k=e.key;
  if(['ArrowRight','ArrowDown',' ','Enter','PageDown'].includes(k)){e.preventDefault();stopAuto();next();}
  else if(['ArrowLeft','ArrowUp','Backspace','PageUp'].includes(k)){e.preventDefault();stopAuto();prev();}
  else if(k==='Home'){stopAuto();if(endOpen()) endShow(false);si=0;st=0;render();}
  else if(k==='End'){stopAuto();if(endOpen()) endShow(false);si=els.length-1;st=maxStep[si];render();}
  else if(k==='p'||k==='P'){toggleAuto();}
  else if(k==='f'||k==='F') toggleFS();
  else if(k==='Escape'){ tocOpen(false); if(endOpen()) endShow(false); }
  else if(k==='h'||k==='H'){ ui.classList.toggle('hide'); bar.classList.toggle('hide'); jump.classList.toggle('hide'); }
  else if(k==='t'||k==='T'){
    if(typeof toggleTheme==='function') toggleTheme();
    else { const d=document.documentElement;
      const dark = d.dataset.theme ? d.dataset.theme==='dark' : matchMedia('(prefers-color-scheme: dark)').matches;
      d.dataset.theme = dark ? 'light' : 'dark'; }
  }
});
document.addEventListener('click',e=>{ if(e.target.closest('a,button,#jump,#inkbar,#themebtn,#endp')) return; stopAuto(); if(e.clientX < document.documentElement.clientWidth/3) prev(); else next(); });
/* 画面に合わせる：縦長（スマホ）なら 720×1280、横長なら 1280×720 */
function fit(){
  const vw = document.documentElement.clientWidth, vh = document.documentElement.clientHeight;   // スマホでは innerWidth がずれることがある
  const portrait = vh > vw;
  document.body.classList.toggle('portrait', portrait);
  const W = portrait?720:1280, H = portrait?1280:720, avail = vh - (portrait?52:0);
  stage.style.setProperty('--s', Math.min(vw/W, avail/H));
  relayout(els[si]);
}
/* 縦長（スマホ）：横長の カード（.dcard など）は、中身の ある ところ だけを 切り出して 画面の 幅いっぱいに 大きく する */
function portraitFit(){
  const portrait = document.body.classList.contains('portrait');
  els.forEach(sl=>{
    if(!sl.classList.contains('t-pg') && !sl.classList.contains('t-k')) return;
    const card = sl.querySelector('.dcard,.ptcard,.pgcard,.kcard'); if(!card) return;
    card.style.transform=''; card.style.clipPath=''; card.style.left=''; card.style.top=''; card.classList.remove('pfit');
    if(!portrait) return;
    card.classList.add('pfit');
    const sc = parseFloat(getComputedStyle(stage).getPropertyValue('--s'))||1;
    const cr = card.getBoundingClientRect();
    const k = cr.width / card.offsetWidth;   // 今の 見た目の 倍率
    let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;
    const walk = el => { [...el.children].forEach(c=>{
      if(c.classList.contains('tape')||c.classList.contains('v2nav')||c.classList.contains('p3list')) return;
      const r=c.getBoundingClientRect(); if(r.width<1||r.height<1) return;
      if(c.tagName!=='svg' && c.children.length && r.width/k > card.offsetWidth*0.8 && r.height/k > card.offsetHeight*0.6) return walk(c);
      x0=Math.min(x0,(r.left-cr.left)/k); y0=Math.min(y0,(r.top-cr.top)/k); x1=Math.max(x1,(r.right-cr.left)/k); y1=Math.max(y1,(r.bottom-cr.top)/k);
    }); };
    walk(card);
    if(x1<=x0) return;
    const m=22; x0=Math.max(0,x0-m); y0=Math.max(0,y0-m); x1=Math.min(card.offsetWidth,x1+m); y1=Math.min(card.offsetHeight,y1+m);
    const w=x1-x0, h=y1-y0, top=30, avail=960, s=Math.min(680/w, avail/h, 1.3);
    card.style.left='0px'; card.style.top='0px';
    card.style.transformOrigin='0 0';
    card.style.transform=`translate(${(20+(680-w*s)/2-x0*s).toFixed(1)}px, ${(top+(avail-h*s)/2-y0*s).toFixed(1)}px) scale(${s.toFixed(3)})`;
    card.style.clipPath=`inset(${y0.toFixed(1)}px ${(card.offsetWidth-x1).toFixed(1)}px ${(card.offsetHeight-y1).toFixed(1)}px ${x0.toFixed(1)}px round 10px)`;
  });
}
/* URL の #3-2 で 4ページ目の 2番から 始める（撮影・リンク用）。#3-e は その ページの 最後。#end は 終わりの パネル */
(function(){
  const m = location.hash.match(/^#(\d+)-(\d+|e)$/); if(!m) return;
  si = Math.min(+m[1], els.length-1); st = m[2]==='e' ? maxStep[si] : Math.min(+m[2], maxStep[si]);
})();
/* 再読み込み したら、その ページ・その 番から 再開する（sessionStorage に デッキごとに 覚える。目次から 開いた ときは 最初から） */
const POSKEY = 'pos:' + location.pathname;
(function(){
  if(location.hash) return;
  let nav = ''; try{ nav = (performance.getEntriesByType('navigation')[0]||{}).type || ''; }catch(_){}
  if(nav !== 'reload' && nav !== 'back_forward') return;
  try{ const p = JSON.parse(sessionStorage.getItem(POSKEY) || 'null'); if(!p) return;
    si = Math.min(Math.max(0, p.si|0), els.length-1); st = Math.min(Math.max(0, p.st|0), maxStep[si]);
    if(p.end) setTimeout(()=>endShow(true), 0);
  }catch(_){}
})();
const posSave = () => { try{ sessionStorage.setItem(POSKEY, JSON.stringify({si, st, end:endOpen()})); }catch(_){} };
const _render = render; render = function(){ _render(); posSave(); };
const _endShow = endShow; endShow = function(on){ _endShow(on); posSave(); };
addEventListener('resize',()=>setTimeout(portraitFit,50)); fit(); render(); portraitFit();
if(location.hash==='#end') endShow(true);
if(document.fonts&&document.fonts.ready) document.fonts.ready.then(portraitFit);
