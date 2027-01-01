"""学年末考査まで ①（No.1〜4）：①-1 三角比、①-2 三平方の定理、①-3・①-4 特別角の三角比 の デッキ（2026-12-10）
build_gakunen.py が 読みこむ。部品は gakunen.js（TRI・ROWS・BOX・DEF・SEGARR など）"""

def add(decks):
    decks['1-1_三角比'] = ('①-1 三角比', D11)
    decks['1-2_三平方の定理'] = ('①-2 三平方の定理', D12)
    decks['1-3_特別角の三角比'] = ('①-3・①-4 特別角の三角比', D13)

# 共通：標準の 向き（A 左下・C 右下・B 上）の 3：4：5 の 三角形
COMMON = r'''
const STD = {A:[50,300], B:[410,30], C:[410,300]};
const POL1 = fpol(`${SIN()} ＝ ？`, FRC('縦','斜'), '辺の 比');
/* プリント問題の 1問（向きが ちがう ときは 左に プリントの 向き → 右に そろえた 向き） */
function QS(o){
  const R = !!o.std, b = R ? 1 : 0;
  const T = R ? o.std : o.orig;
  const hl = [['tat',b+1,b+3],['sha',b+1,b+3],['yok',b+3,b+5],['sha',b+3,b+5],['tat',b+5,b+7],['yok',b+5,b+7]];
  let fig = '';
  if(R){
    fig += TRI(Object.assign({}, o.orig, {x:o.orig.x||10, y:o.orig.y||70}));
    fig += TURN(o.tx||300, o.ty||170, 1);
    fig += TRI(Object.assign({}, T, {s:1, tags:{sha:1,tat:1,yok:1}, hl}));
  } else {
    fig += TRI(Object.assign({}, T, {tags:{sha:0,tat:0,yok:0}, hl}));
  }
  const L = o.L, A = o.ans;
  const rows = ROWS([[SIN(), BOX(A[0], b+2, A[0].includes('＝')?'wide':'')], [COS(), BOX(A[1], b+4, A[1].includes('＝')?'wide':'')], [TAN(), BOX(A[2], b+6, A[2].includes('＝')?'wide':'')]], {x:o.rx||(R?760:640), y:30, gap:22, fs:o.fs||40});
  const nt = o.notes || [];
  const cms = [
    `${o.no}　${SIN()}・${COS()}・${TAN()} を 求めよう。　` + (R ? `着目する 角 A と 直角が 下に ない ので、まず <b>向きを そろえる</b>。` : `角 A と 直角が 下に ある。　この 向きの まま 読める！`),
    ...(R ? [`A と 直角（C）を 下に した。　直角の 向かいが <b>斜</b>、A の 向かいが <b>縦</b>、のこりが <b>横</b>。`] : []),
    `${SIN()} は <b>${FRC('縦','斜')}</b>。　縦は ${L.tat}、斜は ${L.sha}。`,
    `${SIN()} ＝ ${A[0]}。${nt[0]||''}`,
    `${COS()} は <b>${FRC('横','斜')}</b>。　横は ${L.yok}、斜は ${L.sha}。`,
    `${COS()} ＝ ${A[1]}。${nt[1]||''}`,
    `${TAN()} は <b>${FRC('縦','横')}</b>。　縦は ${L.tat}、横は ${L.yok}。`,
    `${TAN()} ＝ ${A[2]}。${nt[2]||''}　<b>完成！</b>`];
  return GSL(ptag(o.tag) + fig + rows, cms);
}
'''

