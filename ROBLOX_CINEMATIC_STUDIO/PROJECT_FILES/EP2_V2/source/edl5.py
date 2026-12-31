"""EP.2 V2 edit list: one goal, one clock, one straight line. id, seconds, [(voice id, start)]. OFF = seconds skipped at the head of a shot kept from V1"""
E=[('turn',2.7,[(1,.55)]),('slip1',3.6,[(2,1.25)]),('vanish',2.0,[]),('slip2',3.0,[(3,1.0)]),('flip',3.0,[]),('fade2',2.6,[]),('lift',4.2,[]),
('gui1',2.4,[]),('desk',2.3,[(9,1.45)]),('say1',2.6,[(10,.45)]),('hush',2.4,[]),('pamcu',3.0,[(11,.35)]),('drag',2.8,[(12,1.0)]),('fingers',4.8,[(13,.25),(14,2.25)]),('clock',1.8,[]),('solve',3.6,[(17,.25)]),
('burst',2.4,[]),('slam',2.8,[]),('eyes',2.2,[]),('guard',2.8,[]),('blind',4.0,[]),('tick',2.4,[]),('bounce',2.8,[]),('fly',3.4,[]),('skid',2.4,[]),('fadem',3.2,[(6,.9)]),('dive',2.4,[]),('one',3.0,[(25,1.35)]),('deliver',3.8,[(24,.72)]),('saved',2.6,[]),
('horn',2.7,[(18,.75)]),('hero',3.4,[]),('see',2.6,[]),('cupfall',2.5,[]),('cupback',3.6,[(19,1.6)]),('name',2.7,[(20,.75)]),('stare',2.2,[]),('offer',4.6,[(21,.45)]),('dejavu',2.4,[]),('take',2.4,[(22,.45)]),('found',6.0,[(23,2.35)])]
OFF=dict(desk=.9,clock=.9)
NEW='flip fade2 lift gui1 solve burst slam eyes guard blind tick bounce fly skid fadem dive one deliver saved'.split()
IN=dict(slip1=2.5,lift=2.3,fingers=2.05,solve=53/30,blind=2.0,deliver=1.9,hero=2.0,cupback=1.45,offer=2.55,found=3.45)
AT={k:(e[0],t) for e in E for k,t in e[2]}
ST={};DUR={};t=0
for e in E:DUR[e[0]]=round(e[1]*30)/30;ST[e[0]]=t;t+=DUR[e[0]]
TOTAL=t
N30=lambda s:round((ST[s]+DUR[s])*30)-round(ST[s]*30)
CUT=lambda S:sorted([ST[s] for s in S if ST[s]>0]+[ST[a]+b for a,b in IN.items() if a in S])
# the bell clock: (film second it changes, what it shows). the town has no number with that digit in it, so 41 31 21 are missing too
def _hud():
    a=ST['solve']+1.95;L=[];s=[n for n in range(40,21,-1) if '1' not in str(n)]+[20];b=ST['tick']+.55;q=(b-a)/(len(s)-1)
    L=[(a+i*q,str(n)) for i,n in enumerate(s)]
    L+=[(ST['tick']+1.15,'9'),(ST['bounce']+.55,'8'),(ST['bounce']+2.0,'7'),(ST['fly']+.9,'6'),(ST['fly']+2.4,'5'),(ST['skid']+.9,'4'),(ST['fadem']+.7,'3'),(ST['dive']+.35,'2'),(ST['dive']+2.05,'x'),(ST['deliver']+.25,'')]
    return L,q
HUD,HQ=_hud()
if __name__=='__main__':print('total',round(TOTAL,2),'shots',len(E),'cuts',len(E)+len(IN),'average',round(TOTAL/(len(E)+len(IN)),2),'longest',max((DUR[s] if s not in IN else max(IN[s],DUR[s]-IN[s]),s) for s in DUR),'new frames',sum(N30(s) for s in NEW),'tick every',round(HQ,2));print([n for _,n in HUD])
