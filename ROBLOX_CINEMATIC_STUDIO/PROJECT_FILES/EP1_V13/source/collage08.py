"""collage08.py : guide for S08 (the student girl jumps and puts a teddy bear on his tower of boxes)"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/924393148190/scratchpad/ep60/v13/fix');from colg import *
import collage07 as c7
N1=cv2.imread(O+'N1.png');N=cv2.imread(O+'N2.png');Q=cv2.imread(O+'K_girl.png');MN=matte(N);M1=np.maximum(matte(N1),np.maximum(poly(N1.shape,[(160,908),(272,908),(276,972),(157,972)]),poly(N1.shape,[(314,908),(422,908),(426,972),(312,972)])));MQ=cut(Q,(44,104,476,866),[[(152,200),(240,120),(310,140),(366,200),(362,280),(345,352),(172,352)],[(160,380),(350,380),(374,600),(142,600)],[(112,392),(145,392),(150,560),(60,600)],[(372,392),(400,392),(456,600),(392,600)]])
def big(a,z=4):return cv2.resize(a,None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC)
def shr(a,like):return cv2.resize(a,(like.shape[1],like.shape[0]),interpolation=cv2.INTER_AREA)
P=lambda q,z=4:np.int32(np.float32(q)*z)
# his face: eyes squeezed shut, teeth together
f=big(N1);sk=[int(v) for v in np.median(N1[258:272,216:360].reshape(-1,3),0)]
for x0,x1 in((212,276),(306,370)):cv2.rectangle(f,tuple(P((x0,206)).tolist()),tuple(P((x1,258)).tolist()),sk,-1)
for q in([(222,212),(262,232),(222,252)],[(360,212),(320,232),(360,252)]):cv2.polylines(f,[P(q)],False,(26,22,24),36,cv2.LINE_AA)
cv2.rectangle(f,tuple(P((262,274)).tolist()),tuple(P((320,300)).tolist()),(30,24,40),-1);cv2.rectangle(f,tuple(P((265,277)).tolist()),tuple(P((317,297)).tolist()),(238,240,242),-1)
for x in(278,291,304):cv2.line(f,tuple(P((x,277)).tolist()),tuple(P((x,297)).tolist()),(120,116,130),4)
cv2.line(f,tuple(P((265,287)).tolist()),tuple(P((317,287)).tolist()),(120,116,130),4);N1=shr(f,N1)
# her laugh
f=big(Q);mx,my=257,322;cv2.fillPoly(f,[P([(mx-36,my-12),(mx+36,my-12),(mx+28,my+18),(mx+12,my+27),(mx-12,my+27),(mx-28,my+18)])],(34,22,70),cv2.LINE_AA);cv2.ellipse(f,tuple(P((mx,my+18)).tolist()),(4*17,4*8),0,0,360,(100,92,214),-1,cv2.LINE_AA);cv2.rectangle(f,tuple(P((mx-30,my-11)).tolist()),tuple(P((mx+30,my-3)).tolist()),(240,242,244),-1);Q=shr(f,Q)
def teddy(F,c,s,rot=0):
    lay=np.uint8(np.clip(F.im,0,255));z=8;w=lambda x,y:tuple(int(v*z) for v in(c[0]+s*(x*np.cos(rot)-y*np.sin(rot)),c[1]+s*(x*np.sin(rot)+y*np.cos(rot))));A=(44,86,132);B=(96,150,196);D=(30,62,100)
    for x,y,a,b,col in((-20,-46,11,11,A),(20,-46,11,11,A),(-20,-46,6,6,B),(20,-46,6,6,B),(0,14,27,30,A),(-26,4,11,19,A),(26,4,11,19,A),(-17,40,13,13,A),(17,40,13,13,A),(-17,42,8,8,B),(17,42,8,8,B),(0,16,16,19,B),(0,-27,27,24,A),(0,-19,13,10,B)):cv2.ellipse(lay,w(x,y),(int(a*s*z),int(b*s*z)),0,0,360,col,-1,cv2.LINE_AA,3)
    for x,y,a in((-10,-31,3.4),(10,-31,3.4),(0,-23,4)):cv2.ellipse(lay,w(x,y),(int(a*s*z),int(a*s*z)),0,0,360,(18,16,18),-1,cv2.LINE_AA,3)
    F.im=np.float32(lay)
g=(.95,1.,1.03)
bd=cv2.resize(c7.s5[190:969,137:576],(576,1024),interpolation=cv2.INTER_CUBIC);b=c7.backdrop();F=Frame(b)
B1=M1.copy();B1[330:720,0:158]=0;B1[330:720,406:576]=0
F.put(N1,B1,(100,40,476,990),(420,598),.72,4,g,sh=.3)                                                          # hero, body without arms
arm=M1*poly(N1.shape,[(92,350),(176,350),(172,470),(166,596),(66,596),(66,520)]);arr=M1*poly(N1.shape,[(404,350),(478,350),(516,520),(516,596),(414,596),(408,470)])
F.put(N1,arr,(400,346,520,600),(536,594),.72,-6,g);F.put(N,MN,(143,592,236,674),(546,708),.82,-6,g,mir=True)                  # far arm steadies himself
for cx,cy,w,h,r,t in((262,742,186,112,0,.98),(268,634,170,106,.04,1.04),(258,534,176,98,-.04,.97),(266,440,156,96,.05,1.03)):c7.box(F,cx,cy,w,h,.30,r,t)
c7.plant(F,(312,330),1.18)
QA=MQ.copy();QA[372:640,0:150]=0;QA[372:640,370:512]=0;QA[372:384,140:380]=MQ[372:384,140:380]
F.put(Q,QA,(120,100,400,868),(128,560),.74,-7,g,sh=.25)                                                          # girl in the air
aL=MQ*poly(Q.shape,[(112,386),(150,386),(152,470),(148,560),(140,634),(40,634),(36,540),(80,430)]);aR=MQ*poly(Q.shape,[(366,386),(404,386),(440,430),(478,540),(474,640),(384,640),(368,560),(364,470)])
teddy(F,(133,210),1.72,.05);F.put(Q,aL,(36,380,156,640),(40,366),.76,168,g,sh=.2,sy=1.22);F.put(Q,aR,(362,380,482,640),(222,366),.76,190,g,sh=.2,sy=1.22)     # both arms up, bear over her head on its way to the top
F.put(N1,arm,(62,346,180,600),(330,640),.74,14,g,sh=.25);F.put(N,MN,(143,592,236,674),(296,782),.92,10,g,sh=.25);F.put(N,MN,(536,592,630,674),(204,802),.80,-4,g,sh=.2)
F.save('/tmp/claude-0/s/924393148190/scratchpad/ep60/v13/fix/S08_col.png')
