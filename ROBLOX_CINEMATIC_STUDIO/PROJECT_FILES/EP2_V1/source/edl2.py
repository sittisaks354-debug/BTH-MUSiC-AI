"""EP.2 edit list: one straight line in time. id, seconds, [(voice id, start)]"""
E=[('turn',2.7,[(1,.55)]),('slip1',3.6,[(2,1.25)]),('vanish',2.1,[]),('slip2',3.0,[(3,1.0)]),
('dep0',3.2,[]),('bowls',3.7,[(4,2.2)]),('wrong',3.0,[(5,.3)]),('tear',4.0,[(6,2.35)]),('hatcu',2.9,[]),('fear',5.5,[(7,.3),(8,2.1)]),('place',3.2,[]),
('gui0',2.7,[]),('desk',3.2,[(9,2.35)]),('say1',2.6,[(10,.45)]),('hush',3.2,[]),('pamcu',3.3,[(11,.35)]),('drag',3.2,[(12,1.0)]),('fingers',4.8,[(13,.25),(14,2.25)]),('nine',3.6,[(15,.75)]),('board',2.7,[]),('clock',2.7,[]),('card',2.5,[]),
('st0',2.9,[(16,.1)]),('gap',3.4,[]),('look',3.2,[(17,1.35)]),
('horn',2.7,[(18,.75)]),('hero',3.6,[]),('see',2.6,[]),('cupfall',2.5,[]),('cupback',3.6,[(19,1.6)]),('name',3.0,[(20,.75)]),('stare',2.5,[]),('offer',4.6,[(21,.45)]),('dejavu',2.7,[]),('take',2.6,[(22,.45)]),('sleeve',3.0,[]),('found',6.0,[(23,2.35)])]
IN=dict(bowls=2.0,look=1.3,slip1=2.5,tear=2.0,fear=1.95,fingers=2.05,hero=2.0,cupback=1.45,offer=2.55,found=3.45)   # second camera inside one take
AT={k:(e[0],t) for e in E for k,t in e[2]}
ST={};DUR={};t=0
for e in E:DUR[e[0]]=round(e[1]*30)/30;ST[e[0]]=t;t+=DUR[e[0]]
TOTAL=t
N30=lambda s:round((ST[s]+DUR[s])*30)-round(ST[s]*30)
CUT=lambda S:sorted([ST[s] for s in S if ST[s]>0]+[ST[a]+b for a,b in IN.items() if a in S])
if __name__=='__main__':print('total',round(TOTAL,2),'shots',len(E),'cuts',len(E)+len(IN),'average',round(TOTAL/(len(E)+len(IN)),2),'longest',max((DUR[s] if s not in IN else max(IN[s],DUR[s]-IN[s]),s) for s in DUR),'frames',round(TOTAL*30))
