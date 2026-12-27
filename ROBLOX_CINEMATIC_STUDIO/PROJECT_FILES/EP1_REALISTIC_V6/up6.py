# linear render -> bloom, film tone curve, AI upscale -> sr6/*.jpg
import sys,os,glob,numpy as np,cv2,time
cv2.setNumThreads(1);os.environ['TH']='1'
B='/tmp/claude-0/s/924393148190/scratchpad/';sys.path[:0]=[B+'v8',B+'sr']
os.chdir(B+'sr');import sr;os.chdir(B+'v8')
from ex import read,proc
P=proc('AgX - Medium High Contrast')
EXP=dict(kil1=1.7,kil2=1.35,behind=1.35,void1=1.15,void2=1.1,tower=1.75,fall=1.25,ride2=1.1,beg=1.15,door=1.15,phone=1.15)
def grade(p,sid):
    a,_,_=read(p);a=np.minimum(np.nan_to_num(a),40)*EXP.get(sid,1.05)
    l=a.max(2,keepdims=True);h=a*np.clip((l-1.1)/(l+1e-4),0,1);h=np.minimum(h,14);bl=0
    for s,w in((2,.10),(7,.06),(24,.045)):bl=bl+cv2.GaussianBlur(h,(0,0),s)*w
    st=cv2.GaussianBlur(h,(0,0),sigmaX=34,sigmaY=.9)*np.array([.5,.75,1.1],'f4')*.05
    a=(a+bl+st).astype('f4').copy(order='C');P.applyRGB(a);a=np.clip(a,0,1);return (a[:,:,::-1]*255+.5).astype('u1').copy()
def one(p):
    n=os.path.basename(p)[:-4];o=B+f'v8/sr6/{n}.jpg'
    if os.path.exists(o):return
    y=sr.up(grade(p,n.split('_')[0]),1);y=cv2.resize(y,(1080,1920),interpolation=cv2.INTER_AREA);cv2.imwrite(o+'.tmp.jpg',(y*255+.5).astype('u1'),[1,97]);os.replace(o+'.tmp.jpg',o)
def one30(p):
    n=os.path.basename(p)[:-4];o=B+f'v8/sr30/{n}.jpg'
    if not os.path.exists(o):
        y=cv2.resize(sr.up(grade(p,n.split('_')[0]),1),(1080,1920),interpolation=cv2.INTER_AREA);cv2.imwrite(o+'.tmp.jpg',(y*255+.5).astype('u1'),[1,97]);os.replace(o+'.tmp.jpg',o)
def SRC(x):return B+f"v8/{'fr7' if x.split('_')[0] in('dragon','kan1','kan2','wake','void2','void3') else 'fr3'}/{x}.exr"
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='t':
        for f in sys.argv[2:]:t=time.time();one(SRC(f));print(f,round(time.time()-t,2))
    else:
        i,m=int(sys.argv[1] if len(sys.argv)>1 else 0),int(sys.argv[2]) if len(sys.argv)>2 else 1
        from edl6 import DUR
        L=[f'{s}_{k:03d}' for s in DUR for k in range(round(DUR[s]*12)+1)][i::m]
        while 1:
            R=[x for x in L if not os.path.exists(B+f'v8/sr6/{x}.jpg')]
            if not R:break
            c=0
            for x in R:
                if os.path.exists(SRC(x)):one(SRC(x));c+=1
            if not c:time.sleep(5)
        print('UPDONE')
