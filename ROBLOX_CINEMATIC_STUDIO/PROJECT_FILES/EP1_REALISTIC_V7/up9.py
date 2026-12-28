# linear render -> bloom, film tone curve, AI upscale -> sr6/*.jpg
import sys,os,glob,numpy as np,cv2,time
cv2.setNumThreads(1);os.environ['TH']='1'
B='/tmp/claude-0/s/924393148190/scratchpad/';sys.path[:0]=[B+'v9',B+'v8',B+'sr']
os.chdir(B+'sr');import sr;os.chdir(B+'v9')
from ex import read,proc
P=proc('AgX - Medium High Contrast')
EXP=dict(edge=1.25,door=1.3,label=1.1,behind=1.25,kil1=1.3,beg=1.1,push=1.35,fall=1.3,void1=1.4,void2=1.25,tower=1.3,ride=1.2,ride2=1.25)
def grade(p,sid):
    a,_,_=read(p);a=np.minimum(np.nan_to_num(a),40)*EXP.get(sid,1.05)
    l=a.max(2,keepdims=True);h=a*np.clip((l-1.1)/(l+1e-4),0,1);h=np.minimum(h,14);bl=0
    for s,w in((2,.10),(7,.06),(24,.045)):bl=bl+cv2.GaussianBlur(h,(0,0),s)*w
    st=cv2.GaussianBlur(h,(0,0),sigmaX=34,sigmaY=.9)*np.array([.5,.75,1.1],'f4')*.05
    a=(a+bl+st).astype('f4').copy(order='C');P.applyRGB(a);a=np.clip(a,0,1);return (a[:,:,::-1]*255+.5).astype('u1').copy()
def one(p):
    n=os.path.basename(p)[:-4];o=B+f'v9/sr/{n}.jpg'
    if os.path.exists(o):return
    y=sr.up(grade(p,n.split('_')[0]),1);y=cv2.resize(y,(1080,1920),interpolation=cv2.INTER_AREA);cv2.imwrite(o+'.tmp.jpg',(y*255+.5).astype('u1'),[1,97]);os.replace(o+'.tmp.jpg',o)
def one30(p):
    n=os.path.basename(p)[:-4];o=B+f'v9/sr30/{n}.jpg'
    if not os.path.exists(o):
        y=cv2.resize(sr.up(grade(p,n.split('_')[0]),1),(1080,1920),interpolation=cv2.INTER_AREA);cv2.imwrite(o+'.tmp.jpg',(y*255+.5).astype('u1'),[1,97]);os.replace(o+'.tmp.jpg',o)
if __name__=='__main__':
    i,m=int(sys.argv[1]),int(sys.argv[2])
    from edl9 import jobs
    L=[(r,f'{s}_{k:03d}') for s,r,k in jobs()][i::m]
    while 1:
        R=[(r,x) for r,x in L if not os.path.exists(B+f"v9/{'sr30' if r==30 else 'sr'}/{x}.jpg")]
        if not R:break
        c=0
        for r,x in R:
            p=B+f"v9/{'fr30' if r==30 else 'fr'}/{x}.exr"
            if os.path.exists(p):(one30 if r==30 else one)(p);c+=1
        if not c:time.sleep(5)
    print('UPDONE')
