/* ---- 正規分布（④-1）。NM＝なめらかな 曲線、HB＝幅いっぱいの 棒（上に 曲線も）、NSD＝左に 図・右に 小問の 枠 */
const nd_ = (x, m, s) => Math.exp(-(((x-m)/s)**2)/2);
const szs = (S, a, b) => { const q = S || [[1240,532],[700,770]]; return [['l',...q[0],a],['v',...q[1],b]]; };
/* o＝{cs:[{m,s,c 色,n 名前,nx 名前の x,on}], lo, hi, tk:[x か [x, 文字]], lab, sg:[[a, b, 'd'こい・'p'うすい, 番]], vs:[線を 引く x], pc:[[x, 高さ 0〜1, 文字, 番]], sp:[[a, b, 文字, 番, 段]], pt:[x, 文字, 番], a2:[式, 名前, 番]（2本目の 目もり）, top, ex} */
const NM = o => szs(o.sz, o.f || 26, o.f || 25).map(([c,W,H,f]) => { const B = H-f*(o.a2 ? 4.9 : o.lab ? 2.9 : 1.7), top = o.top ? f*o.top : f*1.2, X = x => 10+(W-20)*(x-o.lo)/(o.hi-o.lo), pk = o.pk || Math.max(...o.cs.map(q => 1/q.s)), Y = (x, q=o.cs[0]) => B-(B-top)*nd_(x,q.m,q.s)/q.s/pk, at = n => n == null || n === 0 ? '' : ` data-on="${typeof n === 'number' ? n+'-' : n}"`;
  const path = (q,a,b) => { let d = ''; for(let i=0;i<=160;i++){ const x = a+(b-a)*i/160; d += `${i ? 'L' : 'M'}${X(x).toFixed(1)} ${Y(x,q).toFixed(1)}`; } return d; }, g = {X,Y,B,W,H,f,top,l:c==='l'};
  return `<svg class="ch ${o.cls || 'bxs'} ${c}" viewBox="0 0 ${W} ${H}">${(o.sg||[]).map(([a,b,k,n,i=0]) => `<path class="nsg ${k}"${at(n)} d="${path(o.cs[i],a,b)}L${X(b)} ${B}L${X(a)} ${B}z"/>`).join('')}
    ${(o.vs||[]).map(x => `<path class="nvl" d="M${X(x)} ${Y(x)}V${B}"/>`).join('')}${o.cs.map(q => `<g${at(q.on)}><path class="cu ${q.c||''}" d="${path(q,o.lo,o.hi)}"/></g>`).join('')}${o.cs.map(q => q.n ? `<g${at(q.non ?? q.on)}>${TXT(X(q.nx), Y(q.nx,q)-f*(q.dy ?? .4), q.n, f*1.05, q.c === 'b' ? 'rd' : 'nm', q.an || 'middle')}</g>` : '').join('')}
    <path class="ax" d="M0 ${B}H${W}"/>${o.tk.map(t => { const [x,s] = Array.isArray(t) ? t : [t,t]; return `<path class="ax" d="M${X(x)} ${B}v7"/>${TXT(X(x), B+f*1.25, s, f)}`; }).join('')}${o.lab ? TXT(o.a2 ? 4 : W/2, B+f*(o.a2 ? 1.25 : 2.5), o.lab, f*.9, '', o.a2 ? 'start' : 'middle') : ''}
    ${o.a2 ? `<g${at(o.a2[2])}><path class="ax" d="M0 ${B+f*2.6}H${W}"/>${o.tk.map(x => `<path class="ax" d="M${X(x)} ${B+f*2.6}v7"/>${TXT(X(x), B+f*3.85, o.a2[0](x), f, 'rd')}`).join('')}${TXT(4, B+f*3.85, o.a2[1], f*.9, 'rd', 'start')}</g>` : ''}
    ${(o.pc||[]).map(([x,y,t,n]) => `<g${at(n)}>${TXT(X(x), B-(B-top)*y, t, f*1.05, 'nm')}</g>`).join('')}
    ${(o.sp||[]).map(([a,b,t,n,r]) => { const y = f*(1.1+r*2); return `<g${at(n)}><path class="sl" d="M${X(a)} ${y}V${B}M${X(b)} ${y}V${B}"/>${ARS(X((a+b)/2),y,X(a)+3,y,'ar')}${ARS(X((a+b)/2),y,X(b)-3,y,'ar')}<rect class="nbk" x="${X((a+b)/2)-f*2.7}" y="${y-f}" width="${f*5.4}" height="${f*2}"/>${TXT(X((a+b)/2), y+f*.45, t, f*1.3, 'rd')}</g>`; }).join('')}
    ${o.pt ? `<g${at(o.pt[2])}>${ARS(X(o.pt[0]), B-f*(o.pt[3] || 4), X(o.pt[0]), B-3)}${TXT(X(o.pt[0]), B-f*((o.pt[3] || 4)+.5), o.pt[1], f*1.1, 'rd')}</g>` : ''}${o.ex ? o.ex(g) : ''}</svg>`; }).join('');
