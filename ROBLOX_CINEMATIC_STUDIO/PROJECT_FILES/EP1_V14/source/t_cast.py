import sys,time;from set14 import *
S=Stage(960,540,10,4);stairwell(S,door=int(sys.argv[2]) if len(sys.argv)>2 else 1);L=[customer(),grandpa(),nathi(),girl(),auntie()]
for i,s in enumerate(L):
    G=s.mats4(dict(root=(0,0,0),at=(-2.6+1.3*i,-.4,0),shL=(0,-8,0),shR=(0,8,0),elL=(-10,0,0),elR=(-10,0,0)));s.f['mouth']=(1.1,0,.8);s.put(G)
S.cam((0,-10.5,2.3),(0,0,1.75),70);t=time.time();S.shot(sys.argv[1]);print('render',round(time.time()-t,1))
