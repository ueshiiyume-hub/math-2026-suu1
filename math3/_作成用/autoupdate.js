/* ====== 自動更新（2026-12-08、先生の 指示） ======
   公開して いる ページ（GitHub Pages）が 新しく なったら、開いて いる 画面も 新しい 版に 切りかえる。
   1分ごと（画面が 見えて いる ときだけ）に この ページ 自身（と 同じ サイトの js・css）を HEAD で 聞き、ETag（なければ Last-Modified）が 変わったら 更新。
   ・15秒 さわって いない ときに 読みこみ直す（見て いた ページ・番は engine の 再開の しくみで 戻る）
   ・全画面・手書き（書くモード、書いた 線が ある）・音声の 再生中 は 勝手に 切りかえず、下に「新しい 版が あります」の ボタンを 出す
   ・file:// で 開いた とき・HEAD に 答えない ところ では 何も しない
   数学Ⅰ・数学C・数学Ⅲ で 同じ もの（部品は 共有しないので、それぞれの _作成用/ に 写しを 置く） */
(function(){
  if(!/^https?:$/.test(location.protocol)) return;
  const EVERY = 60000, IDLE = 15000;
  const url = () => location.href.split('#')[0].split('?')[0];
  const media = new Set(), play0 = HTMLMediaElement.prototype.play;
  HTMLMediaElement.prototype.play = function(){ media.add(this); return play0.apply(this, arguments); };
  let tag0 = null, found = false, last = Date.now(), btn = null;
  ['pointerdown','keydown','wheel','touchstart'].forEach(t => addEventListener(t, () => { last = Date.now(); }, {capture:true, passive:true}));
  /* ページと、同じ サイトから 読む js・css（別ファイルに して いる スライド用）を 全部 聞く */
  const files = () => [url(), ...[...document.querySelectorAll('script[src],link[rel=stylesheet][href]')].map(e => e.src || e.href).filter(u => u.startsWith(location.origin)).map(u => u.split('?')[0])];
  const one = async u => {
    const r = await fetch(u + '?au=' + Date.now(), {method:'HEAD', cache:'no-store'});
    if(!r.ok) throw 0;
    const t = r.headers.get('etag') || r.headers.get('last-modified'); if(!t) throw 0; return t;
  };
  const sig = async () => { try{ return (await Promise.all(files().map(one))).join('|'); }catch(_){ return null; } };
  const inkBusy = () => { try{ return !!(window.INK && (INK.on || Object.values(INK.strokes||{}).some(a => a && a.length))); }catch(_){ return false; } };
  const busy = () => !!(document.fullscreenElement || document.webkitFullscreenElement) || inkBusy() || [...media].some(m => !m.paused);
  const show = () => {
    if(btn) return;
    btn = document.createElement('button'); btn.type = 'button'; btn.id = 'auNew';
    btn.textContent = '↻ 新しい 版が あります（押すと 更新）';
    btn.style.cssText = 'position:fixed;left:50%;bottom:14px;transform:translateX(-50%);z-index:99999;border:0;border-radius:22px;padding:9px 20px;font:700 15px sans-serif;color:#fff;background:rgba(40,44,60,.88);box-shadow:0 4px 14px rgba(0,0,0,.25);cursor:pointer';
    ['pointerdown','pointerup','mousedown','touchstart'].forEach(t => btn.addEventListener(t, e => e.stopPropagation()));
    btn.addEventListener('click', e => { e.stopPropagation(); e.preventDefault(); location.reload(); });
    document.body.appendChild(btn);
  };
  const tryReload = () => {
    if(!found) return;
    if(busy()){ show(); setTimeout(tryReload, 10000); return; }
    if(Date.now() - last < IDLE){ setTimeout(tryReload, 5000); return; }
    location.reload();
  };
  const check = async () => {
    if(found || document.hidden) return;
    const t = await sig(); if(!t) return;
    if(tag0 === null){ tag0 = t; return; }
    if(t !== tag0){ found = true; tryReload(); }
  };
  check();
  setInterval(check, EVERY);
  document.addEventListener('visibilitychange', () => { if(!document.hidden){ found ? tryReload() : check(); } });
})();
