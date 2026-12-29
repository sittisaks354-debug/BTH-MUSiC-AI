"""chk.py: does the edit hold together? voices that overlap, captions that miss their words, sounds that do not exist, shots with nothing to hear"""
import edl,wave,os,json
SEG=edl.SEG
from scipy.io import wavfile
def dur(f):r,x=wavfile.read(f);return len(x)/r
def where(t):
    for c in reversed(edl.ORDER):
        if edl.D[c]['t0']<=t+1e-6:return f"{c}+{t-edl.D[c]['t0']:.2f}"
L=sorted([(v['t'],v['t']+dur(edl.vf(v['id'])),v['id'],v) for v in edl.V],key=lambda x:x[0]);p=0
for a,b,i,v in L:
    g=a-p;w=[c for c in edl.CAP if c['id'].startswith('c'+i)]
    s=SEG.get(i,[]);s=s if isinstance(s,list) else s.get('seg',[]);ph=[(round(a+x[0],2),round(a+x[1],2)) for x in s]
    q=' '.join(f"[{c['t0']:.2f}-{c['t1']:.2f}]" for c in w);bad='' if g>-.02 else '  <<< overlaps the line before';e=''
    if w:
        if w[0]['t0']-a>.35 or a-w[0]['t0']>.12:e+=' caption start?'
        if w[-1]['t1']<b-.12:e+=' caption ends early'
    print(f"{i} {where(a):9s} {a:7.2f}-{b:7.2f} gap {g:5.2f}{bad} phrases {ph} caps {q}{e}");p=b
c=sorted(edl.CAP,key=lambda x:x['t0'])
for x,y in zip(c,c[1:]):
    if y['t0']<x['t1']-.001 and abs(x['y']-y['y'])<300:print('captions overlap',x['id'],y['id'],round(x['t1']-y['t0'],2))
for f in edl.SFX:
    if not os.path.exists(edl.E+'sfx/w/'+f['f']+'.wav'):print('missing sound',f['f'])
for f in edl.MUS:
    if not any(os.path.exists(edl.E+'mus/'+f['f']+e) for e in('.wav','.mp3')):print('missing music',f['f'])
    elif (d:=json.loads(os.popen(f"ffprobe -v error -show_entries format=duration -of json {edl.E}mus/{f['f']}.wav").read())['format']['duration']):
        if float(d)-f['at']<f['t1']-f['t0']-.05:print('music too short',f['f'],d,f['t1']-f['t0'])
M=sorted(edl.MUS,key=lambda x:x['t0']);print('music',[(m['f'],round(m['t0'],2),round(m['t1'],2)) for m in M])
