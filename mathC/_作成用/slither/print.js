/* 印刷用の ページを 組み立てる（make_pdf.py が print.html に 入れる） */
(function(){
var out=document.getElementById('out');
function page(inner){ var d=document.createElement('div'); d.className='page'; d.innerHTML=inner; out.appendChild(d); return d; }
function hd(lv,st){
  return '<div class="hd"><span class="badge">数学C</span><span class="ttl">スリザーリンク</span>'+(lv?'<span class="lv">'+lv+'</span>':'')+(st?'<span class="st">'+st+'</span>':'')+
    (MODE==='mondai'?'<span class="name"><span class="w1">組</span><span class="w2">番</span><span class="w3">氏名</span></span>':'')+'</div>';
}
function svgHTML(o,w){ var s=document.createElementNS('http://www.w3.org/2000/svg','svg'); s.setAttribute('class','bd'); draw(s,o); if(w)s.setAttribute('width',w); return s.outerHTML; }
function resize(html,w){ var d=document.createElement('div'); d.innerHTML=html; var s=d.querySelector('svg'); if(s){ s.setAttribute('width',w); s.removeAttribute('height'); } return d.innerHTML; }
var pn=0; function foot(p){ pn++; p.insertAdjacentHTML('beforeend','<div class="pno">'+pn+'</div>'); }

if(MODE==='mondai'){
  /* 例題の 各 STEP を 写す */
  var steps=[], nx=document.getElementById('exNext');
  for(var i=0;i<12;i++){ steps.push({b:document.getElementById('exBoard').innerHTML,t:document.getElementById('exTxt').innerHTML,no:document.getElementById('exNo').textContent}); if(nx.disabled)break; nx.click(); }
  /* 1枚目：ルールと 例題 */
  var ng=[].map.call(document.getElementById('figNG').children,function(f){ var c=f.cloneNode(true); var s=c.querySelector('svg'); s.setAttribute('width',Math.min(+s.getAttribute('width'),120)); return c.outerHTML; }).join('');
  var p=page(hd('ルールと例題')+
    '<h2>ルール</h2><div class="rules"><ol>'+
    '<li>となりあう点（たて・よこ）を線でつないで、<b class="k">1本の輪</b>（ループ）を作ります。<small>輪は 1つだけ。とちゅうで切れてはいけません。</small></li>'+
    '<li>数字は、そのマスの<b class="k">まわり 4辺のうち、線を引く本数</b>です。<small>数字のないマスは何本でもかまいません（0〜3本）。</small></li>'+
    '<li>線は<b class="k">枝分かれ・交差しません</b>。<small>どの点も、線は 0本か 2本です。</small></li>'+
    '</ol>'+resize(document.getElementById('figRule').innerHTML,190)+'</div>'+
    '<div class="figs">'+ng+'</div>'+
    '<h2>書き方</h2><p>線は鉛筆で、点と点を結んで引きます。「ここは線が入らない」と決まった辺には、小さく <b class="k">×</b> を書いておくと考えやすくなります。消しゴムを使ってかまいません。</p>'+
    '<h2>例題　やってみましょう</h2><div class="exwrap"><div class="box">'+svgHTML({R:3,C:3,clues:[[0,0,-1],[1,-1,3],[3,-1,2]],st:[],size:64},250)+'</div>'+
    '<div><p>まず <b class="k">0</b> のまわりに × を書きます。</p><p>次に、×で囲まれて「出口が 1つしかない点」をさがします。そこに線を引くと行き止まりになるので、その辺も × です。</p><p>このように、<b class="k">どの線も理由をつけて</b>決めていきます。</p><p style="color:var(--muted)">→ 解き方は次のページ</p></div></div>');
  foot(p);
  /* 2枚目：例題の 解き方 */
  var h='';
  steps.slice(1).forEach(function(s,i){ h+='<div class="step"><div class="no">STEP '+(i+1)+'</div>'+resize(s.b,150)+'<div class="tx">'+s.t+'</div></div>'; });
  p=page(hd('例題の解き方')+'<p class="lead" style="margin-top:0">オレンジ＝その STEP で決まった線・×。○＝注目する点、色のついたマス＝注目する数字。</p><div class="steps">'+h+'</div>'); foot(p);
  /* 3枚目：コツ */
  var t=[].map.call(document.getElementById('tipList').children,function(x){ var c=x.cloneNode(true); [].forEach.call(c.querySelectorAll('svg'),function(s){ s.setAttribute('width',Math.round(+s.getAttribute('width')*0.82)); }); return '<div class="tip">'+c.innerHTML+'</div>'; }).join('');
  p=page(hd('コツ（よく使う形）')+'<p class="lead" style="margin-top:0">左の形を見つけたら、右のようにすぐ決まります（オレンジ＝決まるところ）。なぜそうなるか、ルールから説明してみましょう。</p><div class="tips">'+t+'</div>'); foot(p);
  /* 問題 */
  LEVELS.forEach(function(L){
    var ps=PUZ.filter(function(q){return q.name===L.id;});
    for(var a=0;a<ps.length;a+=L.per){
      var chunk=ps.slice(a,a+L.per), rows=Math.ceil(L.per/L.cols);
      var g='<div class="grid" style="grid-template-columns:repeat('+L.cols+',minmax(0,1fr));grid-template-rows:repeat('+rows+',minmax(0,1fr))">';
      chunk.forEach(function(q,j){ g+='<div class="pb"><div class="lab">'+L.id+' '+(a+j+1)+'<small>'+q.R+'×'+q.C+'</small></div><div class="chk"></div>'+svgHTML({R:q.R,C:q.C,clues:q.clues,st:[],size:L.cell})+'</div>'; });
      g+='</div>';
      p=page(hd(L.id+'　'+(a+1)+'〜'+(a+chunk.length),'★'.repeat(L.stars))+(a===0?'<p class="lead">'+L.note+'</p>':'')+g); foot(p);
    }
  });
} else {
  /* 解答：流しこみ（1枚目だけ 見出し） */
  var h2=hd('解答');
  LEVELS.forEach(function(L){
    var ps=PUZ.filter(function(q){return q.name===L.id;});
    h2+='<h2>'+L.id+'　<span style="color:var(--hi)">'+'★'.repeat(L.stars)+'</span></h2><div class="agrid'+(L.acols===3?' c3':'')+'">';
    ps.forEach(function(q,j){ h2+='<div class="ab"><div class="lab">'+L.id+' '+(j+1)+'</div>'+svgHTML({R:q.R,C:q.C,clues:q.clues,st:q.sol,size:L.acell})+'</div>'; });
    h2+='</div>';
  });
  document.head.insertAdjacentHTML('beforeend','<style>@page{margin:10mm 12mm} .ab{break-inside:avoid} h2{break-after:avoid}</style>');
  out.innerHTML=h2;
}
document.body.dataset.ready='1';
})();
