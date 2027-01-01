from h7 import *
from world5 import _rm
@shot(3.0)
def tg():
    S=plaza();light7(1,tz=3);g=Giant();n,P=ren6();N=Num(['888'],1.9);C1=Chain(14);C2=Chain(14)
    def f(t,u):
        S['tick'](t);S['gate'].op(.5);g.set(0,0,-8.5,0,eye=1,brow=.2);g.arm('L',(4.2,1.3,-4.6),0);g.arm('R',(-3.8,5.5,-3.6),1 if t<1 else 2 if t<2 else 0,pole=(-1,0,0),to=None);N.at(0,0,13.6,-8)
        use(n,0,0,0,PI);fst(n,-.3,3.0,PI);both(n,.5,.5,.5);mlook(n);tags(1,n)
        LK((.6,2.2,13.5),(0,5.2,-4),54,focus=(0,3,0),f=12)
    def tk(t):
        bpy.context.view_layer.update();q=max(0,t-2.2)
        for k,C_,x in(('L',C1,8.0),('R',C2,-8.0)):p=g.A[k]['cuff'];C_.set((p.x,p.z,-p.y),(x,0,-9),.5,q,t)
    LATE.append(tk);return f
@shot(3.0)
def tl():
    S=lane();light7(1);n,P=ren6();B=LBox();R=Ring7();SC=Scroll7();C=counter();Q=[qcard(k) for k in(2,3,4)];T=Tueng()
    def f(t,u):
        S['tick'](t);S['smash'](t,[.5+.3*i for i in range(5)]);S['gate'].op(1-.2*t)
        use(n,0,0,0,PI-.5);fst(n,-1.2,2.0,PI-.5);both(n,.5,.5,.5);mlook(n);tags(1,n);B.set(.6,1.6,1.4,.3,1.0,ss(.3,.8,t),t,q=t-.3);R.set(.6,1.6,1.2,t,.3);SC.set(1.7,1.0,1+9*t);pos(C.G,-1.4,0,-.6);rot(C.G,0,.1,0)
        [(pos(q,-1.8+.5*i,2.9,1.0)) for i,q in enumerate(Q)];T.set(1.5,2.4,1.5,-.3,1,.3)
        LK((.3,2.3,9.0),(0,2.2,-4),50,focus=(0,2,1.5),f=9)
    return f
@shot(3.0)
def tp():
    S=plaza(gate=1);light7(1);n,P=ren6();L=[Parcel7(i) for i in range(5)];O=[oldbox(x) for x in('ได้ครับ','ไม่เป็นไร/ครับ','เดี๋ยวผม/ทำเอง')];SH=Shards();cr=crater();SC=None
    def f(t,u):
        S['tick'](t);S['gate'].op(.3);use(n,0,0,0,0);fst(n,-.0,3.0,0);both(n,.5,.5,.5);mlook(n);tags(1,n);y=0
        for i,p in enumerate(L[:4]):p.set(-2.2,y,2.2,.1*(-1)**i);y+=p.h_
        L[4].set(2.6,0,.5,-.2);[pos(o,-.9+.95*i,4.2,2.6) for i,o in enumerate(O)];SH.set(W(0,4.6,3.2),t*.3);cr(0,3,t)
        LK((.3,2.6,10.5),(0,2.7,0),52,focus=(0,2,2.5),f=9)
    return f