/* 棒：o＝{x0 左はし, st 幅, h 高さ, lo, hi, tk, cv:[m, s, 山の 高さ, 番]} */
const HB = o => szs(o.sz, 24, 25).map(([c,W,H,f]) => { const B = H-f*(o.tk ? 1.7 : .3), X = x => 4+(W-8)*(x-o.lo)/(o.hi-o.lo), mx = o.mx || Math.max(...o.h), Y = v => B-(B-8)*v/mx;
  return `<svg class="ch bxs ${c}" viewBox="0 0 ${W} ${H}">${o.h.map((v,i) => v && o.x0+i*o.st >= o.lo-1e-9 && o.x0+(i+1)*o.st <= o.hi+1e-9 ? `<rect class="bir" x="${X(o.x0+i*o.st)}" y="${Y(v)}" width="${X(o.st)-X(0)}" height="${B-Y(v)}"/>` : '').join('')}${o.cv ? `<g data-on="${o.cv[3]}-"><path class="cu b" d="${Array.from({length:121}, (_,i) => { const a = Math.max(o.lo, o.cv[0]-3.8*o.cv[1]), x = a+(Math.min(o.hi, o.cv[0]+3.8*o.cv[1])-a)*i/120; return `${i ? 'L' : 'M'}${X(x).toFixed(1)} ${Y(o.cv[2]*nd_(x,o.cv[0],o.cv[1])).toFixed(1)}`; }).join('')}"/></g>` : ''}<path class="ax" d="M0 ${B}H${W}"/>${(o.tk||[]).map(k => TXT(X(k), B+f*1.2, k, f)).join('')}</svg>`; }).join('');
/* サイコロ n個の 目の 和 */
const dsum = n => { let p = [1]; for(let k=0;k<n;k++){ const q = Array(p.length+5).fill(0); p.forEach((v,i) => { for(let j=0;j<6;j++) q[i+j] += v/6; }); p = q; } return p; };
/* 図の 右（スマホは 下）に 小問の 枠：[問, 答え, 答えの 番, 理由] */
const NSZ = [[740,530],[700,480]];
const NSD = (fig, L) => `<div class="nsd n${L.length}">${fig}<div class="nsq">${L.map(([q,a,s,w]) => `<div><p>${q}</p><div>${a}</div>${w ? `<em data-s="${s}">${w}</em>` : ''}</div>`).join('')}</div></div>`;
/* 6つに 分けた 割合の 数字（m, s から） */
const PC6 = (m, s, n) => [[-2.62,.13,'2.5％'],[-1.47,.13,'13.5％'],[-.5,.13,'34％'],[.5,.13,'34％'],[1.47,.13,'13.5％'],[2.62,.13,'2.5％']].map(([z,y,t]) => [m+z*s, y, t, n]);
