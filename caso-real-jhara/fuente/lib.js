// Motor de animación determinista: cada lámina define window.scene(t) y usa estos helpers.
const NS='http://www.w3.org/2000/svg';
const $=id=>document.getElementById(id);
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const E={lin:t=>t,o3:t=>1-Math.pow(1-t,3),o5:t=>1-Math.pow(1-t,5),io:t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2,
 back:t=>{const c=1.70158,c3=c+1;return 1+c3*Math.pow(t-1,3)+c*Math.pow(t-1,2)},
 spring:t=>t>=1?1:1-Math.exp(-6.5*t)*Math.cos(10*t)};
const P=(t,a,b,e='o3')=>E[e](cl((t-a)/(b-a)));
const L=(a,b,p)=>a+(b-a)*p;

// ---------- chrome fijo (logo, numeración, pie con barra de progreso) ----------
function chrome(k,total){
  const s=document.querySelector('.s');
  s.insertAdjacentHTML('beforeend',`<div class="top"><img src="a/tryangle_negativo_transparente.svg"><span class="num">${String(k).padStart(2,'0')} / ${String(total).padStart(2,'0')}</span></div>
  <div class="foot"><span>@tryangleagency</span><span class="ftrack"><i style="width:${k/total*100}%"></i></span><span>Caso real · JHARA</span></div><div class="grain"></div>`);
}

// ---------- bocetos (paths con trazo que se dibuja) ----------
function sketch(svg,data,{w=2,order='y',color}={}){
  svg.setAttribute('viewBox',`0 0 ${data.w} ${data.h}`);
  const ps=data.paths.map((p,i)=>{const el=document.createElementNS(NS,'path');el.setAttribute('d',p.d);el.style.strokeWidth=w;
    if(color)el.style.stroke=color;svg.appendChild(el);const len=el.getTotalLength();el.style.strokeDasharray=len+' '+len;el.style.strokeDashoffset=len;
    const k=order==='x'?p.x/data.w:order==='i'?i/data.paths.length:(i<10?i*.001:.05+p.y/data.h*.95);return{el,len,k}});
  const ks=ps.map(p=>p.k).sort((a,b)=>a-b);ps.forEach(p=>p.r=ks.indexOf(p.k)/ps.length);
  return {ps,draw(p,spread=.55){ps.forEach(q=>{const loc=cl((p-q.r*spread)/(1-spread));q.el.style.strokeDashoffset=q.len*(1-E.io(loc));})}};
}

// ---------- objeto: boceto -> foto -> se posiciona -> se separa del fondo ----------
function mkObj(c){
  const d=D[c.sk];const host=c.parent?$(c.parent):document.querySelector('.s');
  const w=document.createElement('div');w.className='wrap';w.id=c.id;
  Object.assign(w.style,{left:c.x+'px',top:c.y+'px',width:c.w+'px',height:c.h+'px',zIndex:c.z||3});
  const sc=Math.max(c.w/d.w,c.h/d.h),sw=d.w*sc,sh=d.h*sc,ox=(c.w-sw)*(c.ox??.5),oy=(c.h-sh)*(c.oy??.5);
  const st=`left:${ox}px;top:${oy}px;width:${sw}px;height:${sh}px`;
  w.innerHTML=`<div class="card" style="border-radius:${c.radius??24}px"><div class="stage" style="${st}"><img class="ph" src="${c.img}"></div></div>
   <div class="frame" style="border-radius:${c.radius??24}px"></div>
   <div class="skclip" style="border-radius:${c.radius??24}px"><div class="stage" style="${st}"><svg class="sk"></svg></div></div>
   ${c.cut?`<div class="stage" style="${st}"><img class="cut" src="${c.cut}"></div>`:''}
   ${c.label?`<div class="olabel">${c.label}</div>`:''}`;
  host.appendChild(w);
  const card=w.querySelector('.card'),ph=w.querySelector('.ph'),cut=w.querySelector('.cut'),fr=w.querySelector('.frame'),lab=w.querySelector('.olabel');
  const S=sketch(w.querySelector('.sk'),d,{w:c.sw||Math.max(1.2,1.6/sc)});
  const T=c.t; // {sk:[a,b],ph:[a,b],mv:[a,b],pop:[a,b],from:{x,y,r,s}}
  const to={x:0,y:0,r:c.r||0,s:1},f=Object.assign({},to,T.from||{});
  return {el:w,update(t){
    const mv=T.mv?P(t,T.mv[0],T.mv[1],'spring'):1;
    const endt=(T.pop||T.ph)[1],idle=P(t,endt,endt+.6),fl=c.float===false?0:Math.sin((t-endt)*1.5+c.x)*3.5*idle;
    w.style.transform=`translate(${L(f.x,to.x,mv)}px,${L(f.y,to.y,mv)+fl}px) rotate(${L(f.r,to.r,mv)}deg) scale(${L(f.s,to.s,mv)})`;
    w.style.opacity=t<T.sk[0]?0:1;
    if(!c.nosk)S.draw(P(t,T.sk[0],T.sk[1],'o3'));
    const pp=P(t,T.ph[0],T.ph[1],'io');
    if(c.reveal==='wipe')card.style.clipPath=`inset(${(1-pp)*100}% 0 0 0 round ${c.radius??24}px)`;
    else if(c.reveal==='fade'){card.style.clipPath='none';card.style.opacity=pp;}
    else card.style.clipPath=`circle(${pp*76}% at ${c.cx??55}% ${c.cy??55}%)`;
    w.querySelector('.sk').style.opacity=c.nosk?0:1-P(t,T.ph[0]+.3,T.ph[1]+.25);
    const ring=c.ring??0;
    fr.style.boxShadow=pp>0?`0 ${40*pp}px ${80*pp}px rgba(0,0,0,${.6*pp})${ring?`, 0 0 0 ${ring*pp}px rgba(244,237,227,${pp})`:`, 0 0 0 1.5px rgba(244,237,227,${.16*pp})`}`:'none';
    if(cut){const q=T.pop?P(t,T.pop[0],T.pop[1],'back'):0;cut.style.opacity=pp>=1?1:0;
      cut.style.transform=`translate(${-4*q}px,${-10*q}px) scale(${1+(c.popS??.06)*q})`;
      cut.style.filter=`drop-shadow(0 ${22*q}px ${28*q}px rgba(0,0,0,${.65*q}))`;
      ph.style.filter=`brightness(${1-.38*q}) blur(${2.5*q}px)`;}
    if(lab){const lp=P(t,T.ph[1]-.1,T.ph[1]+.45,'back');lab.style.opacity=cl(lp*2);lab.style.transform=`translateY(${(1-lp)*14}px) scale(${L(.8,1,lp)})`;}
  }};
}

