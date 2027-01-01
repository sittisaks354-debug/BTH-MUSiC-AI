"""EP.7 edit list. id, seconds, [(voice id, start)]. IN = second camera inside a shot"""
E=[('back',3.0,[(119,.72)]),('fly',2.6,[]),('gate',3.0,[(120,1.95)]),('star',3.0,[(121,1.30)]),('me',2.6,[(122,.20)]),('terms',3.2,[(123,.20)]),('short',2.6,[(124,1.05)]),('law',3.2,[(125,.45)]),('punch',3.0,[]),('sorry',2.4,[(126,.20)]),('slap',3.0,[(127,1.20)]),
('queue',3.4,[(128,.75)]),('next',3.2,[(129,2.05)]),('num',2.6,[]),('pile',2.6,[]),('boom',2.8,[]),('old',3.2,[(130,.95)]),('small',3.6,[(131,1.15)]),('quake',2.6,[]),('giant',3.2,[]),('hide',2.6,[(132,1.35)]),('wrist',3.0,[(133,1.30)]),
('fist',2.6,[]),('warn',3.0,[(134,.45)]),('arms',4.2,[(135,.25)]),('hit',2.2,[]),('stand',3.2,[]),('crack',2.8,[]),('open',3.0,[(136,1.25)]),('ret',3.0,[]),('free',3.2,[]),('sign',3.0,[(137,.75)]),('tap',2.8,[]),
('lift',3.0,[]),('less',4.2,[(138,.20),(139,2.45)]),('step',2.2,[]),('drop',3.4,[]),('black',3.2,[]),('shut',4.8,[(140,.25)])]
IN=dict(back=1.40,fly=1.40,gate=1.70,star=1.15,terms=1.60,short=1.00,law=1.70,punch=1.55,slap=1.15,queue=1.75,next=1.60,pile=1.45,boom=1.25,old=1.60,small=1.80,quake=1.30,giant=1.70,hide=1.25,wrist=1.25,warn=1.50,arms=2.10,stand=1.60,open=1.15,ret=1.50,free=1.60,sign=1.50,tap=1.50,lift=1.60,less=2.40,drop=1.75,black=1.60,shut=[1.60,3.10])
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
