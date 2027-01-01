from h6 import *
@shot(3.0)
def ta():
    S=top6();n,P=ren6();light6();i=Imp();T=Tueng();h=Horde(6)
    def f(t,u):
        S['tick'](t);use(n,0,0,0,0);pose(n,torso=(.02,0,0));fst(n,0,0,0,lead=.1);both(n,.5,.5,.6);mlook(n,eye=1,smile=.3);tags(1,n);P.sway(t,.05,6);i.set(1.75,-.1,.9,-.5,.95,open=.5+.3*sin(t*5),arm=(1.0,.4),leg=(.3,-.3),t=t);T.set(-.9,1.2,1.4,.4,1,.3);[h.set(k,-4+1.6*k,-.2,-4,0,t) for k in range(6)]
        LK((.3,2.3,9.5),(.0,1.9,0),44,focus=(0,1.8,.5),f=5)
    return f
@shot(3.0)
def td():
    S=slope();n,P=ren6();light6(1,tz=0,ty=1);C=Case();w=Wolf();h=Horde(10)
    def f(t,u):
        Y=S['Y'];z=-2+0*t;S['tick'](t,z);C.set=0;ride(n,C,0,z,Y,S['ang'],t);C.roll(t*12);use(n,0,0,0,0);fst(n,0,z-.2,0,lead=.4,y=Y(z)+1.05);both(n,.9,.6,.3);mlook(n,eye=1.3,smile=-.3,mouth=.4);tags(1,n)
        w.gallop(1.0,Y(z-9),z-9,0,t,jaw=.5);[h.set(k,-4.5+1.0*k,Y(z-5-k%3),z-5-k%3,0,t) for k in range(10)]
        LK((1.2,2.4,z+9),(.1,3.0,z-3),48,focus=(0,1.8,z),f=6)
    return f
@shot(3.0)
def tc():
    S=alley();n,P=ren6();light6(1);w=Wolf();Q=Screen()
    def f(t,u):
        S['tick'](t);use(n,0,0,0,2.6);pose(n,torso=(.02,0,0));fst(n,-1.0,1.0,2.6,lead=.1);both(n,.5,.5,.6);mlook(n,eye=1,smile=.3);tags(1,n);w.prowl(.5,0,-9 if 0 else -2.0,.0,t,sc=1.4,jaw=.6);Q.set(1.1,2.5,2.2,-.2,.8)
        LK((-1.2,2.3,10),(.1,3.0,0),48,focus=(0,1.8,1.5),f=8)
    return f
