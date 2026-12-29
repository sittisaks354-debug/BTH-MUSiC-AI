"""run14.py out mode cut:frames...   frames = a,b,c | a-b/step
the empty set is painted once per cut in full HD; every frame renders only the part of the picture where something moves, then real shadows are carried over"""
import sys,os,time,cv2,numpy as np
W,SPP,TH=[int(x) for x in os.environ.get('Q','720,4,4').split(',')];out=sys.argv[1];os.makedirs(out,exist_ok=True)
import stair14;from act14 import *
F=dict(vars(stair14));C=dict(stair14.CUT)
for m in('night14','road14'):
    if os.path.exists(m+'.py'):q=__import__(m);F.update(vars(q));C.update(q.CUT)
def mask(S,mov,w,h):
    """outline of everything that moves, drawn from the real geometry (nothing is guessed from pixels)"""
    m=np.zeros((h,w),np.uint8);bpy.context.view_layer.update();cam=S.co;MV=np.array(cam.matrix_world.inverted());P=np.array(cam.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(),x=w,y=h))@MV
    for o in mov:
        if o.type!='MESH' or o.hide_render:continue
        d=o.data;v=np.empty(len(d.vertices)*3,np.float32);d.vertices.foreach_get('co',v);v=np.c_[v.reshape(-1,3),np.ones(len(d.vertices))]@(P@np.array(o.matrix_world)).T;q=v[:,3:];ok=q[:,0]>.05;xy=np.stack([(v[:,0]/np.maximum(q[:,0],.05)*.5+.5)*w,(.5-v[:,1]/np.maximum(q[:,0],.05)*.5)*h],1)
        n=len(d.polygons);st=np.empty(n,np.int32);tot=np.empty(n,np.int32);li=np.empty(len(d.loops),np.int32);d.polygons.foreach_get('loop_start',st);d.polygons.foreach_get('loop_total',tot);d.loops.foreach_get('vertex_index',li);X=np.int32(np.round(xy*8))
        T=np.stack([li[st],li[st+1],li[st+2],li[st+np.minimum(tot-1,3)]],1);T=T[ok[T].all(1)]
        for t in X[T]:cv2.fillConvexPoly(m,t,255,cv2.LINE_8,3)
    return m
