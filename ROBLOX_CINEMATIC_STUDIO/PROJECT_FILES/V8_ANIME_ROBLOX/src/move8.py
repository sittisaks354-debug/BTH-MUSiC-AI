"""V8 motion: gaits with planted feet, keyframed acting, listening, breathing. Pure functions of time."""
from body8 import *
def K(t,*k):
    """eased keys (time,value) - values are numbers or tuples"""
    if t<=k[0][0]:return k[0][1]
    for (a,x),(b,y) in zip(k,k[1:]):
        if t<b:
            u=(t-a)/(b-a);u=u*u*u*(u*(6*u-15)+10);return tuple(p+(q-p)*u for p,q in zip(x,y)) if hasattr(x,'__len__') else x+(y-x)*u
    return k[-1][1]
def add3(a,b):return tuple(x+y for x,y in zip(a,b))
def idle(ch,t,k=1.):
    """alive while standing: weight shifts from leg to leg, breath, small head drift"""
    s=sum(map(ord,ch.id))%7;w=sin(t*.9+s)*k;b=sin(t*1.9+s);return dict(hip=(.030*w,0,-.022-.010*abs(w)),hipr=(0,.030*w,.02*w),spine=(.03+.012*b,-.045*w,-.03*w),br=b,shrug=.25*b*.5,head=(.015*b,.03*sin(t*.6+s),.025*w),armL=(.05+.02*b,.11,.15,.25+.03*b),armR=(.03-.02*b,.11,.15,.22+.02*w))
def locomote(ch,s,yaw,org,run=0.,**o):
    """s: distance travelled along the heading. The feet are placed on the ground from s alone, so they cannot slide."""
    g={**ch.d['gait'],**o};S=ch.S;D=g['stride']*S*(.88+.80*run);duty=lerp(g['duty'],.36,run);f=V((sin(yaw),-cos(yaw),0));r=V((cos(yaw),sin(yaw),0));O=V(org);c=s/D;tw=2*PI*c;p={}
    def foot(sd,g_,off):
        x=c+off;n=math.floor(x);u=x-n;pl=lambda m:D*(m-off)+D*duty/2;lat=g_*(ch.lx*.62+.03)*S;toe=yaw+g_*g['toe']
        if u<duty:
            v=u/duty;d=pl(n);pit=-.34*(1-ss(0,.16,v))*(1-run*.5)+(.62+.35*run)*ss(.62,1.,v)**1.3;h=0
        else:
            v=(u-duty)/(1-duty);e=ss(0,.96,v);d=lerp(pl(n),pl(n+1),e);pit=lerp(.62+.35*run,-.34*(1-run*.5),ss(.05,.85,v))+.35*run*sin(PI*v);h=g['lift']*(1+.9*run)*S*sin(PI*v**.85)+1e-5
        return ((O+f*d+r*lat+V((0,0,max(0,h)))),toe,pit),u
    (p['footL'],uL),(p['footR'],uR)=foot('L',1,0.),foot('R',-1,.5)
    # weight: lowest just after contact, highest over the standing leg
    ph=4*PI*c;bob=g['bob']*(1+.9*run);z=-.034-bob*.7+bob*cos(ph-(PI*duty*2)) if run<.5 else -.10+bob*sin(2*PI*((c*2)%1)-PI*.35)*1.1
    side=sin(tw+PI*.5-PI*duty+.25);q=sin(tw+PI*(.5-duty)+PI*.12)   # q: which leg is forward
    fl=cos(tw-PI*duty*.0)
    p['root']=tuple(O+f*s);p['yaw']=yaw;p['hip']=(g['sway']*side*(1-.5*run),0,z);p['hipr']=(.04+.10*run,-.055*side*(g['sway']/.05)**.5,g['twist']*fl)
    p['spine']=(g['lean']+.22*run,.05*side*(g['sway']/.05)**.5,-2.0*g['twist']*fl);p['head']=(g['chin']-.55*(g['lean']+.22*run)-.02*cos(ph),g['twist']*fl*.75,-.02*side)
    A=g['swing']*(1+.7*run);e0=g['elbow']+1.25*run;sw=cos(tw+.32)
    p['armL']=(-A*sw+.10*run,.10+.05*run,.18+.5*run,e0+.30*A*(1-sw)*.6);p['armR']=(A*sw+.10*run,.10+.05*run,.18+.5*run,e0+.30*A*(1+sw)*.6);p['wrL']=(.12*sw,0,0);p['wrR']=(-.12*sw,0,0);p['curlL']=p['curlR']=.45+.45*run;p['shrug']=.25*cos(ph);p['br']=sin(tw)
    return p
def over(p,**k):q=dict(p);q.update(k);return q
def blend(a,b,w,keys=None):
    """cross-fade two poses, e.g. walk into stand"""
    a,b={**REST,**a},{**REST,**b};r=dict(b)
    for k in(keys or ('root','hip','hipr','spine','head','armL','armR','wrL','wrR')):r[k]=tuple(x+(y-x)*w for x,y in zip(a[k],b[k]))
    for k in('yaw','curlL','curlR','shrug','br'):r[k]=a[k]+(b[k]-a[k])*w
    return r
def feet(ch,x,y,yaw,spread=0.,stag=0.,toe=None):
    """planted stance"""
    f=V((sin(yaw),-cos(yaw),0));r=V((cos(yaw),sin(yaw),0));t=ch.d['gait']['toe'] if toe is None else toe;w=(ch.lx+.03+spread)*ch.S;return {'footL':(V((x,y,0))+r*w+f*stag,yaw+t,0.),'footR':(V((x,y,0))-r*w-f*stag,yaw-t,0.)}
def step(a,b,t,t0,t1,lift=.12):
    """move one foot from stance a to b"""
    u=clamp((t-t0)/(t1-t0));e=u*u*(3-2*u);pa,ya,qa=a;pb,yb,qb=b;q=V(pa).lerp(V(pb),e)+V((0,0,lift*sin(PI*u)));return (q,lerp(ya,yb,e),lerp(qa,qb,e)+.45*sin(PI*min(1,u*1.6))*(u<.62)-.18*sin(PI*clamp((u-.6)/.4)))
