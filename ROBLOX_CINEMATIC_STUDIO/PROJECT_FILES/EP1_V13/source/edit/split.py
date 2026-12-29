"""split.py: both sides of a phone call in one picture. the upper and the lower half are two living shots, parted by a slanted line of light"""
import cv2,numpy as np
from fxl import W,H
import fxl
E='/tmp/claude-0/s/924393148190/scratchpad/ep60/e13/'
def ease(u):u=np.clip(u,0,1);return u*u*(3-2*u)
def split(a,b,n,y=930,slant=70,t_in=.24,pulse=(190,235,255),T0=0.):
    """a, b: dict(clip, rate, start, cx, cy, z, grade, rain) for the upper and the lower side. cx, cy = point of the 1080x1920 shot that sits in the middle of its half"""
    S={}
    def files(p):
        if p['clip'] not in S:
            import fin;S[p['clip']]=fin.frames(dict(clip=p['clip'],n=n,start=p.get('start',0),rate=p.get('rate',.6),pp=1,match=p.get('match',1.)),f"{E}fin/{p['clip']}",pre=p.get('pre',1.))[1]
        return S[p['clip']]
    def half(p,k,t,u,mid):
        fr=cv2.imread(files(p)[k]).astype(np.float32)
        if p.get('rain'):fr=fxl.rain(fr,T0+t,p['rain'],near=.4)
        z=p.get('z',1.)*(1+.05*ease(u));M=np.float32([[z,0,W/2-z*p.get('cx',540)],[0,z,mid-z*p.get('cy',800)]]);fr=cv2.warpAffine(fr,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
        return fxl.grade(fr,**p['grade']) if p.get('grade') else fr
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32);d0=(yy-y)+(xx/W-.5)*2*slant      # >0 = lower side
    def g(t,k,u):
        e=ease(t/t_in);off=(1-e)*620;A=half(a,k,t,u,y*.5-off*.6);B=half(b,k,t,u,(H+y)*.5+off);d=d0-off*1.0
        m=np.clip(d+.5,0,1)[...,None];o=A*(1-m)+B*m;w=np.abs(d);core=np.clip(5.5-w,0,1);gl=np.exp(-w/16)*.55+np.exp(-w/70)*.20;sp=.75+.25*np.sin(xx/W*9-t*9)
        o=o*(1-core[...,None])+core[...,None]*np.float32([250,252,255]);return o+(gl*sp)[...,None]*np.float32(pulse)
    return g
