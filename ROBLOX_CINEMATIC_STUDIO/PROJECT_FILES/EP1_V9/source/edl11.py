"""V9 edit. id: seconds, [(voice,start)], stage from V7, inner camera cuts"""
FPS=24
E=[('edge',3.7,[(1,.4)],[1.75]),('ride',3.3,[(2,.3)],[]),('ride2',1.9,[],[]),('shopw',1.7,[],[]),('mom1',2.4,[(3,.3)],[]),('eat',3.3,[(4,.15)],[2.4]),('mom2',3.4,[(5,.2)],[2.3]),('sad',4.0,[(6,.2)],[2.0]),
('kan1',3.5,[(7,.2)],[1.75]),('jump',2.9,[(8,.1)],[1.3]),('kan2',2.7,[(9,.3)],[]),('kan3',2.1,[],[]),('ride3',2.0,[],[]),('tower',3.8,[(10,.3)],[2.1]),('door',2.9,[(11,.75)],[]),('label',2.75,[(12,.25)],[]),('open',2.0,[],[]),('behind',2.3,[],[]),
('kil1',3.2,[(13,.25)],[1.7]),('chain',2.4,[],[1.2]),('beg',4.1,[(14,.25)],[2.2]),('ringc',2.4,[(21,.3)],[.95,1.7]),('kil2',3.4,[(15,.35)],[1.6]),('push',1.75,[],[]),('fall',3.4,[(16,.35)],[1.9]),('mom3',3.4,[],[1.7]),
('void1',2.8,[(17,.3)],[]),('void2',2.8,[],[]),('void3',2.9,[(18,.25)],[]),('body',2.6,[],[]),('wake',3.0,[(19,.25)],[1.6]),('hands',2.4,[],[1.2]),('dragon',4.0,[(20,1.6)],[1.55]),('note',3.1,[],[1.7]),
('twalk',3.0,[],[]),('tfoe',2.2,[],[]),('tclash',2.5,[],[]),('tiris',2.1,[],[]),('tgolem',2.6,[],[]),('talden',2.8,[],[]),('tform',2.6,[],[]),('tend',3.4,[],[])]
D={e[0]:round(e[1]*FPS)/FPS for e in E};N_={k:round(v*FPS) for k,v in D.items()};ORDER=[e[0] for e in E];VO={e[0]:e[2] for e in E};ST={};t=0
for s in ORDER:ST[s]=t;t+=D[s]
TOTAL=t;CUTS=sorted([ST[s] for s in ORDER if ST[s]>0]+[ST[e[0]]+c for e in E for c in e[3]])
if __name__=='__main__':
    c=[0]+CUTS+[TOTAL];g=[b-a for a,b in zip(c,c[1:])];print(round(TOTAL,2),sum(N_.values()),'shots',len(g),'avg',round(TOTAL/len(g),2),'max',round(max(g),2))
    import subprocess
    for e in E:
        for k,s in e[2]:
            d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'../v9/vf/{k}.wav']))
            if s+d>e[1]-.05:print('LONG',k,e[0],s+d,e[1])
