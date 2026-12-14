import json, sys
from gen import make_puzzle
spec = [  # (段, R, C, want, keep割合, fill, 数)
 ('入門',4,4,0,0.62,0.55,3),
 ('初級',5,5,0,0.45,0.55,3),
 ('中級',6,6,0,0.0,0.55,3),
 ('上級',7,7,0,0.0,0.55,3),
 ('挑戦',7,7,1,0.0,0.55,3),
]
out=[]
for name,R,C,want,kf,fill,k in spec:
    got=[]; seed=100
    while len(got)<k:
        seed+=1
        try: p=make_puzzle(R,C,seed*7+R,want,keep_min=int(R*C*kf),fill=fill)
        except RuntimeError: continue
        if want==1 and p['level']!=1: continue
        if want==0 and p['level']!=0: continue
        # 0 ばかり・ループが 小さすぎる ものは 外す
        if sum(p['sol'])< (R+C)*1.8: continue
        z=sum(r.count(0) for r in p['clues'])
        if z>max(1,p['nclue']*0.2): continue
        p['name']=name; p['seed']=seed; got.append(p)
        print(name,seed,p['nclue'],file=sys.stderr)
        for row in p['clues']: print(' '.join('.' if x<0 else str(x) for x in row),file=sys.stderr)
    out+=got
json.dump(out,open('puzzles.json','w'))
