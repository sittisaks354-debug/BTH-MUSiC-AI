// node comp.js firstFrame12 lastFrame12 out.mp4
const fs=require('fs'),{spawn}=require('child_process'),{chromium}=require('playwright');const P=require('./page');
(async()=>{const[,,a,b,out]=process.argv;const o=await P.open(1080,'over.html');
const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-vf','scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','veryfast','-threads','2','-crf','17','-g','60','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-f','mp4',out],{stdio:['pipe','inherit','inherit']});
for(let k=+a;k<+b;k++){const s='data:image/jpeg;base64,'+fs.readFileSync(`../v6/fr/${String(k).padStart(4,'0')}.jpg`,'base64');{const h=0;const d=await o.p.evaluate(([t,s])=>window.at(t,s),[(k+.01)/30,s]);if(!ff.stdin.write(Buffer.from(d.split(',')[1],'base64')))await new Promise(r=>ff.stdin.once('drain',r))}}
ff.stdin.end();const c=await new Promise(r=>ff.on('close',r));console.log(out,c);await o.close()})()
