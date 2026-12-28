FPS=24;OUT=30
D=dict(city=3.1,phone=3.1,cave=4.0,mila=2.7,iris=3.4,offer=4.6,iriscu=2.6,alden=3.6,aldencu=3.5,run=1.7,ready=2.3,clash=1.55,after=3.0,cast=4.4)
ORDER=['city','phone','cave','mila','iris','offer','iriscu','alden','aldencu','ready','run','clash','after','cast']
N_={s:round(D[s]*FPS) for s in D};ST={};t=0
for s in ORDER:ST[s]=t;t+=N_[s]/FPS
TOTAL=t
