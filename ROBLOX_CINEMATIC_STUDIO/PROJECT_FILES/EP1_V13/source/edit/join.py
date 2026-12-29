"""join.py out.mp4 first last mix.wav : joins finished cuts (no re-encode), adds the sound, reports what is really in the file"""
import sys,subprocess,edl,json,os
out,a,b,w=sys.argv[1:5];o=edl.ORDER;L=o[o.index(a):o.index(b)+1];miss=[c for c in L if not os.path.exists(f'seg/{c}.mp4')]
if miss:sys.exit('missing '+' '.join(miss))
def nf(f):return int(subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v:0','-show_entries','stream=nb_read_packets','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(','))
bad=[(c,nf(f'seg/{c}.mp4'),edl.D[c]['n']) for c in L if nf(f'seg/{c}.mp4')!=edl.D[c]['n']]
if bad:sys.exit('wrong length '+str(bad))
open('_l.txt','w').write(''.join(f"file 'seg/{c}.mp4'\n" for c in L))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','_l.txt','-i',w,'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','256k','-ar','48000','-shortest','-movflags','+faststart',out],check=True)
r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',out,'-af','loudnorm=print_format=json','-f','null','-'],capture_output=True,text=True).stderr;j=json.loads(r[r.rindex('{'):]);p=json.loads(subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,r_frame_rate,nb_frames,duration','-show_entries','format=size,duration,bit_rate','-of','json',out],capture_output=True,text=True).stdout)
print(p['streams'],p['format']);print('LUFS',j['input_i'],'peak',j['input_tp']);f=[edl.D[c]['f0']-edl.D[L[0]]['f0'] for c in L];print('cuts',','.join(f'{x/30:.3f}' for x in f[1:]))
