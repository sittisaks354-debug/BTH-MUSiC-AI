// tx.js items.json outdir : real typography as transparent PNG. item: id,w,h,html,(k device scale)
const {chromium}=require('playwright'),fs=require('fs');const F='file:///tmp/claude-0/s/924393148190/scratchpad/ep60/fonts/node_modules/@fontsource/';
const css=[['kanit',[400,500,600,700,800,900]],['mitr',[400,500,600,700]],['chonburi',[400]],['itim',[400]],['mali',[400,600,700]],['charm',[400,700]],['ibm-plex-sans-thai',[400,500,600,700]],['sriracha',[400]],['pattaya',[400]]].flatMap(([f,w])=>w.map(x=>`<link rel="stylesheet" href="${F}${f}/${x}.css">`)).join('');
(async()=>{const J=JSON.parse(fs.readFileSync(process.argv[2])),out=process.argv[3];fs.mkdirSync(out,{recursive:true});const b=await chromium.launch({args:['--allow-file-access-from-files']});
 const c=await b.newContext({deviceScaleFactor:1});fs.writeFileSync(out+'/_.html','<!doctype html><meta charset=utf8>');
 let p=await c.newPage();
 for(const j of J){await p.setViewportSize({width:j.w,height:j.h});fs.writeFileSync(out+'/_.html',`<!doctype html><meta charset=utf8>${css}<style>*{box-sizing:border-box;margin:0}body{width:${j.w}px;height:${j.h}px;overflow:hidden;background:transparent;-webkit-font-smoothing:antialiased}${j.css||''}</style>${j.html}`);
  await p.goto('file://'+fs.realpathSync(out+'/_.html'));await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${out}/${j.id}.png`,omitBackground:true})}
 await b.close();console.log('ok',J.length)})()
