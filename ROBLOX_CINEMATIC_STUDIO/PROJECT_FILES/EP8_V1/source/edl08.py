"""EP.8 edit list. id, seconds, [(voice id, start)]. IN = second camera inside a shot"""
E=[('stuck',3.2,[(141,1.35)]),('place',2.8,[(142,1.35)]),('open',2.4,[(143,.25)]),('chomp',2.6,[]),('inside',3.0,[(144,1.25)]),('spit',2.4,[]),('king',3.4,[(145,1.10)]),('voice',2.8,[(146,.30)]),('tooth',2.8,[(147,1.75)]),('fear',2.6,[(148,.25)]),
('cute',3.2,[(149,.25)]),('growl',2.4,[]),('bread',3.2,[(150,1.85)]),('eat',3.2,[(151,.25)]),('army',3.4,[(152,.45)]),('bow',2.6,[]),('label',3.2,[(153,1.25)]),('wait',2.9,[(154,.30)]),('years',3.6,[(155,.15),(156,1.88)]),('shadow',3.8,[(157,1.70)]),
('alarm',3.0,[(158,.60)]),('truck',3.0,[]),('suck',2.6,[]),('catch',3.0,[]),('let',3.2,[(159,.60)]),('hold',2.6,[(160,.85)]),('block',3.0,[(161,.35),(175,1.65)]),('job',3.0,[(162,1.45)]),('name',3.2,[(163,.15),(164,2.35)]),('stamp',2.6,[]),
('back',2.8,[]),('candy',3.0,[(165,.25)]),('vow',6.0,[(166,.20),(167,3.70)]),('hide',2.9,[(168,.30)]),('cry',4.4,[(169,.25),(170,2.55)]),('gulp',3.6,[(171,2.55)]),('light',2.8,[]),('tags',2.8,[(172,1.45)]),('hook',6.2,[(173,.25),(174,3.15)])]
IN=dict(stuck=1.25,place=1.25,chomp=1.00,inside=1.15,spit=1.10,king=1.05,voice=1.65,tooth=1.35,fear=1.55,cute=1.75,growl=1.20,bread=1.60,eat=1.45,army=1.75,bow=1.25,label=1.15,years=1.85,shadow=1.75,alarm=1.20,truck=1.70,suck=1.30,catch=1.60,let=1.75,hold=1.45,block=1.45,job=1.35,name=[1.78,2.30],stamp=1.15,back=1.60,candy=1.60,vow=[2.00,3.60],hide=1.50,cry=2.45,gulp=[1.20,2.45],light=1.50,tags=1.35,hook=[1.60,3.05])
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
