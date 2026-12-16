// Motor determinista MAGNO: cada lámina define window.scene(t); seek(t) dibuja ese instante exacto.
const $=id=>document.getElementById(id);
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const E={lin:t=>t,o2:t=>1-(1-t)*(1-t),o3:t=>1-Math.pow(1-t,3),o5:t=>1-Math.pow(1-t,5),i3:t=>t*t*t,io:t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2,
 back:t=>{const c=1.70158,c3=c+1;return 1+c3*Math.pow(t-1,3)+c*Math.pow(t-1,2)},
 // atracción magnética: acelera al acercarse (1/d²) y remata con un micro-rebote seco
 mag:t=>{if(t>=1)return 1;const a=Math.pow(t,2.6);return a},
 snap:t=>t>=1?1:1-Math.exp(-9*t)*Math.cos(16*t)};
const P=(t,a,b,e='o3')=>E[e](cl((t-a)/(b-a)));
const L=(a,b,p)=>a+(b-a)*p;
function chrome(k,total,{light=false}={}){
  const s=document.querySelector('.s');
  const logo=light?'assets/tryangle_principal_color.svg':'assets/tryangle_negativo_transparente.svg';
  s.insertAdjacentHTML('beforeend',`<div class="top"><img src="${logo}"><span class="num">${String(k).padStart(2,'0')} / ${String(total).padStart(2,'0')}</span></div>
  <div class="foot"><span>@tryangleagency</span><span class="ftrack"><i style="width:${k/total*100}%"></i></span><span>Caso real · MAGNO</span></div>`);
}
window.seek=t=>{window.scene&&window.scene(t)};
window.READY=window.READY||Promise.resolve();
