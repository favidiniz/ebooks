// uso: node frames.js NN.html outdir dur fps [t1,t2,... para muestras PNG]
// Sirve la carpeta por HTTP (los módulos ES no cargan desde file://) y captura cada cuadro con seek(t).
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');const http=require('http');
const ROOT=__dirname;const MIME={'.html':'text/html','.js':'text/javascript','.css':'text/css','.svg':'image/svg+xml','.png':'image/png','.jpg':'image/jpeg','.ttf':'font/ttf','.json':'application/json','.webp':'image/webp'};
(async()=>{const [,,page,out,dur,fps,samples]=process.argv;fs.mkdirSync(out,{recursive:true});
const srv=http.createServer((q,r)=>{const f=path.join(ROOT,decodeURIComponent(q.url.split(/[?#]/)[0]));
  fs.readFile(f,(e,b)=>{if(e){r.writeHead(404);r.end();return}r.writeHead(200,{'Content-Type':MIME[path.extname(f)]||'application/octet-stream'});r.end(b)})}).listen(0);
const port=srv.address().port;
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:1080,height:1350}});
p.on('pageerror',e=>console.error('PAGEERR',e.message));p.on('console',m=>{if(m.type()==='error')console.error('CONSOLE',m.text())});
await p.goto(`http://localhost:${port}/${page}`);await p.waitForFunction(()=>window.READY_OK===true,null,{timeout:120000});
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
const ts=samples?samples.split(',').map(Number):[...Array(Math.round(dur*fps)).keys()].map(i=>i/fps);
let i=0;for(const t of ts){await p.evaluate(t=>window.seek(t),t);
await p.screenshot({path:`${out}/f${String(i++).padStart(4,'0')}.${samples?'png':'jpg'}`,...(samples?{}:{type:'jpeg',quality:96})});}
await b.close();srv.close();})();
