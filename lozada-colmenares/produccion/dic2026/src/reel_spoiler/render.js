// node render.js [--stills a,b,c]  → ../../out/Reel_No_Seas_Sapo.mp4 (1080x1920, 30fps, con audio sfx.wav si existe)
// node render.js <html> <NombreSalida> <segundos> [--stills a,b,c]
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');const {execSync}=require('child_process');
(async()=>{const [HTML,NAME,D]=process.argv.slice(2);const FPS=30,DUR=+D;const out=path.resolve(__dirname,'../../out');
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
 await p.goto('file://'+path.resolve(__dirname,HTML));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
 const v=await p.$('#v'); const si=process.argv.indexOf('--stills');
 const frame=async t=>{await p.evaluate(t=>render(t),t);await p.evaluate(()=>Promise.all([...document.images].filter(i=>!i.complete).map(i=>new Promise(r=>{i.onload=i.onerror=r;}))));};
 if(si>0){for(const t of process.argv[si+1].split(',')){await frame(+t);await v.screenshot({path:path.join(out,`_still_${NAME}_${t}.jpg`),type:'jpeg',quality:80});}await b.close();return;}
 const dir=path.join(out,'_frames_'+NAME);fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir);
 for(let f=0;f<FPS*DUR;f++){await frame(f/FPS);await v.screenshot({path:`${dir}/${String(f).padStart(4,'0')}.jpg`,type:'jpeg',quality:92});}
 await b.close(); const wav=path.join(__dirname,NAME+'.wav'); const a=fs.existsSync(wav)?`-i "${wav}" -c:a aac -b:a 192k -shortest`:'';
 execSync(`ffmpeg -y -loglevel error -framerate ${FPS} -i "${dir}/%04d.jpg" ${a} -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -movflags +faststart "${path.join(out,NAME+'.mp4')}"`);
 fs.rmSync(dir,{recursive:true,force:true});console.log('ok');})();
