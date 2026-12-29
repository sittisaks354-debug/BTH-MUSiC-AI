"""geo.py: one place for picture sizes. key picture 576x1024 -> clip pixels (after the crop to 9:16) -> film 1080x1920"""
import cv2,numpy as np
CP='/tmp/claude-0/s/924393148190/scratchpad/ep60/e13/';_s={}
def size(clip):
    if clip not in _s:
        f=cv2.imread(f'{CP}v/{clip}/000.png');_s[clip]=(480,832) if f is None else (f.shape[1],f.shape[0])
    return _s[clip]
def crop(f):return f[:,6:474] if f.shape[1]==480 else f
def k2c(p,clip):
    p=np.float32(p);w,h=size(clip)
    if w==480:s=480/576;return np.stack([p[...,0]*s-6,p[...,1]*s-10.667],-1)
    return p*(w/576.)
def hs(clip):
    w,h=size(clip);return np.float32([1080/468,1920/832]) if w==480 else np.float32([1080/w,1920/h])
def c2h(p,clip):return np.float32(p)*hs(clip)
def KM(clip):
    """3x3 matrix film pixel of the key picture -> clip pixel"""
    w,h=size(clip);return np.float32([[480/1080,0,-6],[0,480/1080,-10.6667],[0,0,1]]) if w==480 else np.float32([[w/1080,0,0],[0,h/1920,0],[0,0,1]])
def kufit(K,clip):
    """HD key picture in the framing of the clip"""
    w,h=size(clip)
    if w!=480:return K
    a=int(round(6*576/480*1.875));return cv2.resize(K[:,a:1080-a],(1080,1920),interpolation=cv2.INTER_CUBIC)
