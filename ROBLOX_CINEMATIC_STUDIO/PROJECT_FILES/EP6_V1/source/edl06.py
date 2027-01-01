"""EP.6 edit list. id, seconds, [(voice id, start)]. IN = second camera inside a shot"""
E=[('parcel',3.6,[(97,1.05)]),('who',3.2,[(98,.25)]),('howl',2.6,[]),('lamp',3.0,[]),('names',2.8,[(99,.85)]),('music',3.0,[]),('lick',3.0,[]),('eat',2.4,[(100,.55)]),('blind',2.8,[]),('pack',2.8,[(101,1.30)]),('all',2.4,[]),
('flee',3.4,[(102,.45)]),('shoe',3.2,[]),('mine',3.4,[(103,.80)]),('sweep',3.0,[]),('near',3.6,[(104,.25),(105,1.95)]),('nope',2.2,[(106,.30)]),('wolf',2.8,[]),('case',2.6,[(107,.95)]),('slide',3.2,[]),('lean',3.0,[(108,.35)]),('lost',2.8,[]),
('end',2.4,[(109,.60)]),('glide',3.2,[(110,1.50)]),('rain',2.6,[]),('wheel',3.2,[(111,1.20)]),('decoy',3.0,[(112,.35)]),('turn',2.6,[]),('dead',3.0,[(113,1.10)]),('here',3.2,[(114,.45)]),('sniff',3.0,[]),('choose',3.4,[]),('hug',3.6,[(115,1.20)]),
('claw',2.2,[]),('still',3.0,[]),('ask',3.4,[(116,.55)]),('can',3.0,[(117,.45)]),('always',4.2,[(118,.40)]),('press',4.8,[])]
IN=dict(parcel=1.80,who=1.55,lamp=1.45,names=1.40,music=1.60,lick=1.50,blind=1.50,pack=1.25,flee=1.80,shoe=1.70,mine=1.75,sweep=1.50,near=1.85,wolf=1.40,slide=1.60,lean=1.55,lost=1.45,glide=1.45,wheel=1.60,decoy=1.50,dead=1.50,here=1.95,sniff=1.55,choose=1.80,hug=1.90,still=1.50,ask=1.80,always=2.20,press=2.40)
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
