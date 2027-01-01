import sys;sys.argv=['x'];import s4c;from eng import *
import eng
o_=s4c.lantern4;L=[]
def w(p=None):G=o_(p);L.append(G);return G
s4c.lantern4=w
import world4
def _r(*a,**k):pass
eng.render('gate',[60],'/dev/shm/e4/st/dbg_%s_%03d.exr',120,1,1,0)
G=L[-1];print('lan',G.matrix_world.translation[:],G.hide_render,[ (c.name,c.hide_render,c.matrix_world.translation[:],c.type) for c in G.children][:4],G.scale[:])
