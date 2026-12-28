const {chromium}=require('playwright'),h=require('http'),fs=require('fs');const [,,W,N,O]=process.argv;
const m={js:'text/javascript',html:'text/html',json:'application/json'};
const s=h.createServer((q,r)=>{const p=__dirname+q.url.split('?')[0];fs.readFile(p,(e,d)=>{r.writeHead(e?404:200,{'content-type':m[p.split('.').pop()]||'application/octet-stream'});r.end(d||'')})}).listen(0,'127.0.0.1',async()=>{
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage({viewport:{width:+W,height:Math.floor(W*16/9)}});p.on('console',x=>x.type()=='error'&&console.log(x.text().slice(0,900)));p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(`http://127.0.0.1:${s.address().port}/i.html?w=${W}&n=${N}&r=2`);try{await p.waitForFunction('window.done',null,{timeout:95000});console.log(JSON.stringify(await p.evaluate('done')));const d=await p.evaluate(()=>document.querySelector('canvas').toDataURL('image/png'));fs.writeFileSync(O,Buffer.from(d.split(',')[1],'base64'))}catch(e){console.log('T',e.message.slice(0,200))}
await b.close();process.exit()});
