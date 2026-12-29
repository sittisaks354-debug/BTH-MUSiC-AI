"""t_purple.py : tries how much of the purple veil to take out of the night, measured and side by side (rule 81: look first, then change)"""
import sys,cv2,numpy as np,subprocess;sys.path.insert(0,'/home/user/BTH-MUSiC-AI/ROBLOX_CINEMATIC_STUDIO/12_QC');import look_check as L
def dep(fr,k1,k2,keep=(150,235)):
    """purple = blue and red both above green. green comes up and red goes down there, so the veil turns to clean night blue; bright magic light keeps its colour"""
    b,g,r=fr[...,0],fr[...,1],fr[...,2];p=np.maximum(np.minimum(b,r)-g,0);mx=np.maximum(np.maximum(b,g),r);w=1-np.clip((mx-keep[0])/(keep[1]-keep[0]),0,1)*np.clip(p/70,0,1);p=p*w
    return np.stack([b-p*.10,g+p*k1,r-p*k2],-1)
if __name__=='__main__':
    R=[]
    for c,t in(('A1',.4),('A4',.9),('A4',1.55),('A3',.8)):
        b=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',f'seg/{c}.mp4','-frames:v','1','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout;f=np.frombuffer(b,np.uint8).reshape(1920,1080,3).astype(np.float32);row=[]
        for k in((0,0),(.35,.30),(.55,.55),(.70,.80)):
            o=np.clip(dep(f,*k),0,255) if k[0] else f;q=cv2.resize(np.uint8(o),(216,384),interpolation=cv2.INTER_AREA);m=L.measure(np.stack([q,q,q]));o=cv2.resize(np.uint8(o),(480,853),interpolation=cv2.INTER_AREA);cv2.putText(o,f"{c} {k} cast {m['cast']:.1f} hue {m['hues']:.0f} col {m['colour']:.0f}",(8,24),0,.55,(255,255,255),2);row.append(o)
        R.append(np.hstack(row))
    cv2.imwrite('qc/purple1.jpg',np.vstack(R[:2]),[1,90]);cv2.imwrite('qc/purple2.jpg',np.vstack(R[2:]),[1,90])
