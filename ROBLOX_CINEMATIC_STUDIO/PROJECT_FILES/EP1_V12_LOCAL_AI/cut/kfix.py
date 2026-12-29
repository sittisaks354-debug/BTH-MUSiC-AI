"""kfix.py id... : HD key picture (1080x1920) with real Thai signs instead of drawn letters -> ku/id.png, and the same picture small for the motion model -> k2/id.png"""
import sys,os,cv2,numpy as np;sys.path.insert(0,'../fx')
import sr
from live import harmonic
S=1.875
W={'S12b':[dict(q=[(541,223),(603,218),(606,331),(545,328)],wipe=[(551,231),(577,229),(577,317),(552,319)],t='ya',blur=2.2,a=.92)],
 'S11b':[dict(q=[(51,41),(147,195),(145,292),(47,166)],wipe=[(60,72),(143,203),(141,274),(55,170)],t='laundry',blur=1.6,a=.92),dict(q=[(444,253),(546,76),(550,194),(446,340)],wipe=[(454,247),(532,118),(535,215),(456,312)],t='noodle',blur=1.8,a=.92),dict(q=[(388,318),(425,317),(426,410),(389,411)],wipe=[(393,324),(420,324),(420,405),(394,405)],t='ya',blur=2.2,a=.9)],
 'S11':[dict(q=[(52,42),(152,193),(149,291),(47,167)],wipe=[(66,95),(146,215),(146,268),(62,170)],t='laundry',blur=1.6,a=.92),dict(q=[(449,247),(550,72),(553,192),(450,337)],wipe=[(459,238),(539,128),(541,196),(459,306)],t='noodle',blur=1.8,a=.92),dict(q=[(393,313),(430,313),(430,404),(392,404)],wipe=[(400,319),(423,319),(423,399),(400,399)],t='ya',blur=2.2,a=.9)],
 'S12':[dict(q=None,wipe=[(549,228),(576,226),(576,318),(549,316)])]}
# a tighter frame than the picture that was made: x, y, width (576x1024 pixels). used when the edge of the picture shows something that cannot be
CROP={'S13':(74,10,444)}
def warp(txt,q,sz):
    h,w=txt.shape[:2];H=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(q)*S);k=max(1,int(min(w/np.linalg.norm(np.float32(q[1])-q[0])/S,4)));T=cv2.GaussianBlur(txt,(0,0),k*.45) if k>1 else txt
    return cv2.warpPerspective(T,H,sz,flags=cv2.INTER_AREA if 0 else cv2.INTER_LINEAR)
def run(n):
    K=cv2.imread(f'o/{n}.png')
    if n in CROP:x,y,w=CROP[n];h=round(w*16/9);K=cv2.resize(K[y:y+h,x:x+w],(576,1024),interpolation=cv2.INTER_LANCZOS4)
    U=sr.up(K);sz=(1080,1920)
    for s in W.get(n,[]):
        M=np.zeros((1920,1080),np.uint8);cv2.fillPoly(M,[np.int32(np.float32(s['wipe'])*S)],255);U=harmonic(U,M>0)
        if s.get('t'):
            t=cv2.imread(f"../tx/p/{s['t']}.png",-1).astype(np.float32);a=t[...,3:]/255;p=np.dstack([t[...,:3]*a,a*255]);o=warp(p,s['q'],sz);o=cv2.GaussianBlur(o,(0,0),s.get('blur',1.));A=o[...,3:]/255*s.get('a',1.);U=U*(1-A)+o[...,:3]*s.get('a',1.)
    cv2.imwrite(f'ku/{n}.png',np.uint8(np.clip(U,0,255)));cv2.imwrite(f'k2/{n}.png',cv2.resize(np.uint8(np.clip(U,0,255)),(576,1024),interpolation=cv2.INTER_AREA));print('ku',n,flush=True)
if __name__=='__main__':
    for n in sys.argv[1:]:run(n)
