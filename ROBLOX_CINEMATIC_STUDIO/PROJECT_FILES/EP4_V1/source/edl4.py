"""EP.4 edit list. id, seconds, [(voice id, start)]. IN = second camera inside a shot"""
E=[('load',2.7,[(51,.50)]),('goal',4.0,[(52,.25)]),('want',2.6,[]),('dim',2.4,[]),('fork',3.5,[(63,.25)]),
('cute',3.0,[]),('swarm',3.2,[(53,.20)]),('bash',2.6,[]),('spell',3.5,[(56,.20)]),('king',3.2,[]),('gulp',2.7,[]),('help',3.2,[(54,.80)]),('rule',3.1,[(55,.30)]),
('sniff',3.3,[]),('pull',2.9,[]),('idea',2.6,[]),('walkin',3.2,[]),('deliver',3.0,[(24,.55)]),('taste',3.2,[]),('swell',2.6,[]),('pop',2.8,[]),
('swap',3.3,[(57,1.60)]),('proud',3.5,[(58,.45)]),('shard',2.7,[]),('flask',4.0,[(60,2.28)]),('ask',3.3,[(59,.45)]),('home',3.6,[(18,.50)]),('tear',2.2,[]),('lastrun',3.4,[]),
('gate',3.2,[]),('nine',3.6,[]),('count',4.4,[(13,.35),(61,2.35)]),('hook',2.6,[]),('note',3.5,[]),('door',3.7,[(25,2.75)]),('open',3.1,[(62,1.25)]),('step',2.6,[]),('hand',5.4,[(27,.85)])]
IN=dict(goal=2.0,fork=1.55,cute=1.75,swarm=1.75,bash=1.25,spell=1.85,king=1.7,rule=2.15,sniff=1.75,pull=1.6,idea=1.4,taste=1.5,swell=1.35,pop=1.25,swap=1.45,proud=1.95,shard=1.5,flask=2.1,lastrun=1.8,count=2.15,note=1.5,door=2.2,hand=2.3)
IN={k:v for k,v in IN.items() if v}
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
