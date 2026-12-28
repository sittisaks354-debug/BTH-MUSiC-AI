const {chromium}=require('playwright');const fs=require('fs');
const items=JSON.parse(fs.readFileSync(process.argv[2]));
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const it of items){
 const bg='data:image/png;base64,'+fs.readFileSync(it.bg).toString('base64');
 const lines=it.lines.map((l,i)=>`<div style="font-size:${it.size||150}px;color:${i%2?'#ffd41a':'#fff'};transform:rotate(${i%2?2:-2}deg)">${l}</div>`).join('');
 const html=`<html><body style="margin:0;width:1080px;height:1920px;position:relative;overflow:hidden;font-family:'Noto Sans Thai','Noto Sans','DejaVu Sans',sans-serif;font-weight:800">
 <img src="${bg}" style="position:absolute;inset:0;width:1080px;height:1920px">
 ${it.pos==='bottom'?'<div style="position:absolute;left:0;bottom:0;width:1080px;height:1000px;background:linear-gradient(rgba(10,10,25,0),rgba(10,10,25,.9) 40%)"></div>':'<div style="position:absolute;left:0;top:0;width:1080px;height:1100px;background:linear-gradient(rgba(10,10,25,.88) 55%,rgba(10,10,25,0))"></div>'}
 <div style="position:absolute;left:0;top:${it.pos==='bottom'?1130:250}px;width:1080px;display:flex;flex-direction:column;align-items:center;gap:6px">
  <div style="background:#e8262f;color:#fff;font-size:58px;padding:6px 34px;border-radius:22px;border:6px solid #141418;transform:rotate(-3deg);margin-bottom:26px">${it.tag}</div>
  <div style="text-align:center;line-height:1.18;-webkit-text-stroke:18px #141418;paint-order:stroke fill;text-shadow:0 12px 0 #141418">${lines}</div>
 </div></body></html>`;
 await p.setContent(html);await p.waitForTimeout(200);await p.screenshot({path:it.out});}
await b.close();})();
