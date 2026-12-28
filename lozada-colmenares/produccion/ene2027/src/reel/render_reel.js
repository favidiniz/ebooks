// node render_reel.js reel_yo_de_enero.html 20 out.mp4 [audio.wav] [--stills]
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');const {execSync}=require('child_process');
(async()=>{const [f,dur,out,aud]=process.argv.slice(2);const stills=process.argv.includes('--stills');const FPS=30;
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve(__dirname,f));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
if(stills){for(const t of [0.8,2.5,4.6,8,11.5,14.2,16,18.5,19.8]){await p.evaluate(t=>render(t),t);await p.screenshot({path:`/tmp/claude-0/s/952002131875/scratchpad/reel_${t}.jpg`,type:'jpeg',quality:70});}await b.close();return;}
const dir=path.resolve(__dirname,'_fr');fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir);
for(let i=0;i<FPS*dur;i++){await p.evaluate(t=>render(t),i/FPS);await p.screenshot({path:`${dir}/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92});}
await b.close();
const a=aud&&aud!=='-'?`-i "${path.resolve(__dirname,aud)}" -c:a aac -b:a 160k -shortest`:'';
execSync(`ffmpeg -y -loglevel error -framerate ${FPS} -i "${dir}/%04d.jpg" ${a} -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -movflags +faststart "${path.resolve(__dirname,out)}"`);
fs.rmSync(dir,{recursive:true,force:true});console.log('ok',out);})();
