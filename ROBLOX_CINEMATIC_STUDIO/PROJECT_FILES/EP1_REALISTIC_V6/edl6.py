# id, seconds, [(line id, start in shot)], mist, rain(0-1)
E=[('phone',3.75,[(1,.4)],.3,1.0),('ride',3.4,[(2,.4)],.5,1),('ride2',2.25,[],.6,1),('mom1',2.75,[(3,.25)],.1,0),('eat',2.6,[(4,.3)],.25,.5),('mom2',3.33,[(5,.25)],.1,0),
('sad',4.17,[(6,.2)],.25,.5),('kan1',3.67,[(7,.2)],.2,0),('jump',3.1,[(8,.1)],.25,.5),('kan2',2.4,[(9,.4)],.2,0),('tower',3.33,[(10,.3)],.8,1),('door',3.0,[(11,.85)],.5,1),
('label',3.0,[(12,.25)],.3,.7),('open',2.25,[],.35,.7),('behind',2.25,[],.6,1),('kil1',3.5,[(13,.25)],.6,1),('beg',4.17,[(14,.25)],.5,1),('kil2',3.83,[(15,.6)],.6,.5),('fall',3.17,[(16,.7)],.3,1),
('void1',2.5,[(17,.3)],.35,0),('void2',3.0,[],.2,0),('void3',2.83,[(18,.25)],.2,0),('wake',2.92,[(19,.25)],.1,0),('dragon',3.42,[(20,.6)],.2,0)]
FPS0=12;ST={};DUR={};t=0
for e in E:DUR[e[0]]=round(e[1]*12)/12;ST[e[0]]=t;t+=DUR[e[0]]
TOTAL=t
if __name__=='__main__':
    import subprocess
    print(TOTAL,TOTAL*12)
    for e in E:
        for k,s in e[2]:d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'vf/{k}.wav']));print(k,e[0],round(s+d,2),e[1],'OK' if s+d<e[1]-.05 or e[0]=='void1' else 'LONG')
