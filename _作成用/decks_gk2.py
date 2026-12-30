"""学年末考査まで ②（No.5）：②-1 三角比の表 の デッキ（2026-12-30、流れは 先生と 決めた 11ページ）
下の 説明欄（cbar）は 置かず、短い 吹き出し（BUB）だけ。表（右）と 問題（左）は いつも 同じ 場所。答えは 解答ページ（kaitou_nogk2.py）と 同じ"""

def add(decks):
    decks['2-1_三角比の表'] = ('②-1 三角比の表', D21)

D21 = r'''
const KK = GK + '　②-1';
const FNN = ['sin','cos','tan'];
const VALT = (f,d) => (f==='tan'&&d===90) ? '―' : (Math.round(Math[f](d*Math.PI/180)*1e4)/1e4).toFixed(4);   // 教科書の 表と 同じ（四捨五入 4けた）
/* 出す 番：a だけ＝その 番から ずっと、a,b＝a 番〜b 番の 前、a が 0 で b なし＝はじめから */
const AT = (a,b) => b!=null ? {c:' gwv', t:` data-wa="${a}" data-wb="${b}"`} : a ? {c:' sv', t:` data-s="${a}"`} : {c:'', t:''};
/* 表の 一部を 大きく：rows＝角度（null は「⋮」）、row／col＝帯、ring＝丸で 囲む、x＝× */
const TX = 474, TY = 24, CW = [120,188,188,188];
function TB(o){
  const HH=58, DH=30, n=o.rows.filter(r=>r!=null).length, m=o.rows.length-n+2, rh=Math.min(66, Math.floor((592-HH-m*DH)/n)), fs=Math.min(38, Math.round(rh*.66));
  let y=HH, h='', Y={};
  const dots=()=>{ h+=`<div class="tbd" style="top:${y}px;height:${DH}px">${CW.map(w=>`<span style="width:${w}px">⋮</span>`).join('')}</div>`; y+=DH; };
  dots();
  o.rows.forEach(r=>{ if(r==null) return dots(); Y[r]=y;
    h+=`<div class="tbr" style="top:${y}px;height:${rh}px;font-size:${fs}px"><span class="tba" style="width:${CW[0]}px">${r}°</span>${FNN.map((f,i)=>`<span style="width:${CW[i+1]}px">${VALT(f,r)}</span>`).join('')}</div>`; y+=rh; });
  dots();
  const X = f => f==='A' ? 0 : CW.slice(0, FNN.indexOf(f)+1).reduce((a,b)=>a+b,0), WW = f => f==='A' ? CW[0] : CW[1];
  let ov='';
  (o.row||[]).forEach(([r,a,b])=>{ const v=AT(a,b); ov+=`<div class="tbrow${v.c}"${v.t} style="top:${Y[r]}px;height:${rh}px"></div>`; });
  (o.col||[]).forEach(([f,a,b])=>{ const v=AT(a,b); ov+=`<div class="tbcol${v.c}"${v.t} style="left:${X(f)}px;width:${WW(f)}px"></div>`; });
  let rg='';
  (o.ring||[]).forEach(([r,f,a,b])=>{ const v=AT(a,b); rg+=`<div class="tbring${v.c}"${v.t} style="left:${X(f)+6}px;top:${Y[r]+2}px;width:${WW(f)-12}px;height:${rh-4}px"></div>`; });
  (o.no||[]).forEach(([r,f,a,b])=>{ const v=AT(a,b), w=WW(f); rg+=`<svg class="tbno${v.c}"${v.t} style="left:${X(f)}px;top:${Y[r]}px" width="${w}" height="${rh}"><path d="M${w/2-60} ${rh-10} L${w/2+60} 10 M${w/2-60} 10 L${w/2+60} ${rh-10}"/></svg>`; });
  return `<div class="tb" style="left:${TX}px;top:${TY}px;width:${CW.reduce((a,b)=>a+b,0)}px;height:${y}px">${ov}<div class="tbh" style="height:${HH}px"><span style="width:${CW[0]}px">A</span>${FNN.map((f,i)=>`<span style="width:${CW[i+1]}px">${FN(f)}A</span>`).join('')}</div>${h}${CW.slice(0,3).map((w,i)=>`<i class="tbv" style="left:${CW.slice(0,i+1).reduce((a,b)=>a+b,0)}px"></i>`).join('')}${rg}</div>`;
}
/* 表の 全体：lines＝特別角の 線（番）、box＝[[どちらの 半分, から, まで]]（小さい 図の「ここ」）、mini＝字を 出さない */
function FT(o){
  const W=o.w, rh=o.rh, HH=o.mini?10:34, H=HH+46*rh, hw=W/2-3, c=[.19,.27,.27,.27], cx=i=>hw*(c.slice(0,i).reduce((a,b)=>a+b,0));
  let s='';
  [0,1].forEach(k=>{ const x0=k*(W/2+3);
    s+=`<rect class="fth" x="${x0}" y="0" width="${hw}" height="${HH}"/>`;
    for(let i=0;i<46;i++){ const y=HH+i*rh, g=i===0?0:Math.ceil(i/5); if(g%2) s+=`<rect class="ftb" x="${x0}" y="${y}" width="${hw}" height="${rh+.4}"/>`;
      if(!o.mini){ const d=k*45+i; s+=`<text class="ftx b" x="${x0+cx(0)+hw*c[0]/2}" y="${y+rh*.8}">${d}°</text>`+FNN.map((f,j)=>`<text class="ftx" x="${x0+cx(j+1)+hw*c[1]/2}" y="${y+rh*.8}">${VALT(f,d)}</text>`).join(''); } }
    [1,2,3].forEach(i=>s+=`<line class="ftl" x1="${x0+cx(i)}" y1="0" x2="${x0+cx(i)}" y2="${H}"/>`);
    if(!o.mini) s+=`<text class="fthx it" x="${x0+hw*c[0]/2}" y="24">A</text>`+FNN.map((f,j)=>`<text class="fthx" x="${x0+cx(j+1)+hw*c[1]/2}" y="24">${f}<tspan class="it" dx="3">A</tspan></text>`).join('');
    s+=`<rect class="fte" x="${x0}" y="0" width="${hw}" height="${H}"/>`; });
  const hx=k=>k*(W/2+3);
  (o.band||[]).forEach(([w,a,b])=>{ const v=AT(a,b);     // 'A'＝角度の 列、'F'＝sin・cos・tan、'L'・'R'＝左半分・右半分
    const r = w==='A' ? [0,1].map(k=>[hx(k),hw*c[0]]) : w==='F' ? [0,1].map(k=>[hx(k)+cx(1),hw-cx(1)]) : [[hx(w==='R'?1:0),hw]];
    s+=r.map(([x,ww])=>`<rect class="ftband${v.c}"${v.t} x="${x}" y="0" width="${ww}" height="${H}"/>`).join(''); });
  if(o.lines!=null){ const v=AT(o.lines); s+=`<g class="${v.c}"${v.t}>`+[[0,0],[0,30],[0,45],[1,0],[1,15],[1,45]].map(([k,i])=>`<line class="ftsp" x1="${hx(k)}" x2="${hx(k)+hw}" y1="${HH+(i+.5)*rh}" y2="${HH+(i+.5)*rh}"/>`).join('')+'</g>'; }
  (o.box||[]).forEach(([k,a,b])=>{ s+=`<rect class="ftbox" x="${hx(k)-4}" y="${HH+a*rh-3}" width="${hw+8}" height="${(b-a+1)*rh+6}"/>`; });
  return `<svg class="ft${o.cls?' '+o.cls:''}" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" style="left:${o.x}px;top:${o.y}px">${s}</svg>`;
}
/* 「プリントの 表の ここ」：小さい 全体図 */
const HERE = box => `<div class="tbhere"><span>プリントの 表の ここ</span>${FT({x:0,y:34,w:240,rh:3.2,mini:true,box})}</div>`;
/* 左の 問題：[番号, 式の 左, 右, 答えが 出る 番（0＝はじめから）]。cur＝[[何番目, a, b]] の ▶ */
const QBX = (t,s) => { const v=AT(s); return `<span class="tqb"><span class="${v.c}"${v.t}>${t}</span></span>`; };
const QL = (rows, cur=[]) => `<div class="tql">${rows.map((r,i)=>`<div class="tqr">${cur.filter(c=>c[0]===i).map(c=>{ const v=AT(c[1],c[2]); return `<b class="tqc${v.c}"${v.t}>▶</b>`; }).join('')}<span class="tqn">${r[0]}</span>${r[1]}</div>`).join('')}</div>`;
const Q1 = (n,f,d,s) => [n, `${FN(f)}${d}° ＝ ${QBX(VALT(f,d),s)}`];             // 角度 → 値
const Q2 = (n,f,d,s) => [n, `${FN(f)}${QBX(d+'°',s)} ＝ ${VALT(f,d)}`];           // 値 → 角度
const Q3 = (n,f,d,s) => [n, `${FN(f)}A ＝ ${VALT(f,d)}<span class="tqa">A ＝ ${QBX(d+'°',s)}</span>`];
/* 吹き出し：一度に 1つ。[文, a, b]、q＝問いかけ */
const BUB = l => l.map(([t,a,b,q])=>{ const v=AT(a,b); return `<div class="tbub${q?' q':''}${v.c}"${v.t}>${t}</div>`; }).join('');
const PG = (hd, body, cls='') => `<div class="card abs dcard gkcard tcard ${cls}">${hd}${body}</div>`;
const EX = GHD('例2');
const RO = '<b class="c-row">', CO = '<b class="c-col">';

/* なぜ 表を 使うの */
const why = PG(GHD(`${SIN('59°')} の 値は？`),
  TRI({P:{A:[40,230],B:[300,80],C:[300,230]}, w:360, h:280, x:70, y:90, vx:false, sides:[['A','B','2','sha'],['B','C','1','tat'],['C','A','√3','yok']], angs:[{v:'A',lab:'30°',ld:66}], on:{sha:0,tat:0}})
  + `<div class="twhy a1" style="left:100px;top:400px">${SIN('30°')} ＝ ${FRC('1','2')}</div>`
  + TRI({P:{A:[100,280],B:[250,30],C:[250,280]}, w:360, h:320, x:650, y:50, cls:'w2', vx:false, sides:[['A','B','？','sha',28,'q'],['B','C','？','tat',28,'q'],['C','A','？','yok',28,'q']], angs:[{v:'A',lab:'59°',ld:60}], s:1})
  + `<div class="twhy a2 sv" data-s="1" style="left:700px;top:414px">${SIN('59°')} ＝ ？</div>`
  + `<div class="tbub free gwv" data-wa="2" data-wb="3" style="left:438px;top:110px">きれいな 長さに ならない</div>`
  + `<div class="twhyb lh" data-s="3">そこで <b>三角比の 表</b> を 使う</div>`, 'twhyc');

/* この 表を 使う（言うのは これだけ。細かい 見方は 言わない、先生の 指示 12/30） */
const how = PG(GHD('三角比の 表'),
  `<div class="thow">この 表を 使って<br><b>${FN('sin')}・${FN('cos')}・${FN('tan')}</b><br>を 求める</div>` + FT({x:474,y:24,w:684,rh:12.1}));

const R59 = [56,57,58,59,60,61,62], H59 = HERE([[1,11,17]]);
/* ⑴⑵⑶ は 1ページ（ページを 分けると 切りかえで ちらつく）。⑵⑶ は はじめから 行と 列が 交わった 形 → 次で 丸と 答え（先生の 指示 12/31） */
const e1 = PG(EX, QL([Q1('⑴','sin',59,3),Q1('⑵','cos',59,5),Q1('⑶','tan',59,7)], [[0,0,4],[1,4,6],[2,6]])
  + BUB([[`${RO}59°</b> の 行を 見る`,1,2],[`${CO}${FN('sin')}</b> の 列を 見る`,2,3],['交わった 所が 答え',3,4],[`${CO}${FN('cos')}</b> の 列`,4,6],[`${CO}${FN('tan')}</b> の 列`,6]]) + H59
  + TB({rows:R59, row:[[59,1]], col:[['sin',2,4],['cos',4,6],['tan',6]], ring:[[59,'sin',3,4],[59,'cos',5,6],[59,'tan',7]]}));
const e4 = PG(EX, QL([Q2('⑷','sin',12,3),Q2('⑸','cos',65,99),Q2('⑹','tan',51,99)], [[0,0]])
  + BUB([['こんどは 値 → 角度',0,1],[`${CO}${FN('sin')}</b> の 列を 下へ`,1,2],['0.2079 が あった！',2,3],['左へ もどって 角度',3]]) + HERE([[0,9,15]])
  + TB({rows:[9,10,11,12,13,14,15], row:[[12,3]], col:[['sin',1]], ring:[[12,'sin',2],[12,'A',3]]}));
const e5 = PG(EX, QL([Q2('⑷','sin',12,0),Q2('⑸','cos',65,3),Q2('⑹','tan',51,99)], [[1,0]])
  + BUB([['どちらの 0.4226？',1,2,1],[`${CO}${FN('cos')}</b> の 列だけを 見る`,2,3],['左へ もどって 角度',3]]) + HERE([[0,24,26],[1,19,21]])
  + TB({rows:[24,25,26,null,64,65,66], row:[[65,3]], col:[['cos',2]], ring:[[25,'sin',1,2],[65,'cos',1],[65,'A',3]], no:[[25,'sin',2]]}));
const e6 = PG(EX, QL([Q2('⑷','sin',12,0),Q2('⑸','cos',65,0),Q2('⑹','tan',51,2)], [[2,0]])
  + BUB([[`${CO}${FN('tan')}</b> の 列を 見る`,1,2],['左へ もどって 角度',2]]) + HERE([[1,3,9]])
  + TB({rows:[48,49,50,51,52,53,54], row:[[51,2]], col:[['tan',1]], ring:[[51,'tan',1],[51,'A',2]]}));

/* 注意：特別角 */
const cau = PG('', `<div class="tcau"><div class="tcauh">注意</div><div class="tcaub"><b>特別角では、<br>三角比の 表を 使わない！</b><p>特別角は 5個</p><div class="tcaur">${[0,30,45,60,90].map(d=>`<span class="tqb s"><span class="sv" data-s="2">${d}°</span></span>`).join('')}</div></div></div>`
  + `<div class="tbub cb gwv" style="top:476px;white-space:normal" data-wa="1" data-wb="2">プリントの 表で 線が ある 所</div>`
  + `<div class="tbub cb sv" style="top:476px" data-s="3">30°・45°・60° は<br>三角形の 比で！</div>`
  + FT({x:462,y:24,w:430,rh:12.1,lines:1,cls:'nar'})
  // 特別角の 直角三角形（はじめから 出して おく、先生の 指示 12/31）
  + TRI({cls:'k1', P:{A:[36,130],B:[192,40],C:[192,130]}, w:250, h:180, x:918, y:26, vx:false, sides:[['A','B','2','sha'],['B','C','1','tat'],['C','A','√3','yok']], angs:[{v:'A',lab:'30°',ld:56}]})
  + TRI({cls:'k2', P:{A:[56,150],B:[166,40],C:[166,150]}, w:250, h:196, x:918, y:210, vx:false, sides:[['A','B','√2','sha'],['B','C','1','tat'],['C','A','1','yok']], angs:[{v:'A',lab:'45°',ld:50}]})
  + TRI({cls:'k3', P:{A:[70,176],B:[160,20],C:[160,176]}, w:250, h:216, x:918, y:414, vx:false, sides:[['A','B','2','sha'],['B','C','√3','tat'],['C','A','1','yok']], angs:[{v:'A',lab:'60°',ld:46}]}));

/* プリント問題 */
const PA = `プリント問題②-1${UP('A')}`, PBH = `プリント問題②-1${UP('B')}`;
const prob = PG('', `<div class="tpr" style="left:40px"><div class="tph">◎${PA}</div><p>三角比の表を用いて、<br>次の三角比の値を答えよ。</p><div>⑴　${SIN('25°')}</div><div>⑵　${COS('73°')}</div><div>⑶　${TAN('62°')}</div></div>`
  + `<div class="tpr b2" style="left:612px"><div class="tph">◎${PBH}</div><p>A が鋭角のとき、三角比の表を<br>用いて、次のような A を求めよ。</p><div>⑴　${SIN()} ＝ 0.9455</div><div>⑵　${COS()} ＝ 0.6157</div><div>⑶　${TAN()} ＝ 0.2493</div></div>`);
const pa = PG(ptag(PA), QL([Q1('⑴','sin',25,2),Q1('⑵','cos',73,4),Q1('⑶','tan',62,6)], [[0,0,3],[1,3,5],[2,5]])
  + BUB([[`${RO}25°</b> の 行、${CO}${FN('sin')}</b> の 列`,1,3],[`${RO}73°</b> の 行、${CO}${FN('cos')}</b> の 列`,3,5],[`${RO}62°</b> の 行、${CO}${FN('tan')}</b> の 列`,5]]) + HERE([[0,25,26],[1,16,17],[1,28,29]])
  + TB({rows:[25,26,null,61,62,null,73,74], row:[[25,1,3],[73,3,5],[62,5]], col:[['sin',1,3],['cos',3,5],['tan',5]], ring:[[25,'sin',2,3],[73,'cos',4,5],[62,'tan',6]]}), 'tprob');
const pb = PG(ptag(PBH), QL([Q3('⑴','sin',71,2),Q3('⑵','cos',52,4),Q3('⑶','tan',14,6)], [[0,0,3],[1,3,5],[2,5]])
  + BUB([[`${CO}${FN('sin')}</b> の 列で 0.9455`,1,3],[`${FN('sin')} の 列の 0.6157 では ない`,3,5],[`${CO}${FN('tan')}</b> の 列で 0.2493`,5]]) + HERE([[0,13,14],[0,38,38],[1,6,7],[1,26,27]])
  + TB({rows:[13,14,null,38,null,51,52,null,71,72], row:[[71,2,3],[52,4,5],[14,6]], col:[['sin',1,3],['cos',3,5],['tan',5]], ring:[[71,'sin',1,3],[71,'A',2,3],[52,'cos',3,5],[52,'A',4,5],[14,'tan',5],[14,'A',6]], no:[[38,'sin',3,5]]}), 'tprob q3');

const DECK = {title:'②-1 三角比の表', pages:[
  {name:'表紙', html:coverF(KK, '三角比の<span class="mk">表</span>', '角度 → 三角比の 値', '三角比の 値 → 角度', fpol(SIN('59°'), '0.8572', '表を 使う'), '行と 列で 読み取る')},
  {name:'表を 使う わけ', html:why}, {name:'三角比の 表', html:how},
  {name:'例2 ⑴⑵⑶', html:e1}, {name:'例2 ⑷', html:e4}, {name:'例2 ⑸', html:e5}, {name:'例2 ⑹', html:e6},
  {name:'注意：特別角', html:cau}, {name:'プリント問題②-1', html:prob}, {name:'②-1A 答え合わせ', html:pa}, {name:'②-1B 答え合わせ', html:pb}
]};
'''