// ---------- animaciones declarativas: data-a="tipo,inicio,duración" ----------
let ANIM=[];
function initAnims(){
  ANIM=[...document.querySelectorAll('[data-a]')].map(el=>{const [type,a,dur]=el.dataset.a.split(',');
    const o={el,type,a:+a,b:+a+(+dur||.6)};
    if(type==='draw'){o.len=el.getTotalLength();el.style.strokeDasharray=o.len+' '+o.len;}
    if(type==='rise'||type==='riseR'){el.style.display='inline-block';}
    return o;});
}
function runAnims(t){
  for(const o of ANIM){const {el,type}=o;
    switch(type){
      case 'rise':{const p=P(t,o.a,o.b,'o5');el.style.transform=`translateY(${(1-p)*135}%)`;el.style.opacity=cl(p*5);break}
      case 'riseR':{const p=P(t,o.a,o.b,'back');el.style.transform=`translateY(${(1-p)*135}%) rotate(${(1-p)*-7}deg)`;el.style.opacity=cl(p*5);break}
      case 'fade':{const p=P(t,o.a,o.b);el.style.opacity=p;el.style.transform=`translateY(${(1-p)*26}px)`;break}
      case 'fadeo':{el.style.opacity=P(t,o.a,o.b);break}
      case 'pop':{const p=P(t,o.a,o.b,'back');el.style.opacity=cl(p*2);el.style.transform=`scale(${L(.55,1,p)})`;break}
      case 'popR':{const p=P(t,o.a,o.b,'back');const r=+(el.dataset.r||0);el.style.opacity=cl(p*2);el.style.transform=`scale(${L(.4,1,p)}) rotate(${L(r-14,r,p)}deg)`;break}
      case 'drop':{const p=P(t,o.a,o.b,'spring');const r=+(el.dataset.r||0);el.style.opacity=cl(p*3);el.style.transform=`translateY(${(1-p)*-160}px) rotate(${L(r+10,r,p)}deg)`;break}
      case 'write':{const p=P(t,o.a,o.b,'io');el.style.clipPath=`inset(-30px ${100-p*100}% -30px -20px)`;el.style.visibility=p>0?'visible':'hidden';break}
      case 'grow':{const p=P(t,o.a,o.b,'io');el.style.transform=`scaleX(${p})`;break}
      case 'growY':{const p=P(t,o.a,o.b,'back');el.style.transform=`scaleY(${Math.max(.001,p)})`;break}
      case 'draw':{const p=P(t,o.a,o.b,'io');el.style.strokeDashoffset=o.len*(1-p);el.style.opacity=p>0?1:0;break}
      case 'slideL':{const p=P(t,o.a,o.b,'o5');el.style.opacity=cl(p*1.5);el.style.transform=`translateX(${(1-p)*-120}px)`;break}
      case 'slideR':{const p=P(t,o.a,o.b,'o5');el.style.opacity=cl(p*1.5);el.style.transform=`translateX(${(1-p)*120}px)`;break}
      case 'count':{const p=P(t,o.a,o.b,'o3');el.textContent=Math.round(p*(+el.dataset.n));break}
    }}
}

// ---------- fondo vivo común ----------
function liveBg(t,el){
  const gx=Math.sin(t*.6)*4,gy=Math.cos(t*.5)*3;
  el.style.background=`radial-gradient(70% 55% at ${85+gx}% ${80+gy}%, rgba(134,60,13,.5) 0%, transparent 70%),
   radial-gradient(60% 45% at ${10-gx}% ${8+gy}%, rgba(77,39,14,.75) 0%, transparent 70%),
   radial-gradient(50% 40% at 0% 98%, rgba(22,48,43,.45) 0%, transparent 70%), #1a0d06`;
  el.style.transform=`scale(${L(1.06,1,P(t,0,3.5))})`;
}
window.seek=t=>{runAnims(t);window.scene&&window.scene(t)};
window.addEventListener('load',()=>{initAnims();seek(+(location.hash.slice(1)||99))});
