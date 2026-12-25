// 入口の つながりを 確かめる：node check.js <単元のフォルダ> <画像の フォルダ> [--skip=名前,名前]
const {chromium} = require('playwright'), fs = require('fs'), path = require('path'), {pathToFileURL, fileURLToPath} = require('url');
const A = process.argv.slice(2).filter(a => !a.startsWith('--')), skip = (process.argv.find(a => a.startsWith('--skip=')) || '').slice(7).split(',').filter(Boolean);
const root = path.resolve(A[0]), out = A[1], top = path.join(root, 'index.html'), rel = f => path.relative(root, f);
const files = d => fs.readdirSync(d, {withFileTypes:true}).flatMap(e => e.name[0] === '_' || e.name[0] === '.' ? [] : e.isDirectory() ? files(path.join(d, e.name)) : e.name.endsWith('.html') ? [path.join(d, e.name)] : []);
(async () => {
  const b = await chromium.launch(), c = await b.newContext({viewport:{width:1280,height:800}}); await c.route(/^https?:/, r => r.abort());
  const bad = [], hash = [], seen = new Map([[top, null]]), done = new Set();
  const open = async (u, w) => { const p = await c.newPage(); p.on('pageerror', e => bad.push(`エラー ${w}: ${e.message}`)); await p.goto(u); await p.waitForTimeout(150); return p; };
  let next = [top];
  while(next.length){ const now = next; next = [];
    for(let i=0;i<now.length;i+=6) await Promise.all(now.slice(i,i+6).map(async f => {
      const p = await open(pathToFileURL(f).href, rel(f)), L = await p.$$eval('a[href]', a => a.map(x => x.href)); await p.close(); const to = new Set();
      for(const l of L){ if(!l.startsWith('file:')) continue; const u = new URL(l), t = fileURLToPath(u.origin === 'null' ? 'file://' + u.pathname : l); to.add(t);
        if(!fs.existsSync(t) || fs.statSync(t).isDirectory()){ bad.push(`切れたリンク ${rel(f)} → ${rel(t)}`); continue; }
        if(u.hash.length > 1 && !hash.some(h => h[0] === t && h[1] === u.hash)) hash.push([t, u.hash]);
        if(t.startsWith(root + path.sep) && t.endsWith('.html') && !seen.has(t)){ seen.set(t, f); next.push(t); } }
      done.add(f); if(f !== top && !to.has(top)) bad.push(`トップに戻れない ${rel(f)}`); })); }
  for(const f of files(root)) if(!seen.has(f) && !skip.some(s => rel(f).includes(s))) bad.push(`トップから行けない ${rel(f)}`);
  for(let i=0;i<hash.length;i+=6) await Promise.all(hash.slice(i,i+6).map(async h => { const p = await open(pathToFileURL(h[0]).href + h[1], rel(h[0]) + h[1]);
    h[2] = await p.evaluate(() => [...document.querySelectorAll('h1,h2')].filter(e => e.checkVisibility()).map(e => e.innerText).slice(0,2).join(' ／ ')); await p.close(); }));
  const idx = [...seen.keys()].filter(f => path.basename(f) === 'index.html' && (f === top || path.dirname(path.dirname(f)) === root)); fs.mkdirSync(out, {recursive:true});
  await Promise.all([['pc',1280,800],['sp',390,844]].map(async ([n,w,h]) => { const p = await c.newPage(); await p.setViewportSize({width:w,height:h});
    for(const f of idx){ await p.goto(pathToFileURL(f).href); await p.waitForTimeout(150); const x = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth); if(x > 0) bad.push(`横にはみ出し ${n} ${rel(f)} ${x}px`); await p.screenshot({path:path.join(out, `${n}_${rel(f).replace(/[\\/]/g,'_')}.png`), fullPage:true}); } }));
  console.log(`トップから行けるページ ${seen.size - 1}`); for(const h of hash) console.log(`  ${rel(h[0])}${decodeURI(h[1])} → ${h[2]}`);
  console.log(bad.length ? bad.join('\n') : '気になる所：なし'); await b.close(); process.exitCode = bad.length ? 1 : 0;
})();
