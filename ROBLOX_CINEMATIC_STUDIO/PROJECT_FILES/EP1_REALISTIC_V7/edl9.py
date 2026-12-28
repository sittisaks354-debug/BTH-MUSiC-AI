# id, seconds, [(voice id, start)], mist, rain
E=[('edge',3.75,[(1,.4)],.3,1),('ride',3.33,[(2,.35)],.5,1),('ride2',1.92,[],.6,1),('shopw',1.67,[],.5,1),('mom1',2.42,[(3,.3)],.1,0),('eat',3.25,[(4,.15)],.2,.4),('mom2',3.42,[(5,.2)],.1,0),('sad',4.0,[(6,.2)],.2,.4),
('kan1',3.5,[(7,.2)],.2,0),('jump',2.92,[(8,.1)],.2,.4),('kan2',2.75,[(9,.3)],.2,0),('tower',3.83,[(10,.3)],.7,1),('door',2.92,[(11,.75)],.5,1),('label',2.75,[(12,.25)],.3,.8),('open',2.0,[],.3,.8),('behind',2.33,[],.6,1),
('kil1',3.25,[(13,.25)],.6,1),('beg',4.08,[(14,.25)],.5,1),('ringc',2.5,[(21,.3)],.3,1),('kil2',3.5,[(15,.4)],.5,.8),('push',1.75,[],.5,1),('fall',3.42,[(16,.35)],.2,.6),
('void1',2.83,[(17,.3)],.35,0),('void2',2.83,[],.2,0),('void3',3.0,[(18,.25)],.2,0),('wake',3.0,[(19,.25)],.1,0),('dragon',4.0,[(20,1.1)],.2,0)]
ST={};DUR={};t=0
for e in E:DUR[e[0]]=round(e[1]*12)/12;ST[e[0]]=t;t+=DUR[e[0]]
TOTAL=t
# action too fast to interpolate is rendered at a true 30 fps: shot -> (first,last) second
FAST=dict(push=(0,9),fall=(0,9),dragon=(0,9),jump=(0,1.25),kil2=(.4,1.6),open=(0,.9))
N30=lambda s:round((ST[s]+DUR[s])*30)-round(ST[s]*30)
def jobs():
    J=[]
    for s in DUR:
        if s in FAST:a,b=FAST[s];J+=[(s,30,k) for k in range(round(a*30),min(N30(s)-1,round(b*30))+1)]
        if s not in('push','fall','dragon'):J+=[(s,12,k) for k in range(round(DUR[s]*12)+1)]
    return J
if __name__=='__main__':
    import subprocess
    print(round(TOTAL,2),len(jobs()))
    for e in E:
        for k,st in e[2]:d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'vf/{k}.wav']));print(k,e[0],round(st+d,2),e[1],'OK' if st+d<e[1]-.05 or e[0]=='void1' else 'LONG')
