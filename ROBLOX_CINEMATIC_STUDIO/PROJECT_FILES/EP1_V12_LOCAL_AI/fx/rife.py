"""rife.py: RIFE 4.7 (MIT) through onnxruntime, in-between frames"""
import onnxruntime as ort,numpy as np,cv2,os,time
S=None
def ses():
    global S
    if S is None:
        o=ort.SessionOptions();o.intra_op_num_threads=int(os.environ.get('TH','4'));S=ort.InferenceSession('/opt/models/rife/rife47_ensemble_True_scale_1_sim.onnx',o,providers=['CPUExecutionProvider'])
    return S
def pad(a):
    h,w=a.shape[:2];H,W=(h+63)//64*64,(w+63)//64*64;return cv2.copyMakeBorder(a,0,H-h,0,W-w,cv2.BORDER_REPLICATE)
def mid(a,b,t):
    s=ses();h,w=a.shape[:2];f=lambda x:np.ascontiguousarray(pad(x)[...,::-1].transpose(2,0,1)[None],np.float32)/255
    n=[i.name for i in s.get_inputs()];y=s.run(None,{n[0]:f(a),n[1]:f(b),n[2]:np.float32([t]).reshape(R)})[0][0].transpose(1,2,0)[:h,:w,::-1]*255
    return np.clip(y,0,255)
R=(1,)
if __name__=='__main__':
    s=ses();print([(i.name,i.shape,i.type) for i in s.get_inputs()])
    for r in [(1,),(1,1,1,1)]:
        try:
            R=r;a=cv2.imread('../p1/v/k36/030.png')[:,6:474];b=cv2.imread('../p1/v/k36/032.png')[:,6:474];g=cv2.imread('../p1/v/k36/031.png')[:,6:474]
            t=time.time();y=mid(a,b,.5);print(r,'sec',round(time.time()-t,2),'err',np.abs(y-g).mean(),'blend err',np.abs((a.astype(float)+b)/2-g).mean());cv2.imwrite('rife.jpg',np.hstack([a,y.astype(np.uint8),g]),[1,93]);break
        except Exception as e:print(r,str(e)[:200])
