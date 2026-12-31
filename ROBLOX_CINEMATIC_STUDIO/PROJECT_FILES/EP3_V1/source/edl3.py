"""EP.3 edit list. id, seconds, [(voice id, start)]. IN = second camera inside a shot"""
E=[('lace',3.0,[]),('gork',2.9,[(31,.30)]),('boss',2.7,[(26,.35)]),('pot',5.2,[(32,1.15)]),('stake',2.6,[]),('ser',3.4,[(33,.35)]),
('demo',2.8,[(34,.35)]),('whack',2.8,[(35,.62)]),('think',2.0,[]),('gate1',4.0,[]),('stroll',2.8,[(36,1.55)]),('ice',2.4,[]),('spill',3.2,[(45,.12)]),('catch',3.4,[]),
('door',4.2,[(37,1.0)]),('laughs',2.9,[(38,.35)]),('stuck',2.6,[]),('idea',3.0,[]),('aroma',2.6,[]),('sniff',2.6,[(39,1.05)]),('charge',2.2,[]),('launch',3.4,[(40,1.75)]),
('slide',3.0,[]),('bring',3.6,[(24,.55)]),('drop',3.8,[]),('out',2.6,[(42,1.35)]),('thanks',3.2,[(41,1.15)]),
('chair',2.8,[]),('soup',4.8,[(5,1.35)]),('bread',4.2,[(27,.95),(22,2.75)]),('under',2.2,[]),('names',4.2,[]),('glad',2.6,[]),
('shove',3.6,[]),('again',3.3,[]),('moon',3.8,[(43,1.55)]),('knife',2.8,[]),('mask',3.0,[(44,.85)]),('crack',5.2,[])]
IN=dict(lace=1.6,pot=[1.15,3.75],ser=2.4,whack=1.30,gate1=2.3,stroll=1.35,spill=1.5,catch=2.1,door=2.55,laughs=0,stuck=1.4,idea=1.5,launch=1.45,slide=1.85,bring=2.0,chair=1.55,drop=1.9,soup=2.0,bread=2.35,names=2.3,shove=2.2,again=[1.1,2.2],moon=1.4,crack=2.3)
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
