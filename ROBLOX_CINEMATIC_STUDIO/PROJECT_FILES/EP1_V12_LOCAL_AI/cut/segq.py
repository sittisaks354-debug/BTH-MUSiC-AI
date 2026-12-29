"""segq.py [cuts]: brightness, black area and motion of finished cuts, the same measures as the quality gate"""
import sys,subprocess as sp,numpy as np,edl,os
L=sys.argv[1:] or [c for c in edl.ORDER if os.path.exists(f'seg/{c}.mp4')];A=[]
for c in L:
    v=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f'seg/{c}.mp4','-vf','scale=90:160','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout,'u1').reshape(-1,160,90).astype('f4')/255
    mo=np.abs(np.diff(v[::3],axis=0)).mean((1,2)) if len(v)>3 else np.zeros(1);A.append(v);fr=np.abs(np.diff(v,axis=0)).mean((1,2));print(f'{c:4s} n {len(v):3d} mean {v.mean():.3f} black {(v<.1).mean():4.0%} motion {np.median(mo):.4f} still {max([len(x) for x in "".join("1" if q<.0006 else "0" for q in fr).split("0")])}')
v=np.concatenate(A);print('ALL mean',round(float(v.mean()),3),'black',f'{(v<.1).mean():.0%}','motion',round(float(np.median(np.abs(np.diff(v[::3],axis=0)).mean((1,2)))),4))
