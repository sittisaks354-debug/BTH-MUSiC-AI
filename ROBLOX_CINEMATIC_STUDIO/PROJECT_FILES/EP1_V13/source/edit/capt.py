"""capt.py : captions as crisp sprites. text uses <b> for the one key word; kind: say / inner / shout / dark"""
import json,subprocess,os,sys
E='/tmp/claude-0/s/924393148190/scratchpad/ep60/'
COL=dict(nt='#ff9a2e',mom='#ffd34d',kan='#53d3ff',keb='#c08bff',tueng='#4de3ff',mila='#ff6b5e',ren='#ffb23e',auntie='#ff8fc0',cust='#b6f09c')
def html(t,who,kind):
    c=COL.get(who,'#ffd23f');sz=dict(say=92,inner=84,shout=112,dark=92)[kind];st='font-style:italic;' if kind=='inner' else '';base=dict(say='#ffffff',inner='#eaf3ff',shout='#ffffff',dark='#efe4ff')[kind];ink=dict(say='#0d0a1c',inner='#0c1230',shout='#1a0710',dark='#12051f')[kind];wt=dict(say=700,inner=600,shout=800,dark=700)[kind]
    return f'<div style="width:1080px;height:400px;display:flex;align-items:center;justify-content:center;text-align:center;padding:0 44px"><div style="font:{wt} {sz}px/1.34 Kanit;{st}color:{base};-webkit-text-stroke:19px {ink};paint-order:stroke fill;filter:drop-shadow(0 7px 10px rgba(0,0,0,.5))">'+t.replace('<b>',f'<b style="font-weight:800;color:{c}">')+'</div></div>'
def clean(f,r=11):
    """thin spikes of the outline (under pho-samphao, fo-fa) are removed: a small opening of the alpha"""
    import cv2
    i=cv2.imread(f,-1);a=i[...,3];k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(r,r));b=cv2.morphologyEx(a,cv2.MORPH_OPEN,k);i[...,3]=cv2.min(a,cv2.add(cv2.GaussianBlur(b,(0,0),.6),3));i[...,3][b==0]=0;cv2.imwrite(f,i)
def make(C):
    """C: list of dict(id,text,who,kind)"""
    d=E+'tx/cap13/';os.makedirs(d,exist_ok=True);f=d+'_m.json';old=json.load(open(f)) if os.path.exists(f) else {};J=[]
    for c in C:
        h=html(c['text'],c['who'],c['kind'])
        if old.get(c['id'])!=h or not os.path.exists(d+c['id']+'.png'):J.append(dict(id=c['id'],w=1080,h=400,html=h))
        old[c['id']]=h
    if J:json.dump(J,open(d+'_j.json','w'));print(subprocess.run(['node',E+'tx/tx.js',d+'_j.json',d],capture_output=True,text=True).stdout.strip());[clean(d+j['id']+'.png') for j in J];json.dump(old,open(f,'w'))
