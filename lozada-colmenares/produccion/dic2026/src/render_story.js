// Uso: node render_story.js story_navidad.html Historia_Feliz_Navidad [segundos=10] [--stills]
// Exporta 1080x1920 a 30 fps → ../out/historias/<nombre>.mp4 (+ PNG del cuadro 0)
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');const {execSync}=require('child_process');
(async()=>{
  const [file,name,durArg]=process.argv.slice(2); const DUR=+(durArg&&!durArg.startsWith('--')?durArg:10), FPS=30, stills=process.argv.includes('--stills');
  const out=path.resolve(__dirname,'../out/historias');fs.mkdirSync(out,{recursive:true});
  const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
  await p.goto('file://'+path.resolve(__dirname,file));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
  const v=await p.$('#v');
  if(stills){for(const t of [0,1.2,2.5,3.8]){await p.evaluate(t=>render(t),t);await v.screenshot({path:path.join(out,`_still_${name}_${t}.jpg`),type:'jpeg',quality:85});}await b.close();return;}
  await p.evaluate(()=>render(0));await v.screenshot({path:path.join(out,name+'.png')});
  const dir=path.join(out,'_frames_'+name);fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir);
  for(let f=0;f<FPS*DUR;f++){await p.evaluate(t=>render(t),f/FPS);await v.screenshot({path:`${dir}/${String(f).padStart(4,'0')}.jpg`,type:'jpeg',quality:93});}
  await b.close();
  execSync(`ffmpeg -y -loglevel error -framerate ${FPS} -i "${dir}/%04d.jpg" -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -movflags +faststart "${path.join(out,name+'.mp4')}"`);
  fs.rmSync(dir,{recursive:true,force:true});console.log('ok',name);
})();