def behind(S,o,m):
    """speed blur and lens blur of the street only: the people and the scooter are cut out by their real outline first, so nothing smears into them"""
    A=np.clip(cv2.GaussianBlur(cv2.resize(np.float32(m)/255,(1080,1920)),(0,0),1.1),0,1)[...,None];w=np.float32(cv2.resize(cv2.dilate(m,np.ones((7,7),np.uint8)),(540,960))==0)[...,None];b=cv2.resize(o,(540,960),interpolation=cv2.INTER_AREA)*w;n=np.concatenate([b,w],2)
    if getattr(S,'zoom',None):
        vx,vy,k=S.zoom;q=n*0
        for i in range(12):z=1+k*(i/11-.5);q+=cv2.warpAffine(n,np.float32([[z,0,vx*540*(1-z)],[0,z,vy*960*(1-z)]]),(540,960),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        n=q/12
    if getattr(S,'soft',0):
        r=int(S.soft);yy,xx=np.mgrid[-r:r+1,-r:r+1];K=np.float32(xx**2+yy**2<=r*r);K/=K.sum();e=np.clip((n[...,:3]/np.maximum(n[...,3:],.05)-175)/80,0,1)**2*1.6*(n[...,3:]>.05);n=np.concatenate([n[...,:3]*(1+e),n[...,3:]],2);n=cv2.filter2D(n,-1,K)
    far=cv2.GaussianBlur(n,(0,0),26);n=n+far*.02;bg=n[...,:3]/np.maximum(n[...,3:],1e-3);bg=cv2.resize(np.clip(bg,0,255),(1080,1920),interpolation=cv2.INTER_CUBIC);X=o+.55*(o-cv2.GaussianBlur(o,(0,0),1.6));return bg*(1-A)+X*A
def main():
    for a in sys.argv[2:]:
        c,q=a.split(':');n=C[c];fr=[int(x) for x in q.split(',')] if '-' not in q else list(range(int(q.split('-')[0]),min(n,int(q.split('-')[1].split('/')[0])+1),int((q.split('/')+['1'])[1])));t0=time.time()
        Hh=W*16//9;S=Stage(W,Hh,SPP,TH);f=F[c](S);R=S.sc.render;cy=S.sc.cycles;f(0);live=getattr(S,'live',0);tmp=f'{out}/_{c}_{os.getpid()}.png';R.image_settings.file_format='PNG';R.image_settings.compression=5
        if not live:
            before=getattr(S,'moving',None) or [o for o in bpy.data.objects if o.type=='MESH' and o.name.split('.')[0] in MOV];pf=f'{out}/{c}_plate';lk=pf+'.lock'
            if not os.path.exists(pf+'.png'):
                for o in before:o.hide_render=True
                hw=int(os.environ.get('PW','1080'));cy.samples=int(os.environ.get('PS','28'));R.resolution_x,R.resolution_y=hw,hw*16//9;S.shot(tmp);os.replace(tmp,pf+'.png')
                for o in before:o.hide_render=False
                cy.samples=SPP;R.resolution_x,R.resolution_y=W,Hh
            PH=cv2.resize(cv2.imread(pf+'.png'),(1080,1920),interpolation=cv2.INTER_CUBIC).astype(np.float32);PL=cv2.resize(PH,(W,Hh),interpolation=cv2.INTER_AREA)
        t1=time.time();ar=[];mk={}
        for k in fr:
            p=f'{out}/{c}_{k:03d}.jpg'
            if os.path.exists(p) and os.environ.get('SKIP'):continue
            f(k/30.)
            if getattr(S,'mark',None):mk[k]={a:S.px(p_) for a,p_ in S.mark.items()}
            if live:
                S.shot(tmp);I=cv2.imread(tmp).astype(np.float32);o=cv2.resize(I,(1080,1920),interpolation=cv2.INTER_LANCZOS4)
                if getattr(S,'zoom',None) or getattr(S,'soft',0):o=behind(S,o,mask(S,[x for x in bpy.data.objects if x.name.split('.')[0] in MOV],W,Hh))
            else:
                m=mask(S,before,W,Hh);ys,xs=np.where(m>0);px,py=int(W*.09),int(W*.07);x0,x1,y0,y1=max(xs.min()-px,0),min(xs.max()+px,W),max(ys.min()-py,0),min(ys.max()+int(W*.12),Hh);R.use_border=True;R.use_crop_to_border=True;R.border_min_x,R.border_max_x,R.border_min_y,R.border_max_y=x0/W,x1/W,1-y1/Hh,1-y0/Hh;S.shot(tmp);I=cv2.imread(tmp).astype(np.float32);h,w=I.shape[:2];L=PL.copy();x0,y0=int(round(x0)),int(round(y0));h,w=min(h,Hh-y0),min(w,W-x0);L[y0:y0+h,x0:x0+w]=I[:h,:w];ar.append(h*w/W/Hh)
                D=cv2.dilate(m,np.ones((5,5),np.uint8))>0;keep=np.float32(~D)[...,None];r=(L+6)/(PL+6);s=W/720*4;num=cv2.GaussianBlur(r*keep,(0,0),s);den=cv2.GaussianBlur(keep,(0,0),s)[...,None] if keep.ndim==2 or 1 and cv2.GaussianBlur(keep,(0,0),s).ndim==2 else cv2.GaussianBlur(keep,(0,0),s);r=num/np.maximum(den,1e-3)
                e=np.zeros((Hh,W),np.float32);b=int(W*.03);e[max(y0+b*(y0>0),0):(y0+h-b if y0+h<Hh-1 else Hh),max(x0+b*(x0>0),0):(x0+w-b if x0+w<W-1 else W)]=1;e=cv2.GaussianBlur(e,(0,0),b*.45)[...,None];r=1+(r-1)*e
                a_=np.float32(cv2.dilate(m,np.ones((3,3),np.uint8)))/255;up=lambda z,i=cv2.INTER_LINEAR:cv2.resize(z,(1080,1920),interpolation=i);A=np.clip(cv2.GaussianBlur(up(a_),(0,0),1.1),0,1)[...,None];X=up(L,cv2.INTER_LANCZOS4);X=X+.55*(X-cv2.GaussianBlur(X,(0,0),1.6));o=PH*up(r)*(1-A)+X*A
            cv2.imwrite(p,np.uint8(np.clip(o,0,255)),[1,97])
        if mk:json.dump(mk,open(f'{out}/{c}_mark.json','w'))
        if os.path.exists(tmp):os.remove(tmp)
        print('done',c,len(fr),'prep',round(t1-t0,1),'per frame',round((time.time()-t1)/max(len(fr),1),2),'area',round(float(np.mean(ar or [1])),2),flush=True)
MOV=('nathi','nathiH','cust','grandpa','girl','aunt','killer','box','b2','b3','plantM','bear','bag','phone','door','lid','glow','ring','scooter','whip')
if __name__=='__main__':main()