D11 = COMMON + r'''
const KK = GK + '　①-1';
/* なぜ「比」？：角 A が 同じ なら 大きさが ちがっても 縦÷斜 は 同じ */
const gt1 = TRI({P:{A:[20,170],B:[156,68],C:[156,170]}, w:200, h:200, x:40, y:130, sides:[['A','B','5','sha'],['B','C','3','tat'],['C','A','4','yok']], angs:[{v:'A'}], on:{tat:1,sha:1}, vx:false, ld:24});
const gt2 = TRI({P:{A:[20,230],B:[224,77],C:[224,230]}, w:260, h:260, x:290, y:70, sides:[['A','B','10','sha'],['B','C','6','tat'],['C','A','8','yok']], angs:[{v:'A'}], on:{tat:1,sha:1}, vx:false, ld:24});
const gt3 = TRI({P:{A:[20,290],B:[292,86],C:[292,290]}, w:320, h:320, x:610, y:10, sides:[['A','B','15','sha'],['B','C','9','tat'],['C','A','12','yok']], angs:[{v:'A'}], on:{tat:1,sha:1}, vx:false, ld:24});
const gwhy = GSL(GHD('参考：角 A が 同じ 直角三角形') + gt1 + gt2 + gt3
  + NOTE(`${FRC('3','5')}`, 2, 'left:118px;top:338px;font-size:34px')
  + NOTE(`${FRC('6','10')} ＝ ${FRC('3','5')}`, 2, 'left:352px;top:338px;font-size:34px')
  + NOTE(`${FRC('9','15')} ＝ ${FRC('3','5')}`, 2, 'left:712px;top:338px;font-size:34px')
  + NOTE(`角 A が 決まれば<br>${FRC('縦','斜')} は <b>決まる</b>`, 3, 'left:950px;top:150px;font-size:30px;line-height:1.6')
  + NOTE(`この 比 ＝ <b>三角比</b>`, 4, 'left:950px;top:330px;font-size:30px'), [
  `<b>参考</b>：なぜ 「比」 なの？　角 A の 大きさが <b>同じ</b> 直角三角形を 3つ 並べたよ。　大きさは ちがう。`,
  `どれも <b>縦</b> と <b>斜</b> に 注目しよう。`,
  `${FRC('縦','斜')} を 計算すると…　${FRC('3','5')}、${FRC('6','10')}、${FRC('9','15')}。　約分すると <b>全部 ${FRC('3','5')}</b>！`,
  `三角形を 大きく しても 比は 変わらない。　つまり <b>角 A が 決まれば 比が 決まる</b>。`,
  `この 「角で 決まる 辺の 比」 に 名前を つけたのが <b>三角比</b>。`]);

/* 辺の 呼び方 */
const gnames = GSL(GHD('辺の 呼び方')
  + TRI({P:STD, x:40, y:70, sides:[['A','B','','sha'],['B','C','','tat'],['C','A','','yok']], angs:[{v:'A', lab:'A'}], tags:{sha:1,tat:2,yok:3}, on:{sha:1,tat:2,yok:3}})
  + `<div class="gpan" style="left:640px;top:70px;gap:34px;font-size:34px">
      <div class="grw" data-s="1"><span class="ctag ct-sha">斜</span><span>直角の 向かい（いちばん 長い）</span></div>
      <div class="grw" data-s="2"><span class="ctag ct-tat">縦</span><span>角 A の 向かい</span></div>
      <div class="grw" data-s="3"><span class="ctag ct-yok">横</span><span>角 A と 直角の 間</span></div>
      <div class="grw" data-s="4" style="font-size:30px;margin-top:16px"><span>着目する 角 と 直角 を <b style="color:var(--accent)">下</b> に して 見る</span></div></div>`, [
  `ここで 辺の 呼び方を 確認しよう。　着目する 角は <b>A</b>。`,
  `<b>斜</b>：直角の 向かいの 辺。　いちばん 長い 辺 だよ。`,
  `<b>縦</b>：着目する 角 A の 向かいの 辺。`,
  `<b>横</b>：のこりの 辺。　角 A と 直角の 間に ある。`,
  `見る ときは、<b>着目する 角 と 直角 を 下</b> に そろえる。　そう すれば 縦・横 が その まま たて・よこ に 見える。`]);

/* 定義 */
const gdefs = GSL(GHD('三角比の 定義')
  + TRI({P:STD, x:40, y:70, sides:[['A','B','','sha'],['B','C','','tat'],['C','A','','yok']], angs:[{v:'A', lab:'A'}], tags:{sha:0,tat:0,yok:0},
         hl:[['tat',1,2],['sha',1,2],['yok',2,3],['sha',2,3],['tat',3,4],['yok',3,4]]})
  + ROWS([[SIN(), DEF('縦','斜',1,1,'tat','sha')], [COS(), DEF('横','斜',2,2,'yok','sha')], [TAN(), DEF('縦','横',3,3,'tat','yok')]], {x:640, y:12, gap:14, fs:42})
  + NOTE(`よく 使う ので <b>名前</b> を つけた（便利）`, 4, 'left:66px;top:84px;font-size:20px')
  + `<div class="gmust lh" data-s="5"></div><div class="gstamp lh" data-s="5">この３つは<br><b>絶対に<br>暗記！</b></div>`, [
  `プリントの 色の 枠に 書きこもう。　3つの 三角比 ${SIN()}・${COS()}・${TAN()} は、辺の <b>比</b>（わり算）で 決める。`,
  `${SIN()}（サイン）は <b>${FRC('縦','斜')}</b>。`,
  `${COS()}（コサイン）は <b>${FRC('横','斜')}</b>。`,
  `${TAN()}（タンジェント）は <b>${FRC('縦','横')}</b>。　斜が 出て こない のは ${TAN()} だけ。`,
  `辺の 比は 三角形の 問題で 何度も 使う。　毎回「縦 わる 斜」と 言うのは 大変 なので、<b>便利な ように 名前を つけた</b> のが ${FN('sin')}・${FN('cos')}・${FN('tan')}。`,
  `だから この 3つは <b>絶対に 暗記！</b>　${SIN()} ＝ ${FRC('縦','斜')}、${COS()} ＝ ${FRC('横','斜')}、${TAN()} ＝ ${FRC('縦','横')}。　ここから 先は 全部 この 3つを 使うよ。`]);

/* 覚え方：筆記体の s・c・t の 書き順。先に 書く 辺が 分母（①）、あとが 分子（②） */
const MP = {A:[30,200], B:[250,35], C:[250,200]};
const gmini = (x, arrs, s) => TRI({P:MP, w:300, h:240, x, y:40, angs:[{v:'A'}], vx:false, sides:[['A','B','','sha'],['B','C','','tat'],['C','A','','yok']],
  extra:(P,cen)=>arrs.map((a,i)=>SEGARR(P[a[0]],P[a[1]],cen,22,'c'+(i+1),s,i===1)).join('')});
/* 筆記体の 文字：線は 三角形の 矢印と 同じ 色・同じ 順（① オレンジ → ② 青）。t の のこりは 灰色 */
const CUR = {s:['M6 88 C34 80 54 50 60 12','M60 12 C62 42 86 54 80 76 C74 94 48 94 36 80'], c:['M80 30 C76 8 48 8 34 32 C22 52 20 70 28 80','M28 80 C40 98 70 92 94 66'], t:['M6 84 C22 86 36 76 44 60','M44 60 L62 8','M62 8 L48 66 C42 90 62 92 86 70 M36 32 L80 32']};
const CURS = (k, x, s) => `<svg class="gcur" viewBox="0 0 100 100" width="104" height="104" style="left:${x}px;top:112px">${CUR[k].map((d,i)=>`<g class="garr c${i+1}${i?' late':''}${i>1?' rest':''}" data-s="${s}"><path pathLength="1" class="gdraw" d="${d}"/></g>`).reverse().join('')}</svg>`;
const gmemo = GSL(GHD('参考：よく 聞く 覚え方') + `<div class="gref">紹介 だけ</div>`
  + gmini(5, [['A','B'],['B','C']], 1) + gmini(395, [['B','A'],['A','C']], 2) + gmini(785, [['A','C'],['C','B']], 3)
  + CURS('s', 290, 1) + CURS('c', 680, 2) + CURS('t', 1070, 3)
  + NOTE(`${SIN()} ＝ ${FRC('<span style="color:#4a8fe0">② 縦</span>','<span style="color:#e0904a">① 斜</span>')}`, 1, 'left:45px;top:290px;font-size:32px')
  + NOTE(`${COS()} ＝ ${FRC('<span style="color:#4a8fe0">② 横</span>','<span style="color:#e0904a">① 斜</span>')}`, 2, 'left:435px;top:290px;font-size:32px')
  + NOTE(`${TAN()} ＝ ${FRC('<span style="color:#4a8fe0">② 縦</span>','<span style="color:#e0904a">① 横</span>')}`, 3, 'left:825px;top:290px;font-size:32px')
  + `<div class="gknote lh" data-s="4" style="left:110px;top:392px"><span class="gpref">そのまま 覚えよう　${SIN()} ＝ ${FRC('縦','斜')}　${COS()} ＝ ${FRC('横','斜')}　${TAN()} ＝ ${FRC('縦','横')}</span></div>`, [
  `<b>参考</b>：筆記体の 書き順で 覚える 方法を よく 聞くので、<b>紹介 だけ</b> して おくね。　頭文字を 筆記体で 書く 順に 辺を なぞり、先に なぞる 辺が 分母（①）、あとが 分子（②）。`,
  `<b>s</b>：A から 斜を のぼって ①、縦を おりて ②。　${SIN()} ＝ ${FRC('縦','斜')}。`,
  `<b>c</b>：上から 斜を おりて ①、横へ ②。　${COS()} ＝ ${FRC('横','斜')}。`,
  `<b>t</b>：横を 進んで ①、縦を のぼって ②。　${TAN()} ＝ ${FRC('縦','横')}。`,
  `でも この プリントでは、<b>${SIN()} ＝ ${FRC('縦','斜')}、${COS()} ＝ ${FRC('横','斜')}、${TAN()} ＝ ${FRC('縦','横')}</b> を そのまま 覚えよう。`]);

/* 例⑴ */
const gex1 = GSL(GHD('例⑴')
  + TRI({P:STD, x:40, y:70, sides:[['A','B','5','sha'],['B','C','3','tat'],['C','A','4','yok']], angs:[{v:'A', lab:'A'}], tags:{sha:0,tat:0,yok:0},
         hl:[['tat',1,3],['sha',1,3],['yok',3,5],['sha',3,5],['tat',5,7],['yok',5,7]]})
  + ROWS([[SIN(), BOX(FRC('3','5'),2)], [COS(), BOX(FRC('4','5'),4)], [TAN(), BOX(FRC('3','4'),6)]], {x:640, y:30, gap:22, fs:42}), [
  `例⑴　角 A と 直角が 下に ある。　斜は 5、縦は 3、横は 4。`,
  `${SIN()} は <b>${FRC('縦','斜')}</b>。　縦の 3 と 斜の 5。`,
  `${SIN()} ＝ ${FRC('3','5')}。`,
  `${COS()} は <b>${FRC('横','斜')}</b>。　横の 4 と 斜の 5。`,
  `${COS()} ＝ ${FRC('4','5')}。`,
  `${TAN()} は <b>${FRC('縦','横')}</b>。　縦の 3 と 横の 4。`,
  `${TAN()} ＝ ${FRC('3','4')}。　<b>完成！</b>`]);

/* 例⑵：角 B。B と 直角を 下に 回して 読む */
const gex2 = GSL(GHD('例⑵')
  + TRI({P:{A:[30,200],B:[250,35],C:[250,200]}, w:300, h:240, x:10, y:90, sides:[['A','B','5','sha'],['B','C','3','tat'],['C','A','4','yok']], angs:[{v:'B', cls:'b2', lab:'B'}], ld:24})
  + TURN(300, 190, 1)
  + TRI({P:{A:[40,30],B:[220,270],C:[40,270]}, w:300, h:320, x:400, y:30, s:1, sides:[['A','B','5','sha'],['A','C','4','tat'],['C','B','3','yok']], angs:[{v:'B', cls:'b2', lab:'B'}], tags:{sha:2,tat:2,yok:2},
         hl:[['tat',3,5],['sha',3,5],['yok',5,7],['sha',5,7],['tat',7,9],['yok',7,9]]})
  + ROWS([[SIN('B'), BOX(FRC('4','5'),4)], [COS('B'), BOX(FRC('3','5'),6)], [TAN('B'), BOX(FRC('4','3'),8)]], {x:770, y:30, gap:22, fs:40}), [
  `例⑵　こんどは <b>角 B</b> の 三角比。　この ままでは 角 B が 上に ある。`,
  `B と 直角（C）が <b>下</b> に なる ように 回したよ。`,
  `B の 向かい AC が <b>縦</b>（4）、のこりの CB が <b>横</b>（3）。　斜は 5 の まま。`,
  `${SIN('B')} は ${FRC('縦','斜')}。　縦の 4 と 斜の 5。`, `${SIN('B')} ＝ ${FRC('4','5')}。`,
  `${COS('B')} は ${FRC('横','斜')}。　横の 3 と 斜の 5。`, `${COS('B')} ＝ ${FRC('3','5')}。`,
  `${TAN('B')} は ${FRC('縦','横')}。　縦の 4 と 横の 3。`, `${TAN('B')} ＝ ${FRC('4','3')}。　<b>完成！</b>`]);

/* プリント問題①-1A */
const PT = 'プリント問題①-1A', PTH = `プリント問題①-1${UP('A')}`;
const gph = probHead(PTH, `次の 直角三角形${UP('ABC')}において，${SIN()}，${COS()}，${TAN()} の 値を 求めよ。`, ['⑴','⑵','⑶','⑷','⑸','⑹','⑺']);
const gSS = (o) => ({P:STD, x:40, y:70, angs:[{v:'A', lab:'A'}], ...o});
const gq1 = QS({no:'⑴', tag:PTH, orig:gSS({sides:[['A','B','13','sha'],['B','C','5','tat'],['C','A','12','yok']], P:{A:[50,300],B:[410,150],C:[410,300]}}), L:{sha:'13',tat:'5',yok:'12'}, ans:[FRC('5','13'),FRC('12','13'),FRC('5','12')]});
const gq2 = QS({no:'⑵', tag:PTH, orig:gSS({sides:[['A','B','4','sha'],['B','C','√7','tat'],['C','A','3','yok']], P:{A:[60,300],B:[330,15],C:[330,300]}}), L:{sha:'4',tat:SQ('7'),yok:'3'}, ans:[FRC(SQ('7'),'4'),FRC('3','4'),FRC(SQ('7'),'3')]});
const gq3 = QS({no:'⑶', tag:PTH, orig:gSS({sides:[['A','B','15','sha'],['B','C','9','tat'],['C','A','12','yok']]}), L:{sha:'15',tat:'9',yok:'12'},
  ans:[`${FRC('9','15')} ＝ ${FRC('3','5')}`,`${FRC('12','15')} ＝ ${FRC('4','5')}`,`${FRC('9','12')} ＝ ${FRC('3','4')}`], notes:['　3 で 約分。','　3 で 約分。','　3 で 約分。']});
const gsm = (P, sides, o={}) => ({P, w:300, h:300, sides, angs:[{v:'A', lab:'A'}], ld:24, ...o});
const gq4 = QS({no:'⑷', tag:PTH, orig:gsm({A:[30,80],C:[260,80],B:[260,180]}, [['A','B','13','sha'],['B','C','5','tat'],['C','A','12','yok']], {y:60}),
  std:{P:{A:[20,250],B:[300,133],C:[300,250]}, w:360, h:300, x:400, y:50, sides:[['A','B','13','sha'],['B','C','5','tat'],['C','A','12','yok']], angs:[{v:'A', lab:'A'}]},
  L:{sha:'13',tat:'5',yok:'12'}, ans:[FRC('5','13'),FRC('12','13'),FRC('5','12')], rx:820});
const gq5 = QS({no:'⑸', tag:PTH, orig:gsm({B:[126,30],C:[190,30],A:[190,250]}, [['A','B','25','sha'],['B','C','7','tat'],['C','A','24','yok']], {y:70}),
  std:{P:{A:[20,250],B:[360,150],C:[360,250]}, w:400, h:300, x:400, y:50, sides:[['A','B','25','sha'],['B','C','7','tat'],['C','A','24','yok']], angs:[{v:'A', lab:'A'}]},
  L:{sha:'25',tat:'7',yok:'24'}, ans:[FRC('7','25'),FRC('24','25'),FRC('7','24')], rx:820});
const gq6 = QS({no:'⑹', tag:PTH, orig:gsm({B:[60,40],C:[100,170],A:[288,114]}, [['A','B','3','sha'],['B','C','√3','tat'],['C','A','√6','yok']], {y:80}),
  std:{P:{A:[30,280],B:[290,96],C:[290,280]}, w:340, h:320, x:400, y:40, sides:[['A','B','3','sha'],['B','C','√3','tat'],['C','A','√6','yok']], angs:[{v:'A', lab:'A'}]},
  L:{sha:'3',tat:SQ('3'),yok:SQ('6')}, ans:[FRC(SQ('3'),'3'),FRC(SQ('6'),'3'),`${FRC(SQ('3'),SQ('6'))} ＝ ${FRC('1',SQ('2'))}`], notes:['','','　√3 で 約分（√6 ＝ √2 × √3）。'], rx:770, fs:36});
const gq7 = QS({no:'⑺', tag:PTH, orig:gsm({A:[250,50],B:[30,220],C:[250,220]}, [['A','B','17','sha'],['B','C','15','tat'],['C','A','8','yok']], {y:60}),
  std:{P:{A:[60,320],B:[230,20],C:[230,320]}, w:300, h:350, x:420, y:10, sides:[['A','B','17','sha'],['B','C','15','tat'],['C','A','8','yok']], angs:[{v:'A', lab:'A'}]},
  L:{sha:'17',tat:'15',yok:'8'}, ans:[FRC('15','17'),FRC('8','17'),FRC('15','8')], rx:780});

/* プリント問題①-1B：同じ 三角形で A と B。B から 見ると 縦と 横が 入れかわる */
const PB1 = 'プリント問題①-1B', PB1H = `プリント問題①-1${UP('B')}`;
const gqb = GSL(ptag(PB1H)
  + TRI({P:{A:[40,215],B:[260,50],C:[260,215]}, w:310, h:270, x:10, y:75, ld:24, sides:[['A','B','5','sha'],['B','C','3','tat'],['C','A','4','yok']], angs:[{v:'A', lab:'A'},{v:'B', cls:'b2', lab:'B', s:4}],
         hl:[['tat',1,4],['yok',1,4],['sha',1,4]]})
  + ROWS([[SIN(), BOX(FRC('3','5'),1,'n1')], [COS(), BOX(FRC('4','5'),2,'n1')], [TAN(), BOX(FRC('3','4'),3,'n1')]], {x:318, y:50, gap:20, fs:36})
  + ROWS([[SIN('B'), BOX(FRC('4','5'),6,'gb2 n1')], [COS('B'), BOX(FRC('3','5'),7,'gb2 n1')], [TAN('B'), BOX(FRC('4','3'),8,'gb2 n1')]], {x:872, y:50, gap:20, fs:36, pc:'pr2'})
  + TRI({P:{A:[80,30],B:[245,250],C:[80,250]}, w:290, h:340, x:588, y:40, s:4, cls:'gmv', style:'--ox:80px;--oy:250px;--dx:-398px;--dy:0px', ld:24, td:62, tdr:{tat:54}, sides:[['A','B','5','sha'],['A','C','4','tat'],['C','B','3','yok']], angs:[{v:'B', cls:'b2', lab:'B'}], tags:{sha:5,tat:5,yok:5},
         hl:[['tat',5,9],['yok',5,9],['sha',5,9]]})
  + NOTE(`${SIN()} ＝ ${COS('B')}　${COS()} ＝ ${SIN('B')}`, 9, 'left:390px;top:418px;font-size:32px'), [
  `${PB1H}　同じ 三角形で、角 A と 角 B の 両方の 三角比を 求めよう。`,
  `まず 角 A。　縦 3、横 4、斜 5 なので ${SIN()} ＝ ${FRC('3','5')}。`,
  `${COS()} ＝ ${FRC('4','5')}。`,
  `${TAN()} ＝ ${FRC('3','4')}。`,
  `こんどは 角 B。　B と 直角（C）が <b>下</b> に なる ように <b>回す</b>。`,
  `縦は 4、横は 3。　さっきと 縦と 横が <b>入れかわる</b>！`,
  `${SIN('B')} ＝ ${FRC('縦','斜')} ＝ ${FRC('4','5')}。`,
  `${COS('B')} ＝ ${FRC('横','斜')} ＝ ${FRC('3','5')}。`,
  `${TAN('B')} ＝ ${FRC('縦','横')} ＝ ${FRC('4','3')}。`,
  `くらべると ${SIN()} と ${COS('B')}、${COS()} と ${SIN('B')} が 同じ。　縦と 横が 入れかわる から だね。　<b>完成！</b>`]);

const DECK = {title:'①-1 三角比', pages:[
  {name:'表紙', html:coverF(KK, '<span class="mk">三角比</span>', '直角三角形の 辺の 比', `${FN('sin')}・${FN('cos')}・${FN('tan')} を 覚えよう`, POL1, '辺の 比')},
  {name:'定義', html:gdefs}, {name:'例⑴', html:gex1},
  {name:PT, html:gph}, {name:'⑴', html:gq1}, {name:'⑵', html:gq2}, {name:'⑶', html:gq3},
  {name:'辺の 呼び方', html:gnames}, {name:'例⑵', html:gex2},
  {name:'①-1A ⑷', html:gq4}, {name:'①-1A ⑸', html:gq5}, {name:'①-1A ⑹', html:gq6}, {name:'①-1A ⑺', html:gq7},
  {name:PB1, html:gqb},
  {name:'参考：なぜ 比？', html:gwhy}, {name:'参考：覚え方', html:gmemo},
  {name:'終', html:endF(KK + '　三角比', POL1)}
], groups:{}};
'''

