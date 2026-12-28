"""gait test strip + slip measurement"""
from move8 import *;from st8 import *;import cv2
ids=sys.argv[1].split(',');run=float(sys.argv[2]);out=sys.argv[3];N=8;rows=[]
for id in ids:
    s=scene(230,270,8);studio();ch=Char(id);g=ch.d['gait'];D=g['stride']*ch.S*(.88+.80*run);v=D/(1.02 if not run else .62);fl=boxm((90,90,.1),mat('flr',0xc9cedb),0);fl.location=(0,0,-.05);cv_=cam((0,0,0),(0,1,0),50,3.9);row=[];dt=1/24;prev={};slip=[];pen=0;reach=0
    for k in range(48+N*3):
        t=k*dt;p=locomote(ch,v*t,PI/2*1.0,(0,0,0),run);p['face']=face8.expr('determined' if run else 'neutral');ch.pose(p,dt);reach=max(reach,ch.slip)
        for sd in 'LR':
            q=p['foot'+sd];xy=np.array(q[0])
            if q[0][2]<1e-6 and sd in prev and prev[sd][2]<1e-6:slip.append(np.linalg.norm(xy-prev[sd]))
            prev[sd]=xy
        if k>=48 and (k-48)%3==0:
            ch.apply(t);x=v*t;cv_.location=(x+2,-12,1.9);cv_.rotation_euler=(V((x,0,1.75))-V((x+2,-12,1.9))).to_track_quat('-Z','Y').to_euler();s.render.filepath='/tmp/claude-0/s/924393148190/scratchpad/v10/_g'+out;fl.location=(x,0,-.05);bpy.ops.render.render(write_still=True);row.append(cv2.imread('_g'+out))
    rows.append(np.hstack(row));print('GAIT',id,'slip per frame',round(max(slip),5),'leg reach error',round(reach,4),flush=True)
cv2.imwrite(out,np.vstack(rows))
