const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>console.log(m.text()));
await p.goto('file://'+__dirname+'/'+(process.argv[2]||'sample.html'));await p.waitForFunction(()=>document.title==='done');
await p.locator('#c').screenshot({path:process.argv[3]||'/tmp/claude-0/s/943266640788/scratchpad/lift_sample.png'});await b.close()})();