D12 = COMMON + r'''
const KK = GK + '　①-2';
const POL2 = fpol(`3${P2} ＋ 4${P2}`, `5${P2}`, '三平方の定理');
/* 三平方の定理：色の ついた 斜・縦・横 の 直角三角形 と、公式が 1つずつ 出る（12/12 先生の 指示：面積の 図は 使わない） */
const PYP = (t, c, s) => `<span class="lh gpyp" data-s="${s}" style="color:${c}">${t}</span>`;
const gpy = GSL(GHD('三平方の定理')
  + TRI({P:STD, x:40, y:70, sides:[['A','B','','sha'],['B','C','','tat'],['C','A','','yok']], angs:[{v:'A', lab:'A'}], tags:{sha:1,tat:2,yok:3}, on:{sha:1,tat:2,yok:3}})
  + `<div class="gknote" style="left:600px;top:150px"><span class="gpyb">${PYP(`斜${P2}`,'#c0504d',1)} ${PYP('＝','inherit',2)} ${PYP(`縦${P2}`,'#86a83c',2)} ${PYP('＋','inherit',3)} ${PYP(`横${P2}`,'#00a05a',3)}</span></div>`
  + NOTE(`直角三角形 なら いつでも 成り立つ`, 4, 'left:640px;top:330px;font-size:30px'), [
  `直角三角形の 3つの 辺には、きれいな 関係が ある。`,
  `まず <b>斜</b>（直角の 向かい、いちばん 長い 辺）。　その 2乗 <b>斜${P2}</b>。`,
  `<b>斜${P2}</b> は <b>縦${P2}</b>（縦の 2乗）と…`,
  `<b>横${P2}</b>（横の 2乗）を たした もの に 等しい。　<b>斜${P2} ＝ 縦${P2} ＋ 横${P2}</b>。`,
  `これが <b>三平方の定理</b>。　直角三角形 なら いつでも 成り立つ。　プリントの 枠に 書きこもう。`]);

/* 例⑴：斜が x */
const T13 = {A:[50,300], B:[390,104], C:[390,300]};
const gpe1 = GSL(GHD('例⑴')
  + TRI({P:T13, x:40, y:70, sides:[['A','B','x','sha',28,'q'],['B','C','1','tat'],['C','A','√3','yok']], angs:[{v:'A', lab:'A'}], tags:{sha:0,tat:0,yok:0}, hl:[['sha',1,6],['tat',2,3],['yok',2,3]]})
  + ROWS([[`x${P2}`, `1${P2} ＋ (${SQ('3')})${P2}`, '', 2, 460], [`x${P2}`, '1 ＋ 3', '', 3, 460], [`x${P2}`, '4', '', 4, 340], ['x', '2', 'gans', 5, 340]], {x:600, y:40, gap:14, fs:42, bg:1})
  + NOTE(`x ＞ 0 より`, 5, 'left:900px;top:400px;font-size:26px;color:var(--muted)'), [
  `例⑴　x の 値を 求めよう。　x は 直角の 向かい ＝ <b>斜</b>。`,
  `斜が x。　三平方の定理 <b>斜${P2} ＝ 縦${P2} ＋ 横${P2}</b> に 入れる。`,
  `縦は 1、横は ${SQ('3')}。　${M(`x${P2} ＝ 1${P2} ＋ (`)}${SQ('3')}${M(`)${P2}`)}。`,
  `1${P2} ＝ 1、(${SQ('3')})${P2} ＝ 3。`,
  `たして ${M(`x${P2} ＝ 4`)}。`,
  `2乗して 4 に なる 数。　長さ なので 正の 方。　<b>x ＝ 2</b>。　<b>完成！</b>`]);

/* 例⑵：縦が x */
const gpe2 = GSL(GHD('例⑵')
  + TRI({P:STD, x:40, y:70, sides:[['A','B','5','sha'],['B','C','x','tat',28,'q'],['C','A','4','yok']], angs:[{v:'A', lab:'A'}], tags:{sha:0,tat:0,yok:0}, hl:[['sha',1,3],['tat',2,8],['yok',2,3]]})
  + ROWS([[`5${P2}`, `x${P2} ＋ 4${P2}`, '', 2, 440], ['25', `x${P2} ＋ 16`, '', 3, 440], ['25 − 16', `x${P2}`, '', 4, 440], [`<span class="gsw9" data-o="6">9</span>`, `<span class="gswx" data-o="6">x${P2}</span>`, '', 5, 330], [`<span class="gswx on">x${P2}</span>`, '<span class="gsw9 on">9</span>', '', 6, 330], ['x', '3', 'gans', 7, 330]], {x:600, y:6, gap:8, fs:36, bg:1})
  + `<svg class="lh gswap" data-s="6" width="160" height="60" viewBox="0 0 160 60" style="position:absolute;left:684px;top:286px;overflow:visible"><defs><marker id="gswa" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#e07b00"/></marker><marker id="gswb" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#2a8bd0"/></marker></defs><path d="M42 2 C62 24, 96 22, 116 34" fill="none" stroke="#e07b00" stroke-width="4" stroke-linecap="round" marker-end="url(#gswa)"/><path d="M118 2 C98 24, 64 22, 44 34" fill="none" stroke="#2a8bd0" stroke-width="4" stroke-linecap="round" marker-end="url(#gswb)"/></svg>`
  + NOTE(`左辺と 右辺を<br><b>入れかえる</b>`, 6, 'left:950px;top:300px;font-size:24px;line-height:1.4;color:var(--accent)')
  + NOTE(`x ＞ 0 より`, 7, 'left:960px;top:425px;font-size:26px;color:var(--muted)'), [
  `例⑵　こんどは x が <b>縦</b>。　斜は 5、横は 4。`,
  `斜は 5。　三平方の定理 <b>斜${P2} ＝ 縦${P2} ＋ 横${P2}</b> に 入れる。`,
  `${M(`5${P2} ＝ x${P2} ＋ 4${P2}`)}。`,
  `2乗を 計算して ${M(`25 ＝ x${P2} ＋ 16`)}。`,
  `16 を 左へ 移項して ${M(`25 − 16 ＝ x${P2}`)}。`,
  `計算して ${M(`9 ＝ x${P2}`)}。`,
  `<b>左辺と 右辺を 入れかえる</b>。　<span style="color:#e07b00">9</span> は 右へ、<span style="color:#2a8bd0">x${P2}</span> は 左へ。　${M(`x${P2} ＝ 9`)}。　2乗して 9 に なる 数は 3 と −3。`,
  `x は 長さ なので 正（x ＞ 0）。　<b>x ＝ 3</b>。　<b>完成！</b>`]);

/* プリント問題①-2A */
const PA = 'プリント問題①-2A', PAH = `プリント問題①-2${UP('A')}`;
const gpha = probHead(PAH, `次の x の 値を 求めよ。`, ['⑴','⑵']);
const gpa1 = GSL(ptag(PAH)
  + TRI({P:STD, x:40, y:70, sides:[['A','B','x','sha',28,'q'],['B','C','3','tat'],['C','A','4','yok']], angs:[{v:'A', lab:'A'}], tags:{sha:0,tat:0,yok:0}, hl:[['sha',1,5],['tat',2,3],['yok',2,3]]})
  + ROWS([[`x${P2}`, `3${P2} ＋ 4${P2}`, '', 2], [`x${P2}`, '25', '', 3], ['x', '5', 'gans', 4]], {x:620, y:60, gap:26, fs:44})
  + NOTE(`x ＞ 0 より`, 4, 'left:900px;top:330px;font-size:26px;color:var(--muted)'), [
  `⑴　x は 直角の 向かい ＝ <b>斜</b>。`,
  `斜が x。　<b>斜${P2} ＝ 縦${P2} ＋ 横${P2}</b> に 入れる。`,
  `${M(`x${P2} ＝ 3${P2} ＋ 4${P2}`)}。`,
  `9 ＋ 16 ＝ 25。　${M(`x${P2} ＝ 25`)}。`,
  `長さ なので 正。　<b>x ＝ 5</b>。　<b>完成！</b>`]);
const T110 = {A:[50,300], B:[380,190], C:[380,300]};
const gpa2 = GSL(ptag(PAH)
  + TRI({P:T110, x:40, y:70, sides:[['A','B','√10','sha'],['B','C','1','tat'],['C','A','x','yok',28,'q']], angs:[{v:'A', lab:'A'}], tags:{sha:0,tat:0,yok:0}, hl:[['sha',1,3],['yok',2,6],['tat',2,3]]})
  + ROWS([[`(${SQ('10')})${P2}`, `x${P2} ＋ 1${P2}`, '', 2], ['10', `x${P2} ＋ 1`, '', 3], [`x${P2}`, '9', '', 4], ['x', '3', 'gans', 5]], {x:600, y:40, gap:20, fs:42})
  + NOTE(`x ＞ 0 より`, 5, 'left:900px;top:400px;font-size:26px;color:var(--muted)'), [
  `⑵　こんどは x が <b>横</b>。　斜は ${SQ('10')}、縦は 1。`,
  `<b>斜${P2} ＝ 縦${P2} ＋ 横${P2}</b> に 入れる。`,
  `${M('(')}${SQ('10')}${M(`)${P2} ＝ x${P2} ＋ 1${P2}`)}。`,
  `(${SQ('10')})${P2} ＝ 10。　${M(`10 ＝ x${P2} ＋ 1`)}。`,
  `1 を 移項して ${M(`x${P2} ＝ 9`)}。`,
  `長さ なので 正。　<b>x ＝ 3</b>。　<b>完成！</b>`]);

/* プリント問題①-2B：まず 足りない 辺を 三平方の定理で → 三角比 */
const PBb = 'プリント問題①-2B', PBH = `プリント問題①-2${UP('B')}`;
const gphb = probHead(PBH, `次の 直角三角形${UP('ABC')}において，${SIN()}，${COS()}，${TAN()} の 値を 求めよ。`, ['⑴','⑵']);
const QHL = b => [['tat',b+1,b+3],['sha',b+1,b+3],['yok',b+3,b+5],['sha',b+3,b+5],['tat',b+5,b+7],['yok',b+5,b+7]];
/* 左に 図・真ん中に 計算（求めたい 辺を x と おく）・右に 三角比（12/12 先生の 指示：計算を 省きすぎない） */
const XLAB = (x, y, ans, s1, s2) => `<g class="gwv" data-wa="0" data-wb="${s1}">${SVL(x, y, '?', 'q')}</g><g class="gwv" data-wa="${s1}" data-wb="${s2}">${SVL(x, y, 'x', 'q')}</g><g class="sv" data-s="${s2}">${SVL(x, y, ans, 'q')}</g>`;
const CALC = rows => ROWS(rows, {x:450, y:40, gap:14, fs:32, pc:'pr3'});
const TRIG = (a, k) => ROWS([[SIN(), BOX(a[0],k+1)], [COS(), BOX(a[1],k+3)], [TAN(), BOX(a[2],k+5)]], {x:830, y:30, gap:16, fs:32, pc:'pr2'});
const T30 = {A:[30,280], B:[330,107], C:[330,280]};
const gpb1 = GSL(ptag(PBH)
  + TRI({P:T30, w:400, h:360, x:10, y:70, sides:[['A','B','2','sha'],['B','C','1','tat'],['C','A','','yok']], angs:[{v:'A', lab:'A'}], tags:{sha:0,tat:0,yok:0}, hl:[['yok',1,2],['sha',2,3],['tat',2,3],['yok',2,3],...QHL(7)],
         extra:()=>XLAB(180, 308, '√3', 1, 7)})
  + CALC([[`2${P2}`, `1${P2} ＋ x${P2}`, '', 2], ['4', `1 ＋ x${P2}`, '', 3], ['4 − 1', `x${P2}`, '', 4], ['3', `x${P2}`, '', 5], [`x${P2}`, '3', '', 6], ['x', SQ('3'), 'gans', 7]])
  + NOTE(`x ＞ 0 より`, 7, 'left:720px;top:370px;font-size:22px;color:var(--muted)')
  + TRIG([FRC('1','2'), FRC(SQ('3'),'2'), FRC('1',SQ('3'))], 7), [
  `⑴　${SIN()}・${COS()}・${TAN()} を 求めたい。　でも 横 ${UP('AC')} の 長さが わからない。`,
  `わからない ${UP('AC')} を <b>x</b> と おく。　まず 三平方の定理で x を 求めよう。`,
  `<b>斜${P2} ＝ 縦${P2} ＋ 横${P2}</b>。　斜は 2、縦は 1、横は x。　${M(`2${P2} ＝ 1${P2} ＋ x${P2}`)}。`,
  `2乗を 計算して ${M(`4 ＝ 1 ＋ x${P2}`)}。`,
  `1 を 左へ 移項して ${M(`4 − 1 ＝ x${P2}`)}。`,
  `計算して ${M(`3 ＝ x${P2}`)}。`,
  `左辺と 右辺を 入れかえて ${M(`x${P2} ＝ 3`)}。`,
  `x は 長さ なので 正（x ＞ 0）。　<b>x ＝ ${SQ('3')}</b>。　横 ${UP('AC')} ＝ ${SQ('3')}。　これで 3つの 辺が そろった！`,
  `${SIN()} は ${FRC('縦','斜')}。　縦は 1、斜は 2。`, `${SIN()} ＝ ${FRC('1','2')}。`,
  `${COS()} は ${FRC('横','斜')}。　横は ${SQ('3')}、斜は 2。`, `${COS()} ＝ ${FRC(SQ('3'),'2')}。`,
  `${TAN()} は ${FRC('縦','横')}。　縦は 1、横は ${SQ('3')}。`, `${TAN()} ＝ ${FRC('1',SQ('3'))}。　<b>完成！</b>`]);
const gpb2 = GSL(ptag(PBH)
  + `<div class="gwv" data-wa="0" data-wb="1">` + TRI({P:{B:[30,200], A:[263,200], C:[91.7,97.1]}, w:300, h:260, x:40, y:110, right:'C', sides:[['A','B','','sha'],['B','C','3','tat'],['C','A','5','yok']], angs:[{v:'A', lab:'A'}], ld:24}) + `</div>`
  + NOTE(`向きを そろえた`, 1, 'left:150px;top:64px;font-size:24px;color:var(--accent)')
  + TRI({P:{A:[30,280], B:[330,100], C:[330,280]}, w:400, h:360, x:10, y:80, s:1, sides:[['A','B','','sha'],['B','C','3','tat'],['C','A','5','yok']], angs:[{v:'A', lab:'A'}], tags:{sha:1,tat:1,yok:1}, tdr:{sha:100}, hl:[['sha',2,3],['sha',3,4],['tat',3,4],['yok',3,4],...QHL(6)],
         extra:()=>XLAB(160, 166, '√34', 2, 6)})
  + CALC([[`x${P2}`, `3${P2} ＋ 5${P2}`, '', 3], [`x${P2}`, '9 ＋ 25', '', 4], [`x${P2}`, '34', '', 5], ['x', SQ('34'), 'gans', 6]])
  + NOTE(`x ＞ 0 より`, 6, 'left:730px;top:244px;font-size:22px;color:var(--muted)')
  + TRIG([FRC('3',SQ('34')), FRC('5',SQ('34')), FRC('3','5')], 6), [
  `⑵　角 A が 右下、直角が 上。　この ままでは 読みにくい。`,
  `まず <b>向きを そろえる</b>。　A と 直角を 下に した。　縦は 3、横は 5。`,
  `斜 ${UP('AB')} が わからない。　${UP('AB')} を <b>x</b> と おく。`,
  `<b>斜${P2} ＝ 縦${P2} ＋ 横${P2}</b>。　斜は x、縦は 3、横は 5。　${M(`x${P2} ＝ 3${P2} ＋ 5${P2}`)}。`,
  `2乗を 計算して ${M(`x${P2} ＝ 9 ＋ 25`)}。`,
  `たして ${M(`x${P2} ＝ 34`)}。`,
  `x は 長さ なので 正（x ＞ 0）。　<b>x ＝ ${SQ('34')}</b>。　斜 ${UP('AB')} ＝ ${SQ('34')}。`,
  `${SIN()} は ${FRC('縦','斜')}。　縦は 3、斜は ${SQ('34')}。`, `${SIN()} ＝ ${FRC('3',SQ('34'))}。`,
  `${COS()} は ${FRC('横','斜')}。　横は 5、斜は ${SQ('34')}。`, `${COS()} ＝ ${FRC('5',SQ('34'))}。`,
  `${TAN()} は ${FRC('縦','横')}。　縦は 3、横は 5。`, `${TAN()} ＝ ${FRC('3','5')}。　<b>完成！</b>`]);

const DECK = {title:'①-2 三平方の定理', pages:[
  {name:'表紙', html:coverF(KK, '<span class="mk">三平方</span>の定理', '直角三角形の 3つの 辺の 関係', '足りない 辺を 求めよう', POL2, '三平方の定理')},
  {name:'三平方の定理', html:gpy}, {name:'例⑴', html:gpe1}, {name:'例⑵', html:gpe2},
  {name:PA, html:gpha}, {name:'⑴', html:gpa1}, {name:'⑵', html:gpa2},
  {name:PBb, html:gphb}, {name:'⑴ ', html:gpb1}, {name:'⑵ ', html:gpb2},
  {name:'終', html:endF(KK + '　三平方の定理', POL2)}
]};
'''

