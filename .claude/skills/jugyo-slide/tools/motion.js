// 動きの途中を撮る。使い方：node motion.js <スライド.html> <フォルダ> 3-2:450,900 18-1:2500,4500 …
// 「3-2:450,900」＝4ページ目の2番から → を押し、450ミリ秒後と、さらに900ミリ秒後を撮る
const {chromium} = require('playwright'), path = require('path');
(async () => { const [,, html, out, ...L] = process.argv, b = await chromium.launch();
  await Promise.all(L.map(async q => { const [h, ms] = q.split(':'), p = await b.newPage({viewport:{width:1280, height:720}}); p.on('pageerror', e => console.log('エラー', h, e.message)); await p.route(/^https/, r => r.abort());
    await p.goto('file://' + path.resolve(html) + '#' + h); await p.waitForTimeout(700); await p.keyboard.press('ArrowRight'); let k = 0;
    for(const m of ms.split(',')){ await p.waitForTimeout(+m); await p.screenshot({path:`${out}/v${h.padStart(6,'0')}_${k++}.png`}); } }));
  await b.close(); })();
