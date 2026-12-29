"""mkw.py out.json id[:frames] ... : motion jobs from the shot list (picture k2/id.png)"""
import json,sys
from shots import S
D={x['id']:x for x in S};O='/tmp/claude-0/s/924393148190/scratchpad/ep60/e1/k2/';X=" Premium stylised 3D animated film, smooth natural motion, sharp clean details."
try:from motion import M
except Exception:M={}
J=[]
for a in sys.argv[2:]:
    i,_,f=a.partition(':');J.append(dict(id=i,image=O+i.split('_')[0]+'.png',w=480,h=832,f=int(f or 49),seed=3,prompt=M.get(i,D[i.split('_')[0]]['m'])+X))
json.dump(J,open(sys.argv[1],'w'));print([(j['id'],j['f']) for j in J])
