"""EP.5 edit list. id, seconds, [(voice id, start)]. IN = second camera inside a shot"""
E=[('rope',3.2,[(71,.55)]),('goal',3.4,[(72,.35)]),('tie',2.6,[]),('tread',2.6,[]),('drop',2.6,[]),('haul',3.0,[(73,1.40)]),('rule',3.9,[(74,.54)]),('pan',2.6,[]),('zero',2.8,[(75,1.45)]),('offer',2.6,[(76,.85)]),
('gride',3.4,[(77,1.95)]),('sride',2.8,[(78,.55)]),('lride',2.6,[]),('aride',3.8,[(79,.35)]),('dash',3.2,[]),('leap',2.8,[]),('done',3.2,[(80,.40)]),
('price',3.2,[(81,.95)]),('fee',3.6,[(82,.35)]),('trail',3.6,[]),('thud',3.2,[(83,.80)]),('back',2.8,[(84,.50)]),('wrong',4.4,[(85,.30),(86,2.37)]),('half',2.6,[]),('noread',2.6,[]),('voice',3.6,[(87,.15)]),('take',3.4,[]),('nine',2.2,[]),
('catch',2.8,[]),('ask',4.6,[(88,.35),(89,2.30)]),('thanks',4.6,[(90,.35),(91,2.75)]),('squeeze',4.0,[(92,1.75)]),('letgo',2.6,[]),('fall',4.4,[(93,.50)]),('why',4.4,[(94,.45)]),('shout',2.6,[(95,.75)]),('land',2.4,[]),('eyes',3.0,[]),('ting',4.8,[(96,.90)])]
IN=dict(rope=1.75,goal=1.70,tread=1.45,drop=1.30,haul=1.35,rule=1.02,pan=1.35,zero=1.35,offer=1.25,gride=1.75,aride=2.0,dash=1.60,leap=1.50,done=1.75,price=1.60,fee=1.90,trail=1.90,wrong=2.32,voice=2.10,take=1.80,catch=1.35,ask=2.20,thanks=2.55,squeeze=1.65,letgo=1.20,fall=2.30,why=2.20,ting=2.60)
INS={k:(v if isinstance(v,list) else [v]) for k,v in IN.items()}
AT={k:(e[0],t) for e in E for k,t in e[2]}
ST={};DUR={};t=0
for e in E:DUR[e[0]]=round(e[1]*30)/30;ST[e[0]]=t;t+=DUR[e[0]]
TOTAL=t
N30=lambda s:round((ST[s]+DUR[s])*30)-round(ST[s]*30)
CUT=lambda S:sorted([ST[s] for s in S if ST[s]>0]+[ST[a]+b for a,L in INS.items() for b in L if a in S])
if __name__=='__main__':
    seg=[]
    for s in DUR:c=[0]+INS.get(s,[])+[DUR[s]];seg+=[(round(b-a,2),s) for a,b in zip(c,c[1:])]
    print('total',round(TOTAL,2),'shots',len(E),'pieces',len(seg),'average',round(TOTAL/len(seg),2),'longest',sorted(seg)[-4:],'shortest',sorted(seg)[:3],'frames',sum(N30(s) for s in DUR));print({s:round(ST[s],1) for s in ST})
    import subprocess,os
    for e in E:
        for k,t0 in e[2]:
            f=f'vf/{k}.wav'
            if not os.path.exists(f):print('no file',k);continue
            d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
            if t0+d>e[1]+.02:print('LINE TOO LONG',e[0],k,round(t0+d-e[1],2))
