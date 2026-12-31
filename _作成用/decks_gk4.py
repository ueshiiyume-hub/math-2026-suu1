"""学年末考査まで ④（No.9）：④-1 三角比の相互関係 の デッキ（2026-12-31）
**いちばん 大事な こと＝分数の 上と 下は 三角形の 辺の 長さ**。三角比 1つ → 三角形を かく → 三平方の定理で 残りの 辺 → 残りの 三角比 2つ（公式で 解く ④-2・④-3 は 付録）。
例題4 は プリントの 枠と 同じ 形（FRM、座標は プリントの pdf の pt）。大事な ところは ③-1 と 同じ ように、その 番だけ 出す（N4・B4）。答えは 解答ページ（kaitou_nogk4.py）と 同じ"""
from decks_gk3 import COMMON, END

def add(decks):
    decks['4-1_三角比の相互関係'] = ('④-1 三角比の相互関係', COMMON + D41 + END)

D41 = r'''
const KK = GK + '　④-1', X = '<i class="v">x</i>', FA = f => `${FN(f)}${UP('<i class="v">A</i>')}`;
const DF = f => { const D=DEFS.find(x=>x[0]===f); return `${FA(f)} ＝ ${CF(f,ROLE[D[1]],ROLE[D[2]],1)}`; };
/* その 番だけ 出す もの：N4＝目標・操作（白い 札）、B4＝いちばん 大事な こと（黄色い 札） */
const N4 = (a,b,t,x,y,c='') => W1(a,b,t,`left:${x}px;top:${y}px`,'n4 '+c), B4 = (a,b,t,x,y,c='') => W1(a,b,t,`left:${x}px;top:${y}px`,'n4 box '+c);
/* 例題4：プリントの 枠。p＝1 前半（三角形）、2 後半（計算） */
const EX4 = p => { const K=2.08, ox=56, oy=150, q=n=>p===2?0:n, r=n=>p===2?n:99;
  const L=FRM('fm4',ox,oy,K,f=>{ const R=(x0,y0,x1,y1)=>`left:${f.px(x0-ox)}px;top:${f.px(y0-oy)}px;width:${f.px(x1-x0)}px;height:${f.px(y1-y0)}px`;
    const FBx=(...a)=>f.FB(...a).replace('<i class="now gwv" data-wa="0" data-wb="1"></i>',''), AW=(y,c,n)=>`<svg class="aw4" style="left:${f.px(143-ox)}px;top:${f.px(y-oy)}px" width="38" height="16" viewBox="0 0 42 16"><path d="M42 8H12" stroke="${c}" stroke-width="3"/><path d="M14 1L0 8L14 15Z" fill="${c}"/></svg>`;
    const num=(x,y,t,n,dx,dy)=>`<div class="nm4 lh" data-s="${n}" style="left:${f.px(x-ox)}px;top:${f.px(y-oy)}px">${n?MV(t,dx,dy,.2):t}</div>`;   // 後半（n＝0）は はじめから 止めて 置く
    return `<div class="bg4" style="${R(64.8,152.8,202.7,203.2)}"></div><div class="fr4" style="${R(237.4,183.8,518.8,395.5)}"></div>`
    + `<div class="gv4" style="left:${f.px(77-ox)}px;top:${f.px(155-oy)}px">${FA('sin')} ＝ <span class="ufr n"><span class="uw">4</span><i></i><span class="uw">5</span></span></div>` + AW(167.7,'#9bbb59') + AW(181.5,'#c00000')
    + FBx([164.3,154.8,185.8,176.3],'c-tat',q(2),'縦') + FBx([164.3,179.8,185.8,201.3],'c-sha',q(2),'斜') + f.AR(134.4,207)
    + FTRI(f,[113.2,309],[166.9,236.3],{},{sha:q(3),tat:q(3),yok:q(4)}).replace(/(<text class="gvx" x="[\d.]+" y=")([\d.]+)(">C)/,(_,a,y,c)=>a+(y-10)+c) + num(122.5,264,'5',q(3),0,-126) + num(174.5,268,'4',q(3),-106,-196)
    + `<div class="fb c-an3" style="${R(130.9,312.3,153.9,335.3)}">${p===2?`<span class="gwv" data-wa="0" data-wb="9">${X}</span><span class="xab lh" data-s="9">${MV('3',440,85,.2)}</span><i class="now gwv" data-wa="9" data-wb="10"></i>`:`<span class="lh" data-s="4">${X}</span><i class="now gwv" data-wa="4" data-wb="5"></i>`}</div>`
    + f.AR(134.4,341.5) + `<svg class="ra4" style="left:${f.px(171-ox)}px;top:${f.px(317.5-oy)}px" width="${f.px(59.2)}" height="${f.px(19.5)}" viewBox="0 0 59.2 19.5"><path d="M0 4.5H40V0L59.2 9.75L40 19.5V15H0Z" fill="#aae4c6"/></svg>`
    + `<div class="gv4 s" style="left:${f.px(61-ox)}px;top:${f.px(367-oy)}px">${FA('cos')} ＝</div><div class="gv4 s" style="left:${f.px(147-ox)}px;top:${f.px(367-oy)}px">${FA('tan')} ＝</div>`
    + f.FB([99.8,360.3,134.4,402.8],'c-an f4',r(10),FRC(MV('3',12,-88,.2),MV('5',20,-240,.6))) + f.FB([185.4,360.3,219.9,402.8],'c-an f4',r(11),FRC(MV('4',-40,-220,.2),MV('3',-160,-140,.6)))
    + f.FB([291.4,199.8,425.4,228.2],'c-bl bd',r(2),['5²',`${X}² ＋ 4²`],334.5) + f.FB([250.9,232.3,384.9,260.7],'c-bl',r(4),[`25${MV(' − 16',190,-66,.4,'#e07b00')}`,`${X}²`],334.5)
    + f.FB([291.4,263.3,385.4,291.7],'c-bl',r(5),['9',`${X}²`],334.5) + f.FB([291.4,294.3,385.4,322.6],'c-bl',r(6),[MV(`${X}²`,96,-64,.5,'#e07b00'),MV('9',-96,-64,.5,'#2a8bd0')],334.5) + f.AR(330,327)
    + f.FB([291.4,345.3,385.4,373.6],'c-yok',r(8),[X,'3'],334.5)
    + `<div class="gm4" style="${R(409.9,315.3,515,358)}"><small>厳密には</small><span>${X}² ＝ 9<br>${X} ＝ ±3<br>${X} ＞ 0 より　${X} ＝ 3</span></div>`; });
  const T = p===1
    ? N4(1,3,'4 と 5 は 何の 長さ？',440,130,'goal l') + N4(2,3,DF('sin'),440,226,'l')
      + B4(3,4,'分数の <b>上と 下</b> は<br><b>辺の 長さ</b>',440,160,'xl') + N4(4,5,`残った <b>横</b> を ${X} と おく`,440,170,'l')
      + B4(5,6,'問題では、三角形が ない<br>→ <b>自分で 三角形を かく！</b>',440,160,'xl')
    : N4(1,3,`${X} を 求めたい`,812,150,'goal') + N4(2,3,`→ <b>三平方の定理</b><br>${CH('sha')}² ＝ ${CH('yok')}² ＋ ${CH('tat')}²`,812,238)
      + N4(3,5,`${X}² だけに したい`,812,204,'goal') + N4(4,5,'→ <b>16 を 左へ</b><br>　 ＋ が <b>−</b> に 変わる',812,292)
      + N4(6,7,'<b>左右を 入れかえる</b>',812,300) + N4(7,9,'2乗して 9 に なる 数は？',812,336,'goal') + N4(8,9,'長さだから <b>プラス</b> だけ',812,546)
      + N4(9,10,'図に もどって、<b>3 を 入れる</b>',440,520) + N4(10,11,DF('cos'),440,510,'l') + N4(11,12,DF('tan'),440,510,'l')
      + B4(12,13,'1つ わかれば<br><b>残りの 2つ</b> も 求められた！',440,462,'xl');
  return PG(`<div class="uh h4">例題4　${FA('sin')} ＝ ${FRC('4','5')} のとき、${FA('cos')} と ${FA('tan')} の 値<small>鋭角 ＝ 90°より 小さい 角</small></div>`, L+T, 'uex4'); };
/* 今回の ポイント */
const PT4 = PG('', `<div class="ukey pt">${FN('sin')}・${FN('cos')}・${FN('tan')} は、<b>1つ</b> わかれば <b>残りの 2つ</b> も 求められる</div>` + (()=>{
  const T=(on,s)=>TRI({cls:'rt4',P:{A:[30,170],B:[180,50],C:[180,170]},w:225,h:215,x:0,y:0,vx:false,sides:[['A','B','','sha'],['B','C','','tat'],['C','A','','yok']],angs:[{v:'A'}],on,tags:on,td:28});
  const st=[['1つ わかる',`<em>${FA('sin')}</em>`],['三角形を かく',T({sha:0,tat:0})],['残りの 辺',T({sha:0,tat:0,yok:0})],['残りの 2つ',`<em>${FA('cos')}<br>${FA('tan')}</em>`]];
  return `<div class="fl4">${st.map(([h,b],i)=>`${i?`<div class="fa4 lh" data-s="${i+1}">➜</div>`:''}<div class="fc4 lh" data-s="${i+1}"><h4>${h}</h4><div>${b}</div>${i===2?'<small>三平方の定理</small>':''}</div>`).join('')}</div>`; })());
/* 問：1問 1ページ。g＝[三角比, 上, 下]、P＝三角形、S＝辺の 文字、xr＝x の 辺、eq＝4行、an＝答え 2つ、t＝その 番だけの 札 */
const QS = o => { const [gf,gn,gd]=o.g, D=DEFS.find(x=>x[0]===gf), nm={sha:'斜',tat:'縦',yok:'横'};
  const chot=[[gf,1,3],[o.an[0][0],7,8],[o.an[1][0],8,9]];
  const cards=`<div class="ucards c4">${DEFS.map(([n,a,b])=>`<div class="ucard">${FN(n)}A ＝ <span class="ufr"><span class="uw">${ROLE[a]}</span><i></i><span class="uw">${ROLE[b]}</span></span>${chot.filter(c=>c[0]===n).map(c=>`<i class="chot gwv" data-wa="${c[1]}" data-wb="${c[2]}"></i>`).join('')}</div>`).join('')}</div>`;
  const on={[D[1]]:0,[D[2]]:0,[o.xr]:0};
  const tri=TRI({cls:'q4 sv" data-s="2',P:o.P,w:470,h:330,x:10,y:200,vd:22,td:62,sides:[['A','B','sha'],['B','C','tat'],['C','A','yok']].flatMap(([a,b,k])=> o.xr===k ? [[a,b,'x',k,30,'q gwv" data-wa="0" data-wb="6'],[a,b,o.eq[3][1],'',30,'q sv" data-s="6']] : [[a,b,o.S[k],k,30]]),angs:[{v:'A'}],on,tags:on,tdr:{tat:72,yok:70,sha:78}});
  const gv=`<div class="gq4"><span>${FA(gf)} ＝</span> <span class="ufr n"><span class="uw uw-${D[1]}" data-o="1">${gn}</span><i></i><span class="uw uw-${D[2]}" data-o="1">${gd}</span></span><span class="gn4 sv" data-s="1"><b>← ${CH(D[1])}</b><b>← ${CH(D[2])}</b></span></div>`;
  return PG(ptag('プリント問題④-1')+`<div class="uh p">${o.n}　${FA(o.an[0][0])} と ${FA(o.an[1][0])} の 値</div>`, gv + cards + tri
    + `<div class="ueq e4">${o.eq.map((r,i)=>`<div class="ur lh${i===3?' z':''}" data-s="${i+3}"><span class="ul">${r[0]}</span><span>＝</span><span class="uv">${r[1]}</span></div>`).join('')}</div>`
    + `<div class="an4">${o.an.map(([f,n,d],i)=>`<div class="lh" data-s="${7+i}">${FA(f)} ＝ <span class="uans">${FRC(n,d)}</span></div>`).join('')}</div>`
    + B4(0,1,'まず <b>三角形を かく</b>',60,330,'xl') + o.t, 'uq4'); };
const XX = `${X}²`, NX = 866;
const q1 = QS({n:'⑴',g:['sin','3','5'],P:{A:[60,250],B:[330,60],C:[330,250]},S:{sha:'5',tat:'3',yok:'x'},xr:'yok',eq:[['5²',`${XX} ＋ 3²`],['25 − 9',XX],[XX,'16'],[X,'4']],an:[['cos','4','5'],['tan','3','4']],
  t:N4(3,4,`${CH('sha')}² ＝ ${CH('yok')}² ＋ ${CH('tat')}²`,NX,216) + N4(4,5,'9 を 左へ<br>→ <b>引き算</b>',NX,266) + N4(5,6,'左右を 入れかえる',NX,350) + N4(6,7,`${X} ＞ 0 だから <b>4</b>`,NX,414)});
const q2 = QS({n:'⑵',g:['cos','2',SQ(5)],P:{A:[40,250],B:[350,95],C:[350,250]},S:{sha:'√5',tat:'x',yok:'2'},xr:'tat',eq:[[`(${SQ(5)})²`,`2² ＋ ${XX}`],['5 − 4',XX],[XX,'1'],[X,'1']],an:[['sin','1',SQ(5)],['tan','1','2']],
  t:N4(3,4,`${CH('sha')}² ＝ ${CH('yok')}² ＋ ${CH('tat')}²`,NX,216) + B4(4,5,`(${SQ(5)})² ＝ <b>5</b><br>2乗で √ が とれる`,NX,240) + N4(5,6,'左右を 入れかえる',NX,350) + N4(6,7,`${X} ＞ 0 だから <b>1</b>`,NX,414)});
const q3 = QS({n:'⑶',g:['tan','3','4'],P:{A:[60,250],B:[330,48],C:[330,250]},S:{sha:'x',tat:'3',yok:'4'},xr:'sha',eq:[[XX,'4² ＋ 3²'],['','16 ＋ 9'],['','25'],[X,'5']],an:[['sin','3','5'],['cos','4','5']],
  t:N4(3,4,`${CH('sha')}² ＝ ${CH('yok')}² ＋ ${CH('tat')}²`,NX,216) + B4(4,5,`今度は <b>斜め</b> が ${X}<br>→ <b>足し算</b> の まま`,NX,250) + N4(6,7,`${X} ＞ 0 だから <b>5</b>`,NX,414)});
const TODO = rows => `<div class="tdh">今から <b>やること</b></div><div class="tdl">${rows.map(([t,sub,items],i)=>`<div class="tdr lh" data-s="${i+1}"><i>${i+1}</i><div class="tdt">${t}${sub?`<small>${sub}</small>`:''}</div>${items.length?`<div class="tdc">${items.map(([n,m])=>`<div><b>${n}</b><span>${m}</span></div>`).join('')}</div>`:''}</div>`).join('')}</div>`;
const todo = PG('', TODO([['プリントの続き',UP('No.9'),[['④-1 ⑴',`${FN('sin')} から`],['④-1 ⑵',`${FN('cos')} から`],['④-1 ⑶',`${FN('tan')} から`]]],['演習プリント','<em>あとで 提出</em>',[['演習11','三角比の相互関係']]],['問題集','',[]]]));
/* もう1つの 解き方（先生の 指示 12/31）：相互関係の公式は 付録 No.2。だれが やるか → どの プリントか */
const SQF = f => `${FN(f)}²${UP('<i class="v">A</i>')}`;
const furo = PG('', `<div class="tdh">もう1つの 解き方　<b>相互関係の公式</b></div>
  <div class="ff4"><div><b>①</b>${FA('tan')} ＝ ${FRC(FA('sin'),FA('cos'))}</div><div><b>②</b><span>${SQF('sin')} ＋ ${SQF('cos')} ＝ 1</span></div><div><b>③</b><span>1 ＋ ${SQF('tan')} ＝ ${FRC('1',SQF('cos'))}</span></div></div>
  <div class="fw4"><div class="lh" data-s="1"><span><b>理系</b>で 大学に 進学したい人</span><i>➜</i><em>必ず やる！</em></div><div class="lh" data-s="2"><span><b>看護・情報系</b>などに 進みたい人</span><i>➜</i><em class="b">やっておいた方が いい</em></div></div>
  <div class="fk4 lh" data-s="3"><span class="hr">付録</span><b>${UP('No.2')}</b><span>④-2　三角比の相互関係の公式</span><small>を 進めよう</small></div>`, 'ufuro');
DECK = {title:'④-1 三角比の相互関係', pages:[
  {name:'表紙', html:coverF(KK, '三角比の <span class="mk">相互関係</span>', '1つ わかれば、残りの 2つも わかる', '三角形を かいて 求める', fpol(FN('sin'), `${FN('cos')}・${FN('tan')}`, '三角形を かく'), '残りの 2つを 求める')},
  {name:'今回の ポイント', html:PT4}, {name:'例題4 三角形を かく', html:EX4(1)}, {name:'例題4 計算', html:EX4(2)}, {name:'もう1つの 解き方（付録）', html:furo}, {name:'今から やること', html:todo},
  {name:'④-1 ⑴', html:q1}, {name:'④-1 ⑵', html:q2}, {name:'④-1 ⑶', html:q3}
]};
'''
