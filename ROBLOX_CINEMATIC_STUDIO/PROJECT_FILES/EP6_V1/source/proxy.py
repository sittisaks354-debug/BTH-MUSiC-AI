"""layout check before the real frames exist: small frames -> finished stills with signs, clock and captions"""
import glob,json,re,sys,cv2,os,subprocess,numpy as np,edl06
sys.path.insert(0,'../ep02');from dev import dev
from concurrent.futures import ThreadPoolExecutor as X
EX=json.load(open('ex6.json'))
def pic(p):
    m=re.search(r'/([a-z0-9]+)_(\d+)\.exr',p)
    if not m or m[1] not in edl06.DUR:return
    i,k=m[1],int(m[2]);c=sum(k/30>=q-1e-9 for q in edl06.INS.get(i,[]));cv2.imwrite(f'/dev/shm/px/{i}_{k:03d}.webp',(dev(p,EX[i][c])*255).astype('u1'),[cv2.IMWRITE_WEBP_QUALITY,90])
if __name__=='__main__':
    with X(2) as x:list(x.map(pic,glob.glob('/dev/shm/e6/low/*.exr')))
    print(len(os.listdir('/dev/shm/px')))
