from h8 import *
@shot(3)
def t1():
    S=nook(sign=0);L=light8();m=Mochi();n,P=ren6();GX=LT_(0,(0,3,2),(0,1,0))
    def f(t,u):
        k=round(t*30);S['tick'](t);P.sway(t,.03,4);use(n,0,0,0,.5);tags(1,n);fst(n,-1.25,.2,.45,lead=.1);both(n,.55,.2,.4);mlook(n)
        if k<5:m.lab(0);m.set(.75,0,.2,-.25,op=.36,t=t);LK((.1,1.75,7.4),(-.1,1.75,0),48,0,focus=(0,1,.3),f=7)
        elif k<10:m.lab(1);m.set(0,0,.2,-.2,op=.75,brow=.35,eye=1,arm=(.9,.9),arx=(.5,.5),tong=.0);use(n,0,-60,0,0);pos(n['root'],0,-60,0);LK((.1,1.1,4.6),(0,.85,0),40,0,focus=(0,1,.6),f=6)
        elif k<15:m.lab(1);m.set(0,0,.2,-.2,op=.30,happy=1,blush=1,arm=(.5,.5));use(n,0,-60,0,0);pos(n['root'],0,-60,0);LK((.1,1.1,4.6),(0,.85,0),40,0,focus=(0,1,.6),f=6)
        elif k<20:m.stamp(1);m.set(0,0,.2,.35,op=.45,tear=1,brow=-.4,ly=.6,t=t,tong=1,hang=1,arm=(.2,1.9));use(n,0,-60,0,0);pos(n['root'],0,-60,0);LK((.1,1.1,4.6),(0,.85,0),40,0,focus=(0,1,.6),f=6)
        elif k<25:m.set(0,0,-1.2,0,op=.5,king=1,brow=.5,sc=1);LK((.0,2.0,9.4),(0,4.2,-3),58,0,focus=(0,2,-2),f=9)
        else:m.set(.5,0,1,0);LK((1.2,1.6,7.0),(-1.3,1.0,-2.4),38,0,focus=(-2,1,-2),f=7)
    return f
@shot(3)
def t2():
    S=plaza(gate=0);L=LR(rev=0,tz=2);w=Sweeper();m=Mochi();n,P=ren6();e=Expired();j=Job8();st=Stamp8();D=DUST(60,6,(0xd8d0f0,0xffe2b0,0xffffff),.14,7)
    def f(t,u):
        k=round(t*30);S['tick'](t);P.sway(t,.03,4);use(n,0,0,0,PI);tags(1,n);fst(n,-1.1,1.2,PI,lead=.1);both(n,.55,.2,.4);mlook(n);m.set(.9,0,1.2,PI);w.set(0,-11,0,t,roll=t,spin=t*3,scan=None if k<5 else 0);w.pipe((3.2,10.5,-15),(3.6,15,-13),(4.2,13,-6),(3.4,7.2,-5.4));D.tick(.5+t,0,.2,-9,1.4)
        e.set(-60,0,0);j.set(0,-60,0,0);st.set(-60,0,0)
        if k<5:LK((1.0,1.9,8.4),(0,4.8,-9),56,0,focus=(0,3,-4),f=14)
        elif k<10:w.sign(1);LK((.4,3.6,1.5),(0,4.6,-11),60,0,focus=(0,4,-10),f=14)
        else:
            w.set(0,-60,0);w.pipe((0,-60,0),(0,-61,0),(0,-62,0),(0,-63,0));e.set(-1.2,2.3,-1,0);j.set((k//3)%3,.9,2.4,-1,0);st.set(0,.5,-1,.3,.3);LK((0,1.9,6),(0,1.6,-1),46,0,focus=(0,2,-1),f=8)
    return f
@shot(3)
def t3():
    k0=0;B=belly();L=light8();n,P=ren6()
    def f(t,u):
        B['tick'](t);use(n,0,0,0,PI);fst(n,0,0,0);mlook(n);both(n,.5,.2,.4);tags(0,n);LK((0,1.9,7),(0,2.4,0),50,0,focus=(0,2,0),f=7)
    return f
@shot(3)
def t4():
    S=nook(star=0,king=0);L=light8(.42);h=Shadow8();m=Mochi()
    def f(t,u):
        k=round(t*30);S['tick'](t);m.set(1.9,0,-1.2,-2.4,op=.5)
        if k<5:h.set(t,man=(-.8,1),arms=(1.2,1.2),box=(.9,0))
        else:h.set(t,man=(-1.8,-1),walk=t*2,arms=(.2,-.2),wave=2.6,cloak=(.9,1.5,1.0,.6),box=(.9,0))
        LK((.2,2.0,6.4),(0,3.0,-4),52,0,focus=(0,2,-3),f=9)
    return f
