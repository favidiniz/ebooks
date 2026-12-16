// uso: node frames.js page.html outdir dur fps [t1,t2,... para muestras]
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
(async()=>{const [,,page,out,dur,fps,samples]=process.argv;fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+path.resolve(page)+'#0');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
const ts=samples?samples.split(',').map(Number):[...Array(Math.round(dur*fps)).keys()].map(i=>i/fps);
let i=0;for(const t of ts){await p.evaluate(t=>seek(t),t);
await p.screenshot({path:`${out}/f${String(i++).padStart(4,'0')}.${samples?'png':'jpg'}`,...(samples?{}:{type:'jpeg',quality:95})});}
await b.close();})();
