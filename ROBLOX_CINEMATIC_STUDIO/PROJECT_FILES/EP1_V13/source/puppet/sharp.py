import cv2,numpy as np
cv2.imwrite('qc/s_c.jpg',np.vstack([cv2.imread(f'qc/s_{c}.jpg') for c in('A1','A2','A3','A4','B5','B6')]))
def fr(f,k):v=cv2.VideoCapture(f);v.set(1,k);return v.read()[1]
for c,k in(('A1',30),('A2',40),('A3',20),('A4',40),('B2',20),('B7',35),('C2',30)):
    a=fr(f'seg/{c}.mp4',k);b=cv2.Laplacian(cv2.cvtColor(a,6),cv2.CV_64F);t=[b[y:y+120,x:x+120].std() for y in range(200,1500,120) for x in range(100,960,120)];print(c,'detail p90',round(float(np.percentile(t,90)),1))
