"""t_ab.py new.mp4 out.jpg : the same story beats side by side: EP1 realistic, V12, and the new film (phone size). only our own films, no frame of the reference clip"""
import sys,subprocess,numpy as np,cv2
R='/home/user/BTH-MUSiC-AI/ROBLOX_CINEMATIC_STUDIO/';S='/tmp/claude-0/s/924393148190/scratchpad/'
def grab(f,t,w=360,h=640):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',f,'-frames:v','1','-vf',f'scale={w}:{h}:force_original_aspect_ratio=increase:flags=area,crop={w}:{h}','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout;return np.frombuffer(b,np.uint8).reshape(h,w,3).copy()
rows=[('EP1 realistic',S+'film/EP1_realistic.mp4',(1.,4.,8.,12.)),('V12',S+'ep60/e1/out/EP1_V12_opening_sample.mp4',(1.,2.9,4.8,7.2)),('V13',sys.argv[1],(1.5,3.9,5.1,7.4))];O=[]
for n,f,T in rows:
    r=np.hstack([grab(f,t) for t in T]);b=np.full((46,r.shape[1],3),(38,22,30),np.uint8);cv2.putText(b,n,(14,33),cv2.FONT_HERSHEY_DUPLEX,1.,(255,255,255),2,cv2.LINE_AA);O+=[b,r]
cv2.imwrite(sys.argv[2],np.vstack(O),[1,90]);print(np.vstack(O).shape)
