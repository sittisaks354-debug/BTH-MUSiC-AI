"""fix1011.py : S10 and S11 without the customer, auntie with block hands, plain top box"""
import sys,cv2,numpy as np;sys.path.insert(0,'../fx')
import puppet,rig;from blockhand import hand
Z=1.875;ST=np.float32(cv2.imread('pup/stair.png'))
def msk(p,g=0,f=1.2):m=np.zeros((1920,1080),np.uint8);cv2.fillPoly(m,[np.int32(np.float32(p)*Z)],255);m=cv2.dilate(m,np.ones((g,g))) if g else m;return cv2.GaussianBlur(np.float32(m)/255,(0,0),f)
o=lambda x,y:((140+x/3)/Z,(1080+y/3)/Z)
a=cv2.imread('ku/S10_orig.png')
cut=np.maximum(msk([o(-60,-40),o(270,200),o(297,262),o(300,300),o(262,322),o(214,378),o(186,440),o(110,470),o(-60,300)],0,.8),0)
h,_=hand(a,(140+322/3,1080+440/3),(53,49,46),(14,-14,24),(150,186,232),(74,104,156),light=(-.35,-.70,.62),rad=.55,shadow=.4,sdir=(5,9),cut=cut,seed=11)
cut=msk([o(440,-60),o(800,200),o(803,268),o(752,234),o(690,246),o(652,286),o(636,330),o(632,430),o(440,330)],0,.8)
h,_=hand(h,(140+748/3,1080+368/3),(44,46,42),(12,12,-6),(150,186,232),(70,100,152),light=(-.35,-.70,.62),rad=.55,shadow=.4,sdir=(5,9),cut=cut,seed=12)
cv2.imwrite('ku/S10.png',np.uint8(h))
b=cv2.imread('ku/S11_orig.png')      # the relief bears away: plain cardboard
for ps in([[(158,300),(190,296),(215,300),(218,345),(214,384),(160,384),(158,340)]],[[(240,300),(268,296),(290,312),(290,388),(244,382)]]):
    pass
np.save('pup/_x.npy',0)
q=puppet.plate(b,[[(156,302),(180,298),(218,300),(220,345),(216,386),(158,386)],[(243,300),(268,297),(289,312),(289,388),(244,380)]],'S11_box',5);cv2.imwrite('ku/S11.png',np.uint8(q))
cv2.imwrite('qc/f1.jpg',np.hstack([np.uint8(h)[1000:1500,60:660],np.uint8(q)[420:920,300:900]]))
