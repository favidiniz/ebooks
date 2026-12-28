// Uso: node render.js archivo.html [...] [--stills]  → ../out/<carrusel>/<n>.mp4 (+ png del último cuadro)
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');const {execSync}=require('child_process');
const FPS=30,DUR=6;
(async()=>{const args=process.argv.slice(2),stills=args.includes('--stills');
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:1600}});
for(const f of args.filter(a=>!a.startsWith('--'))){
  await p.goto('file://'+path.resolve(__dirname,f));await p.addScriptTag({path:path.resolve(__dirname,'engine.js')});
  await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
  const base=f.replace('.html','');const outDir=path.resolve(__dirname,'../out',base);fs.mkdirSync(outDir,{recursive:true});
  const n=await p.$$eval('.slide',x=>x.length);
  for(let i=0;i<n;i++){const s=(await p.$$('.slide'))[i];await s.scrollIntoViewIfNeeded();
    const go=async t=>{await p.evaluate(([i,t])=>animSlide(document.querySelectorAll('.slide')[i],t),[i,t]);};
    if(stills){for(const t of [0,1,6]){await go(t);await s.screenshot({path:path.join(outDir,`_still_${i+1}_${t}.jpg`),type:'jpeg',quality:80});}continue;}
    const dir=path.join(outDir,'_fr'+i);fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir);
    for(let fr=0;fr<FPS*DUR;fr++){await go(fr/FPS);await s.screenshot({path:`${dir}/${String(fr).padStart(4,'0')}.jpg`,type:'jpeg',quality:93});}
    await go(DUR);await s.screenshot({path:path.join(outDir,`${i+1}.png`)});
    execSync(`ffmpeg -y -loglevel error -framerate ${FPS} -i "${dir}/%04d.jpg" -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -movflags +faststart "${path.join(outDir,(i+1)+'.mp4')}"`);
    fs.rmSync(dir,{recursive:true,force:true});console.log('ok',base,i+1);}
}
await b.close();})();
