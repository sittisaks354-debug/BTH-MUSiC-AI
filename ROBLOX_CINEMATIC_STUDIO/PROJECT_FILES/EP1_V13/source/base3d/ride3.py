"""V13 scooter in the rain: bright neon dusk, courier's face readable, big splash, counter HUD goes on top later"""
import sys
from stair import *
import stair as ST,film7,film9
_rm=ST._rm;_o=ST._o
def lampkit(x,who=None):pass
def rideA():
    """front, low lens, he leans into the turn"""
    wetness(1);env('rained-street',1.25,1.2,cam=1.25,tint=(.95,.92,1.15));film.street(0);n,g=film7.riders(-14,4.6,0);k=rl((0,0,0),(0,0,1),700,(.86,.84,1),2.4);w=rl((0,0,0),(0,0,1),520,(1,.55,.62),1.4);c=rl((0,0,0),(0,0,1),360,(.45,.85,1),1.4);h=rl((0,0,0),(0,0,1),260,(1,.95,.85),.3);bokeh(120,((-60,-20),(3,14),(-9,9)),e=22)
    def f(t,u):
        x=g(t);fc(n,smile=.2,brow=-.35,eye=1,lx=.1,nob=t<.2);n['head'].rotation_euler[2]+=.05*sin(t*2);aim(k,(x+3.4,3.6,3.6),(x,2.1,0));aim(w,(x-1.2,4.2,-3.6),(x,2,0));aim(c,(x-2.4,3.4,4.2),(x,1.8,0));aim(h,(x+1.4,1.3,0),(x+7,.2,0))
        look((x+5.8-u*1.6,.75+u*.35,2.7-u*.9),(x+.1,1.85,.05),40,.06-u*.08,focus=(x+.2,2.5,.2),f=2.4)
    return f
def rideB():
    """close on the face under the helmet, wet, tired, eyes on the road"""
    wetness(1);env('rained-street',1.2,1.2,cam=1.1,tint=(.95,.92,1.15));film.street(0);n,g=film7.riders(-14,3.8,0);k=rl((0,0,0),(0,0,1),330,(.95,.93,1),1.8);w=rl((0,0,0),(0,0,1),420,(1,.5,.66),1.2);bokeh(120,((-60,-20),(3,14),(-9,9)),e=22)
    def f(t,u):
        x=g(t);q=ss(.9,1.4,t);fc(n,smile=-.15+.75*q,brow=-.7,browY=.3,eye=.92,lx=.25*sin(t*1.5),nob=t<.3);n['head'].rotation_euler[0]+=.05*sin(t*3);aim(k,(x+3.0,3.5,2.6),(x,2.6,0));aim(w,(x-1.4,3.9,-2.4),(x,2.6,0))
        look((x+3.5-u*.4,2.35+u*.1,1.75-u*.35),(x+.1,2.72,.05),33,-.04+u*.05,focus=(x+.35,2.75,.15),f=1.8)
    return f
DUR=dict(rideA=2.4,rideB=2.2,ride=2.4,ride2=1.9);film7.DUR.update(DUR);film7.FN['rideA']=rideA;film7.FN['rideB']=rideB
if __name__=='__main__':
    w,spp,out,th=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],int(sys.argv[4]);film7.RATE=24
    def su(*a):
        s=_o(*a);s.render.use_persistent_data=True;s.render.image_settings.quality=95;s.render.resolution_y=round(w*832/480);return s
    film7.setup=su;out=B_+'ep60/v13/b3d/'+out;os.makedirs(out,exist_ok=True)
    for a in sys.argv[5:]:
        i,q=a.split(':');N=round(film7.DUR[i]*24)
        fr=[round(float(x)*24) for x in q.split(',')] if '/' not in q else list(range(int(q.split('/')[0]),N,int(q.split('/')[1])))
        try:film7.run(i,fr,w,spp,th,out+'/%s_%03d.jpg',0)
        except Exception:import traceback;print('ERR',i,traceback.format_exc()[-1500:],flush=True)
