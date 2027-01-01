from world4 import *
import shots2 as S2
from shots4 import run
def std(J,x,z,y):use(J,0,0,0,y);pose(J);fst(J,x,z,y);arms(J);mlook(J)
@shot(3)
def tfor():
    S=forest();n=ren();T=Tower(n);a=alden3();g=gork();KEY(330,(-3,4.6,14),(0,2,7))
    def f(t,u):
        S['tick'](t);std(n,.1,7.6,.2);T.sway(t);std(a,-1.7,5.2,.3);std(g,2.0,5.0,-.3);LK((.5,2.6,17.5),(0,2.9,5),48,0,focus=(0,2.4,7.6),f=3)
    return f
@shot(3)
def tjel():
    S=forest();K=Jelly(king=1,alpha=.42);K.after();A=Jelly();B=Jelly(0xff8ac0);g=gork(shield=0);C=Num(['720'],1.7);s=serena();KEY(420,(-4,6,12),(0,3,0))
    def f(t,u):
        S['tick'](t);K.set(0,0,-4,0,7,1+.03*sin(t*4),open=.20,brow=.4);K.lick((2.2,3.0,4.0),1);C.at(0,0,11.4,-4,1);std(g,.0,-3.2,.1);g['root'].location.z+=.5;A.set(-1.7,0,6,.3,1.1,1);B.set(2.0,0,5,-.3,1.0,.85,open=.3);std(s,1.5,2.5,-2.6);LK((.3,3.4,20),(0,4.6,-4),48,0,focus=(0,3,-1),f=5)
    return f
@shot(3)
def tgat():
    S=gate();n=ren();P=Pack4(n);a=alden3();l=livia();KEY(330,(-3,4.6,13),(0,2,5))
    def f(t,u):
        S['tick'](t);std(n,.1,5.6,PI-.3);P.sway(t);std(a,-1.8,4.2,.3);std(l,1.9,4.0,-.3);LK((.6,2.9,17.0),(0,4.0,-4),50,0,focus=(0,2.4,5),f=5)
    return f
@shot(3)
def twal():
    S=gate();KEY(300,(-2,4.6,2),(-7,3,-2.6))
    def f(t,u):S['tick'](t);LK((2.2,3.2,-1.8),(-7.4,3.4,-2.6),46,0,focus=(-7,3,-2.6),f=6)
    return f
for k in('tfor','tjel','tgat','twal'):S2.KEYS[k]=1
