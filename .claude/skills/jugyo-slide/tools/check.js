// 解説スライドの確認。使い方：node check.js <スライド.html> <画像を出すフォルダ> [ページ 例 0-12]
// ①全ページ・全部の番を、パソコンとスマホ縦で開き、はみ出し・重なり・エラーを調べる（各ページの扉と最後の番を撮る）
// ②→ キーで最初から最後まで進み、扉の下や、ほかのページが透けて見えていないか調べる
// ④ほかのページへ行って戻ったとき、同じ画面になるか（目印が消えていないか）調べる
// ③「もう一度」のあるページで、続けて押す・動いている途中で進む・戻る を試す
const {chromium} = require('playwright'), path = require('path');
const [,, html, out, range] = process.argv, U = 'file://' + path.resolve(html), [A, B] = (range || '0-999').split('-').map(Number), SZ = {L:[1280,720], P:[390,844]};
(async () => {
  const b = await chromium.launch(), msg = [];
  const open = async (m, q='') => { const p = await b.newPage({viewport:{width:SZ[m][0], height:SZ[m][1]}}); p.on('pageerror', e => msg.push(`${m} エラー ${e.message}`)); await p.route(/^https/, r => r.abort()); await p.goto(U + q); return p; };
  const look = () => { const S = stage.getBoundingClientRect(), k = sc(), bad = new Set(), el = document.querySelector('.slide.active'), vis = e => getComputedStyle(e).visibility === 'visible' && getComputedStyle(e).opacity !== '0' && e.getClientRects().length, door = el.querySelector('.door.on'), tx = e => (e.textContent || '').trim().slice(0,12);
    el.querySelectorAll('*').forEach(e => { if(e.closest('defs,.pile,.bal,.ful') || (door && !e.closest('.door,.hd')) || !vis(e)) return; const r = e.getBoundingClientRect(); if(r.width && (r.right > S.right+1 || r.left < S.left-1 || r.bottom > S.bottom+1)) bad.add(`はみ出し:${e.getAttribute('class') || e.tagName}「${tx(e)}」`); });
    if(!door){ const R = [...el.querySelectorAll('.rows .tk,.rows .ans,.rows .fm,.rows .sum .num,.ttl span,.cond,.again,.nav,.ask,.mcap,.cap,.kind,.ch text,.ch .call,[data-chk]')].filter(e => vis(e) && tx(e) && !e.closest('.nb')).map(e => [e, e.getBoundingClientRect()]);
      R.forEach(([x,r], i) => R.slice(i+1).forEach(([y,q]) => { if(x.contains(y) || y.contains(x)) return; const w = Math.min(r.right,q.right)-Math.max(r.left,q.left), h = Math.min(r.bottom,q.bottom)-Math.max(r.top,q.top); if(w > 3*k && h > 7*k) bad.add(`重なり:${tx(x)}×${tx(y)}`); })); }
    const nv = el.querySelector('.nav'); if(!document.body.classList.contains('portrait') && nv && nv.getBoundingClientRect().right > document.querySelector('#jump').getBoundingClientRect().left) bad.add('上のボタンが右のボタンにかかる');
    const cv = el.querySelector('.cv'); if(cv && cv.getBoundingClientRect().width < S.width-4) bad.add('見出しの背景が画面いっぱいでない');
    return [...bad]; };
  const still = async (m, i0) => { const p = await open(m, '?final'), n = await p.evaluate(() => els.length); if(i0 === 0 && m === 'L') console.log('ページ数', n);
    for(let i = 0; i < n; i++){ if(i%3 !== i0 || i < A || i > (B ?? A)) continue; const mx = await p.evaluate(i => maxStep[i], i);
      for(let t = 0; t <= mx; t++){ await p.evaluate(([i,t]) => { si = i; st = t; render(); }, [i,t]); await p.waitForTimeout(70); let o = await p.evaluate(look); if(o.length){ await p.waitForTimeout(600); o = await p.evaluate(look); } /* 切りかわる 途中を 拾わない */ if(o.length) msg.push(`${m} ${i}-${t} ${o.slice(0,5).join(' / ')}`);
        if(t === mx || t === 0) await p.screenshot({path:`${out}/${m}${String(i).padStart(3,'0')}-${String(t).padStart(2,'0')}.png`}); } } };
  const flow = async m => { const p = await open(m), hit = [];
    for(let i = 0; i < 900; i++){ const o = await p.evaluate(() => { if(endOpen()) return null; const on = document.querySelector('.active .door.on');
        return [si+'-'+st, [...document.querySelectorAll('.slide *')].filter(e => !e.closest('.door') && !e.closest('.slide.active .hd') && (!e.closest('.slide.active') || on) && e.getClientRects().length && getComputedStyle(e).visibility === 'visible').length]; });
      if(!o) break; if(o[1]) hit.push(o.join(':')); await p.keyboard.press('ArrowRight'); }
    console.log(m, '透けて見えている所', hit.length ? hit.slice(0,12).join(' ') : 'なし'); };
  const again = async () => { const p = await open('L'), L = await p.evaluate(() => els.map((e,i) => e.querySelector('.again') ? i : -1).filter(i => i >= 0));
    for(const i of L){ await p.evaluate(i => { si = i; st = 0; render(); }, i); const mx = await p.evaluate(i => maxStep[i], i);
      for(let t = 0; t <= mx; t++){ if(await p.evaluate(() => { const g = document.querySelector('.active .again'); return g && getComputedStyle(g).visibility === 'visible'; })) for(let k = 0; k < 2; k++){ await p.click('.active .again'); await p.waitForTimeout(80); } if(t < mx) await p.keyboard.press('ArrowRight'); await p.waitForTimeout(60); }
      await p.keyboard.press('ArrowLeft'); await p.keyboard.press('ArrowLeft'); }
    console.log('「もう一度」を試したページ', L.join(' ') || 'なし'); };
  const back = async () => { const p = await open('L', '?final'), bad = await p.evaluate(() => { const sig = el => [...el.querySelectorAll('*')].map(e => [...e.classList].filter(c => c !== 'fd' && !(c === 't' && e.classList.contains('cn')) /* コインの 表裏は 毎回 ちがう */).sort().join('.')), r = [];
      els.forEach((el,i) => { const o = i ? i-1 : 1; if(!els[o]) return; si = i; for(st = 0; st < maxStep[i]; st++) render(); render(); const a = sig(el); si = o; st = 0; render(); si = i; st = maxStep[i]; render(); const b = sig(el);
        const d = a.findIndex((c,k) => c !== b[k]); if(d >= 0 || a.length !== b.length) r.push(`${i}（${a[d]} → ${b[d]}）`); }); return r; });
    bad.forEach(x => msg.push('L 戻ると画面が変わる '+x)); };
  await Promise.all([back(), ...['L','P'].flatMap(m => [0,1,2].map(i => still(m, i))), flow('L'), flow('P'), again()]);
  console.log(msg.length ? msg.sort((a,b) => a.localeCompare(b, 'en', {numeric:true})).join('\n') : '気になる所：なし'); await b.close();
})();
