(function(){
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lin=(t,a,b)=>cl((t-a)/(b-a)),eo=x=>1-Math.pow(1-x,3);
const eob=x=>{const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
window.animSlide=function(s,t){
  const cover=s.dataset.cover==='1', i=+s.dataset.i, D=6;
  const bg=s.querySelector('.bg'); if(bg){const z=+(bg.dataset.z||1); const k=1.03+0.07*(z>0? t/D : 1-t/D); bg.style.transform=`scale(${k.toFixed(4)}) translateX(${((t/D-.5)*-14).toFixed(1)}px)`;}
  s.querySelectorAll('[data-in]').forEach(e=>{const d=+e.dataset.in; const p=cover?1:eo(lin(t,d,d+.7));
    e.style.opacity=p.toFixed(3); e.style.translate=`0 ${((1-p)*40).toFixed(1)}px`;});
  s.querySelectorAll('[data-pop]').forEach(e=>{const d=+e.dataset.pop; const p=cover?1:eob(lin(t,d,d+.8));
    e.style.opacity=cl(p*1.5).toFixed(3); e.style.scale=(.5+.5*p).toFixed(3);});
  s.querySelectorAll('[data-strike]').forEach(e=>{const d=+e.dataset.strike; const p=(cover&&!e.dataset.anim)?1:eo(lin(t,d,d+.5)); e.style.transform=`scaleX(${p.toFixed(3)})`;});
  s.querySelectorAll('[data-float]').forEach((e,k)=>{const a=+e.dataset.float||10; e.style.translate=`0 ${(Math.sin(t*Math.PI*2/3.5+k*1.3)*a).toFixed(1)}px`;});
  s.querySelectorAll('[data-rot]').forEach(e=>{const [a,b,d]=e.dataset.rot.split(',').map(Number); const p=cover?1:eo(lin(t,d,d+1.4)); e.style.transform=`rotate(${(a+(b-a)*p).toFixed(2)}deg)`;});
  s.querySelectorAll('[data-count]').forEach(e=>{if(!e._o)e._o=e.textContent; const d=+e.dataset.count; const p=cover?1:eo(lin(t,d,d+1.3));
    const m=e._o.match(/^(\D*)([\d.,]+)(.*)$/); if(!m)return; const raw=m[2]; const dec=(raw.split(',')[1]||'').length; const v=parseFloat(raw.replace(/\./g,'').replace(',','.'));
    let x=v*p; let str=dec?x.toFixed(dec).replace('.',','):Math.round(x).toLocaleString('es-ES'); e.textContent=p>=1?e._o:m[1]+str+m[3];});
  s.querySelectorAll('[data-arc]').forEach(c=>{const [a,b,d]=c.dataset.arc.split(',').map(Number); const p=cover?1:eo(lin(t,d,d+1.6)); const f=a+(b-a)*p;
    c.setAttribute('stroke-dasharray',`${(f*100).toFixed(2)} 100`); const dot=c.parentNode.querySelector('.arcdot'); if(dot){const R=+c.getAttribute('r'); const an=(f*360-90)*Math.PI/180; dot.setAttribute('cx',(R*Math.cos(an)).toFixed(1)); dot.setAttribute('cy',(R*Math.sin(an)).toFixed(1));}});
  s.querySelectorAll('[data-draw]').forEach(p=>{const d=+p.dataset.draw; const q=(cover&&!p.dataset.anim)?1:eo(lin(t,d,d+(+p.dataset.dur||1.4))); p.setAttribute('stroke-dasharray','1 1'); p.setAttribute('stroke-dashoffset',(1-q).toFixed(4));});
  s.querySelectorAll('[data-flame]').forEach((f,k)=>{const lit=+f.dataset.flame; const p=(cover?1:eob(lin(t,lit,lit+.6))); const fl=1+.06*Math.sin(t*17+k*2)+.04*Math.sin(t*29+k); f.style.transform=`scale(${(p*fl).toFixed(3)},${(p*(2-fl)).toFixed(3)})`;});
  s.querySelectorAll('[data-lvl]').forEach(b=>{const [a,c,d]=b.dataset.lvl.split(',').map(Number); const p=cover?1:eo(lin(t,d,d+1.3)); const v=a+(c-a)*p; b.style.height=v.toFixed(1)+'%'; const lab=b.parentNode.parentNode.querySelector('.lvl'); if(lab) lab.textContent=Math.round(v)+'%';});
  s.querySelectorAll('[data-move]').forEach(m=>{const [x0,y0,x1,y1,d]=m.dataset.move.split(',').map(Number); const p=cover?1:eo(lin(t,d,d+2)); m.style.translate=`${(x0+(x1-x0)*p).toFixed(1)}px ${(y0+(y1-y0)*p).toFixed(1)}px`;});
  s.querySelectorAll('[data-wd]').forEach(b=>{const [a,c,d]=b.dataset.wd.split(',').map(Number); const p=(cover&&!b.dataset.anim)?1:eo(lin(t,d,d+1.4)); const v=a+(c-a)*p; b.style.width=v.toFixed(1)+'%'; const lab=b.dataset.lab&&s.querySelector(b.dataset.lab); if(lab) lab.textContent=Math.round(v)+'%';});
  s.querySelectorAll('[data-tw]').forEach((e,k)=>{e.style.opacity=(.45+.55*Math.abs(Math.sin(t*1.7+k*2.3))).toFixed(2);});
  // hilo conductor: trazo continuo entre slides
  s.querySelectorAll('.thread').forEach(svg=>{const clip=svg.querySelector('.clipr'); const head=svg.querySelector('.head');
    const w=cover?1080:1080*eo(lin(t,.15,2.4)); const x=i*1080+w; clip.setAttribute('x',i*1080-20); clip.setAttribute('width',w+20);
    const path=svg.querySelector('.tpath'); if(head&&path){ // buscar punto del trazo en x
      const L=path.getTotalLength(); let lo=0,hi=L; for(let k=0;k<22;k++){const m=(lo+hi)/2; path.getPointAtLength(m).x<x?lo=m:hi=m;}
      const pt=path.getPointAtLength(lo); head.setAttribute('cx',pt.x); head.setAttribute('cy',pt.y); head.setAttribute('r',(14+3*Math.sin(t*6)).toFixed(1)); }
  });
};
})();
