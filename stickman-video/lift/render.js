// node lift/render.js <name> [t0,t1]  -> lift/out/<name>_9x16.mp4 (มีเสียง) หรือ sheet ถ้าใส่ช่วงเวลา
const {chromium}=require('playwright');const fs=require('fs');const {spawn}=require('child_process');const path=require('path');
const name=process.argv[2], rng=process.argv[3];
const OUT=path.join(__dirname,'out');const tl=JSON.parse(fs.readFileSync(path.join(OUT,name+'.json')));
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+__dirname+'/video.html');await p.waitForFunction(()=>document.title==='ready');
await p.evaluate(t=>window.load(t),tl);
const fps=30;let t0=0,t1=tl.total;if(rng){[t0,t1]=rng.split(',').map(Number);}
const silent=!!rng;const out=path.join(OUT,name+(silent?'_clip':'')+'_9x16.mp4');
const args=['-y','-f','image2pipe','-framerate',String(fps),'-i','-'];
if(!silent)args.push('-i',path.join(OUT,name+'_mix.wav'));
args.push('-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-maxrate','6M','-bufsize','8M');
if(!silent)args.push('-c:a','aac','-b:a','192k','-shortest');
args.push('-movflags','+faststart',out);
const ff=spawn('ffmpeg',args,{stdio:['pipe','ignore','inherit']});
const N=Math.round((t1-t0)*fps);const st=Date.now();
for(let f=0;f<N;f++){const d=await p.evaluate(t=>window.grab(t,0.92),t0+f/fps);
  const buf=Buffer.from(d.split(',')[1],'base64');if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));
  if(f%300===0)console.log(`frame ${f}/${N} ${((Date.now()-st)/1000).toFixed(0)}s`);}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('done',out);})();
