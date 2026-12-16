// node render.js [--stills a,b,c]  → ../../out/Reel_No_Seas_Sapo.mp4 (1080x1920, 30fps, con audio sfx.wav si existe)
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');const {execSync}=require('child_process');
(async()=>{const FPS=30,DUR=24;const out=path.resolve(__dirname,'../../out');
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
 await p.goto('file://'+path.resolve(__dirname,'reel_spoiler.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
 const v=await p.$('#v'); const si=process.argv.indexOf('--stills');
 const frame=async t=>{await p.evaluate(t=>render(t),t);await p.evaluate(()=>Promise.all([...document.images].filter(i=>!i.complete).map(i=>new Promise(r=>{i.onload=i.onerror=r;}))));};
 if(si>0){for(const t of process.argv[si+1].split(',')){await frame(+t);await v.screenshot({path:path.join(out,`_still_spoiler_${t}.jpg`),type:'jpeg',quality:80});}await b.close();return;}
 const dir=path.join(out,'_frames_spoiler');fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir);
 for(let f=0;f<FPS*DUR;f++){await frame(f/FPS);await v.screenshot({path:`${dir}/${String(f).padStart(4,'0')}.jpg`,type:'jpeg',quality:92});}
 await b.close(); const wav=path.join(__dirname,'sfx.wav'); const a=fs.existsSync(wav)?`-i "${wav}" -c:a aac -b:a 192k -shortest`:'';
 execSync(`ffmpeg -y -loglevel error -framerate ${FPS} -i "${dir}/%04d.jpg" ${a} -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -movflags +faststart "${path.join(out,'Reel_No_Seas_Sapo.mp4')}"`);
 fs.rmSync(dir,{recursive:true,force:true});console.log('ok');})();