D13 = COMMON + r'''
const KK = GK + '　①-3・①-4';
const POL3 = fpol('30°・45°・60°', `1 ： 2 ： ${SQ('3')}`, '比を 覚える');
/* ①-3 特別角の 直角三角形：辺の 長さが 1つずつ 出る（12/12 先生の 指示。導き方（正三角形・正方形）は 最後に 参考） */
const RC = {sha:'#c0504d', tat:'#86a83c', yok:'#00a05a'};
function SPT(P, angA, angB, labs){
  const ks=['A','B','C'], sd={sha:['A','B'], tat:['B','C'], yok:['C','A']};
  const ex = () => Object.entries(labs).map(([r,[t,st]])=>{ const [a,b]=sd[r].map(k=>P[k]), c=P[ks.find(k=>!sd[r].includes(k))];
    const m=[(a[0]+b[0])/2,(a[1]+b[1])/2], tv=_U(_V(a,b)); let n=[-tv[1],tv[0]]; if(n[0]*(c[0]-m[0])+n[1]*(c[1]-m[1])>0) n=[-n[0],-n[1]];
    return `<g class="sv" data-s="${st}">${SVL(m[0]+n[0]*34, m[1]+n[1]*34, t, 'q')}</g>`; }).join('');
  const on = {}; Object.entries(labs).forEach(([r,[t,st]])=>on[r]=st);
  return TRI({P, w:520, h:420, x:60, y:40, vx:false, sides:[['A','B','','sha'],['B','C','','tat'],['C','A','','yok']],
    angs:[{v:'A', lab:angA, ld:64, r:40},{v:'B', lab:angB, ld:60, r:32}], tags:{sha:0,tat:0,yok:0}, td:84, on, extra:ex});
}
/* 右の 比：[ [数, 役割, 番], … ] → 1 ： 2 ： √3 が 1つずつ（下に 小さく 縦・斜・横） */
const RAT = (items, s4) => `<div class="gknote" style="left:640px;top:130px"><div class="grat">` + items.map(([t,r,st],i)=>
  `${i?`<span class="lh grc" data-s="${st}">：</span>`:''}<span class="lh gri" data-s="${st}"><b style="color:${RC[r]}">${t}</b><small style="color:${RC[r]}">${ROLE[r]}</small></span>`).join('') + `</div></div>`
  + NOTE(`この 形を <b>覚える</b>！`, s4, 'left:700px;top:340px;font-size:34px');
const g30 = GSL(GHD('30° の 直角三角形')
  + SPT({A:[40,300], B:[386,100], C:[386,300]}, '30°', '60°', {tat:['1',1], sha:['2',2], yok:['√3',3]})
  + RAT([['1','tat',1],['2','sha',2],[SQ('3'),'yok',3]], 4), [
  `①-3　特別な 角の 直角三角形。　まず <b>30°</b>。　30° と 直角が 下に ある 形で 見る。`,
  `30° の 向かいの <b>縦</b> が <b>1</b>。`,
  `いちばん 長い <b>斜</b> が <b>2</b>。`,
  `のこりの <b>横</b> が <b>${SQ('3')}</b>。`,
  `30° の 直角三角形は <b>1 ： 2 ： ${SQ('3')}</b>。　この 形を そのまま 覚えよう！`]);
const g45 = GSL(GHD('45° の 直角三角形')
  + SPT({A:[80,300], B:[330,50], C:[330,300]}, '45°', '45°', {tat:['1',1], yok:['1',2], sha:['√2',3]})
  + RAT([['1','tat',1],['1','yok',2],[SQ('2'),'sha',3]], 4), [
  `つぎは <b>45°</b>。　もう 1つの 角も 45° なので、縦と 横が 同じ 長さ。`,
  `<b>縦</b> が <b>1</b>。`,
  `<b>横</b> も <b>1</b>。`,
  `いちばん 長い <b>斜</b> が <b>${SQ('2')}</b>。`,
  `45° の 直角三角形は <b>1 ： 1 ： ${SQ('2')}</b>。　これも 覚えよう！`]);
const g60 = GSL(GHD('60° の 直角三角形')
  + SPT({A:[150,320], B:[320,26], C:[320,320]}, '60°', '30°', {yok:['1',1], sha:['2',2], tat:['√3',3]})
  + RAT([['1','yok',1],['2','sha',2],[SQ('3'),'tat',3]], 4), [
  `さいごは <b>60°</b>。　60° と 直角が 下に ある 形。　30° の 三角形を 立てた 形 だよ。`,
  `<b>横</b> が <b>1</b>。`,
  `いちばん 長い <b>斜</b> が <b>2</b>。`,
  `<b>縦</b> が <b>${SQ('3')}</b>。`,
  `60° の 直角三角形も <b>1 ： 2 ： ${SQ('3')}</b>。　30° と 同じ 三角形。　縦と 横が 入れかわる だけ！`]);

/* 参考：正三角形を 半分に 折る → 30°・60° の 三角形 */
const geq = GSL(GHD('参考：正三角形を 半分に')
  + `<svg class="gtri" width="560" height="460" style="left:40px;top:10px">
      <g class="sv" data-s="1"><polygon class="gedge" points="80,400 360,400 220,157.5"/>${SVL(130,270,'2')}${SVL(310,270,'2')}<text class="galab deg" x="128" y="380">60°</text></g>
      <g class="gwv" data-wa="1" data-wb="3">${SVL(220,432,'2')}<text class="galab deg" x="312" y="380">60°</text><text class="galab deg" x="220" y="205">60°</text></g>
      <g class="sv" data-s="2"><line x1="220" y1="157.5" x2="220" y2="400" stroke="var(--accent)" stroke-width="3" stroke-dasharray="8 6"/></g></svg>`
  + TRI({P:{A:[360,400], B:[220,157.5], C:[220,400]}, w:560, h:460, x:40, y:10, s:3, cls:'ghalf', vx:false, sides:[['A','B','',''],['B','C','√3','tat',30,'q gsv4'],['C','A','1','yok']], angs:[{v:'A', lab:'60°', ld:56},{v:'B', lab:'30°', ld:62, r:40}], on:{yok:3}})
  + NOTE(`${M(`2${P2} − 1${P2} ＝ 3`)} → ${SQ('3')}`, 4, 'left:620px;top:120px;font-size:30px;color:var(--muted)')
  + NOTE(`<span class="gratio">1 ： 2 ： ${SQ('3')}</span>`, 5, 'left:620px;top:240px'), [
  `<b>参考</b>：なぜ 1 ： 2 ： ${SQ('3')} に なるの？　正三角形から 作って みよう。`,
  `1辺が 2 の <b>正三角形</b>。　角は 全部 60°。`,
  `てっぺんから まっすぐ 下に 折る（半分に する）。`,
  `右半分を 見る。　底辺は 半分の <b>1</b>、角は <b>30°・60°・90°</b>。`,
  `高さは 三平方の定理で ${M(`2${P2} − 1${P2} ＝ 3`)} → <b>${SQ('3')}</b>。`,
  `だから 30°・60° の 直角三角形の 辺は <b>1 ： 2 ： ${SQ('3')}</b>。`]);
/* 正方形を 対角線で 切る → 45° の 三角形 */
const gsqr = GSL(GHD('参考：正方形を 対角線で')
  + `<svg class="gtri" width="560" height="460" style="left:40px;top:10px">
      <g class="sv" data-s="1"><polygon class="gedge" points="110,140 340,140 340,370 110,370"/>${SVL(225,112,'1')}${SVL(80,255,'1')}${SVL(368,255,'1')}${SVL(225,400,'1')}</g>
      <g class="sv" data-s="2"><line x1="110" y1="370" x2="340" y2="140" stroke="var(--accent)" stroke-width="3" stroke-dasharray="8 6"/></g></svg>`
  + TRI({P:{A:[110,370], B:[340,140], C:[340,370]}, w:560, h:460, x:40, y:10, s:3, vx:false, sides:[['A','B','√2','sha',28,'q'],['B','C','',''],['C','A','','']], angs:[{v:'A', lab:'45°', ld:58},{v:'B', lab:'45°', ld:58}], on:{tat:3,yok:3}})
  + NOTE(`${M(`1${P2} ＋ 1${P2} ＝ 2`)} → ${SQ('2')}`, 4, 'left:620px;top:120px;font-size:30px;color:var(--muted)')
  + NOTE(`<span class="gratio">1 ： 1 ： ${SQ('2')}</span>`, 5, 'left:620px;top:240px'), [
  `<b>参考</b>：45° の 三角形は、1辺が 1 の <b>正方形</b> から 作れる。`,
  `正方形の 4つの 辺は 全部 1。`,
  `対角線で 切る。`,
  `下の 三角形は 角が <b>45°・45°・90°</b>。　縦も 横も 1。`,
  `斜めの 辺は 三平方の定理で ${M(`1${P2} ＋ 1${P2} ＝ 2`)} → <b>${SQ('2')}</b>。`,
  `だから 45° の 直角三角形の 辺は <b>1 ： 1 ： ${SQ('2')}</b>。`]);

/* ①-4 特別角の 三角比の 表 */
const S30 = {A:[20,130], B:[200,26], C:[200,130]}, S45 = {A:[20,130], B:[130,20], C:[130,130]}, S60 = {A:[20,140], B:[80,36], C:[80,140]};
const mt = (P, sd, ang, x, y, w, h, hl) => TRI({P, w, h, x, y, vx:false, sides:sd, angs:[{v:'A', lab:ang, ld:46, r:24}], ld:20, hl, cls:'gsmall'});
const ORD = [['30','sin'],['30','cos'],['30','tan'],['45','sin'],['45','cos'],['45','tan'],['60','sin'],['60','cos'],['60','tan']];
const HLF = (deg, k) => ORD.flatMap(([d,f],i)=> d!==deg ? [] : (f==='sin'?[['tat',k+i,k+i+1],['sha',k+i,k+i+1]] : f==='cos'?[['yok',k+i,k+i+1],['sha',k+i,k+i+1]] : [['tat',k+i,k+i+1],['yok',k+i,k+i+1]]));
const VAL = {'30':{sin:FRC('1','2'),cos:FRC(SQ('3'),'2'),tan:FRC('1',SQ('3'))}, '45':{sin:FRC('1',SQ('2')),cos:FRC('1',SQ('2')),tan:'1'}, '60':{sin:FRC(SQ('3'),'2'),cos:FRC('1','2'),tan:SQ('3')}};
const TBL = (x, y, stepOf) => `<div class="gtbl" style="left:${x}px;top:${y}px"><div class="gth">${'A'}</div><div class="gth">30°</div><div class="gth">45°</div><div class="gth">60°</div>`
  + ['sin','cos','tan'].map(f=>`<div class="gth gfn">${FN(f)}A</div>` + ['30','45','60'].map(d=>`<div class="gtc">${stepOf(d,f)!=null?`<span class="lh" data-s="${stepOf(d,f)}">${VAL[d][f]}</span>`:VAL[d][f]}</div>`).join('')).join('') + `</div>`;
const TRIS = k => mt(S30, [['A','B','2','sha'],['B','C','1','tat'],['C','A','√3','yok']], '30°', 20, 30, 260, 160, HLF('30',k))
  + mt(S45, [['A','B','√2','sha'],['B','C','1','tat'],['C','A','1','yok']], '45°', 20, 200, 200, 160, HLF('45',k))
  + mt(S60, [['A','B','2','sha'],['B','C','√3','tat'],['C','A','1','yok']], '60°', 240, 200, 160, 170, HLF('60',k));
const NM = {sin:['縦','斜'], cos:['横','斜'], tan:['縦','横']};
const SIDES = {'30':{縦:'1',横:SQ('3'),斜:'2'}, '45':{縦:'1',横:'1',斜:SQ('2')}, '60':{縦:SQ('3'),横:'1',斜:'2'}};
const gtb = GSL(TRIS(1) + TBL(470, 20, (d,f)=>ORD.findIndex(o=>o[0]===d&&o[1]===f)+1), [
  `①-4　30°・45°・60° の 三角比を 表に まとめよう。　左の 三角形を 見ながら 埋める。`,
  ...ORD.map(([d,f])=>`${FN(f)} ${d}° ＝ ${FRC(NM[f][0],NM[f][1])} ＝ ${FRC(SIDES[d][NM[f][0]],SIDES[d][NM[f][1]])} ＝ ${VAL[d][f]}。` + (d==='60'&&f==='tan' ? '　<b>完成！</b>' : ''))]);

/* プリント問題①-4A：同じ 表を 自分で */
const P4A = 'プリント問題①-4A', P4AH = `プリント問題①-4${UP('A')}`;
const g4a = GSL(ptag(P4AH) + TRIS(99) + TBL(470, 40, (d,f)=>({'30':1,'45':2,'60':3})[d]), [
  `${P4AH}　30°，45°，60° の 三角比の 表を 完成させよう。　まず 何も 見ずに 書いて みてね。`,
  `30° の 列：${FN('sin')} ＝ ${VAL['30'].sin}、${FN('cos')} ＝ ${VAL['30'].cos}、${FN('tan')} ＝ ${VAL['30'].tan}。`,
  `45° の 列：${FN('sin')} ＝ ${VAL['45'].sin}、${FN('cos')} ＝ ${VAL['45'].cos}、${FN('tan')} ＝ 1。`,
  `60° の 列：${FN('sin')} ＝ ${VAL['60'].sin}、${FN('cos')} ＝ ${VAL['60'].cos}、${FN('tan')} ＝ ${SQ('3')}。　<b>完成！</b>`]);

/* プリント問題①-4B */
const P4B = 'プリント問題①-4B', P4BH = `プリント問題①-4${UP('B')}`;
const g4b = GSL(ptag(P4BH)
  + mt(S30, [['A','B','2','sha'],['B','C','1','tat'],['C','A','√3','yok']], '30°', 20, 30, 260, 160, [['tat',1,3],['sha',1,3]])
  + mt(S45, [['A','B','√2','sha'],['B','C','1','tat'],['C','A','1','yok']], '45°', 20, 200, 200, 160, [['yok',3,5],['sha',3,5]])
  + mt(S60, [['A','B','2','sha'],['B','C','√3','tat'],['C','A','1','yok']], '60°', 240, 200, 160, 170, [['tat',5,7],['yok',5,7]])
  + ROWS([[`⑴　${FN('sin')} 30°`, BOX(FRC('1','2'),2)], [`⑵　${FN('cos')} 45°`, BOX(FRC('1',SQ('2')),4)], [`⑶　${FN('tan')} 60°`, BOX(SQ('3'),6)]], {x:560, y:30, gap:22, fs:40}), [
  `${P4BH}　次の 三角比の 値を 求めよう。　表を 覚えて いれば すぐ だけど、三角形からも 出せる。`,
  `⑴ ${FN('sin')} 30° は 30° の 三角形の ${FRC('縦','斜')}。　縦 1、斜 2。`, `${FN('sin')} 30° ＝ ${FRC('1','2')}。`,
  `⑵ ${FN('cos')} 45° は 45° の 三角形の ${FRC('横','斜')}。　横 1、斜 ${SQ('2')}。`, `${FN('cos')} 45° ＝ ${FRC('1',SQ('2'))}。`,
  `⑶ ${FN('tan')} 60° は 60° の 三角形の ${FRC('縦','横')}。　縦 ${SQ('3')}、横 1。`, `${FN('tan')} 60° ＝ ${SQ('3')}。　<b>完成！</b>`]);

const DECK = {title:'①-3・①-4 特別角の三角比', pages:[
  {name:'表紙', html:coverF(KK, '<span class="mk">特別角</span>の三角比', '30°・45°・60° の 直角三角形', '辺の 比 と 三角比の 表', POL3, '比を 覚える')},
  {name:'30°', html:g30}, {name:'45°', html:g45}, {name:'60°', html:g60}, {name:'三角比の 表', html:gtb},
  {name:P4A, html:g4a}, {name:P4B, html:g4b},
  {name:'参考：正三角形', html:geq}, {name:'参考：正方形', html:gsqr},
  {name:'終', html:endF(KK + '　特別角の三角比', POL3)}
]};
'''
