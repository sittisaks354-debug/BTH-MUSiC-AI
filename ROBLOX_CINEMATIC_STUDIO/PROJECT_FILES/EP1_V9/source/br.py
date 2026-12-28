"""bridge: V7 photographed sets (Y-up helpers) + V8 anime cast (Z-up) + V8.1 weapons, in one Blender scene"""
import sys,os,math,random,time
B='/tmp/claude-0/s/924393148190/scratchpad/'
sys.path[:0]=[B+'v9']
import film9 as F9, film7 as F7, sets9 as S9, film as FV7, perf, rig, real, lib
sys.path[:0]=[B+'v10'];os.environ['DB81']=B+'g81/db.json';os.chdir(B+'v10')
import film8 as F8, gear8 as G8, face8, body8, bpy
from film8 import *
C=lambda x,y,z:(x,-z,y)            # V7 (x,up,toward camera) -> Blender
DUR7=F9.DUR
class Stage:
    """a V7 set with its lights, rain-wet floor and moving props; its old actors are shrunk to nothing"""
    def __init__(s,sid,w,spp,th,fn=None):
        F7.SID=sid;FV7.SH={};s.sc=real.setup(w,spp,th);real.wetness(0);F7.NOWT=FV7.NOW=0;s.ghost=[]
        P,Q=perf.reg,None
        def reg(J,*a,**k):r=P(J,*a,**k);s.ghost.append(J);return r
        perf.reg=reg
        try:s.f=(fn or F9.FN[sid])()
        finally:perf.reg=P
        for m in bpy.data.materials:m.name='v7_'+m.name
        s.sid=sid;s.pre=[o.name for o in bpy.data.objects]
    def tick(s,t,u):
        F7.NOWT=FV7.NOW=t;s.f(t,u);F7.ripple(t)
        for J in s.ghost:J['root'].scale=(0,0,0)
    def cam7(s):return rig.CAM
