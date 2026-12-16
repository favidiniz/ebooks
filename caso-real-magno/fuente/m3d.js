// Isotipo MAGNO en 3D: piezas separadas (barras, patas, anillo MagSafe) en metal real, listas para animar.
import * as THREE from 'three';
import {SVGLoader} from './vendor/three/addons/SVGLoader.js';
export {THREE};
const D=window.MAGNO;
function shapesOf(d){const svg=`<svg xmlns="http://www.w3.org/2000/svg"><path d="${d}"/></svg>`;
  const data=new SVGLoader().parse(svg);return data.paths.flatMap(p=>SVGLoader.createShapes(p));}
// textura de cepillado (lineal o radial tipo MagSafe), determinista
function brushed(kind='lin',size=1024,seed=7){
  const c=document.createElement('canvas');c.width=c.height=size;const g=c.getContext('2d');
  let s=seed;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;
  g.fillStyle='#808080';g.fillRect(0,0,size,size);
  if(kind==='lin'){for(let i=0;i<9000;i++){const y=rnd()*size,a=.015+rnd()*.045,v=rnd()>.5?255:0;
      g.strokeStyle=`rgba(${v},${v},${v},${a})`;g.lineWidth=.4+rnd()*.9;g.beginPath();g.moveTo(0,y);g.lineTo(size,y+(rnd()-.5)*3);g.stroke();}}
  else{const cx=size/2;for(let i=0;i<2600;i++){const r=rnd()*cx*1.42,a=.02+rnd()*.06,v=rnd()>.5?255:0;
      g.strokeStyle=`rgba(${v},${v},${v},${a})`;g.lineWidth=.5+rnd()*1.4;g.beginPath();g.arc(cx,cx,r,0,Math.PI*2);g.stroke();}}
  const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.colorSpace=THREE.NoColorSpace;return t;
}
// estudio fotográfico para reflejos: cajas de luz rectangulares sobre fondo oscuro
export function studioEnv(renderer,{warm=0,key=1,front=1.1,tint=0x050506,frontTint=[1,1,1]}={}){
  const sc=new THREE.Scene();sc.background=new THREE.Color(tint);
  const box=(w,h,x,y,z,ry,rx,int,col=0xffffff)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({color:new THREE.Color(col).multiplyScalar(int),side:THREE.DoubleSide}));
    m.position.set(x,y,z);m.rotation.set(rx||0,ry||0,0);sc.add(m);};
  box(9,1.2,0,6,-2,0,Math.PI/2.4,5*key);          // tira cenital larga
  box(2.2,7,-7,1,2,Math.PI/2.6,0,3.2*key);         // softbox izquierda
  box(1.2,7,7,0.5,1,-Math.PI/2.6,0,2.2*key);       // tira derecha
  box(12,3,0,-5,3,0,-Math.PI/2.2,.35);             // rebote de piso
  box(6,4,0,1,-9,0,0,.5);                          // fondo
  box(1.4,1.4,3,3.5,7,Math.PI,0,6);                // chispa frontal
  const fr=new THREE.Mesh(new THREE.PlaneGeometry(14,9),new THREE.ShaderMaterial({side:THREE.DoubleSide,uniforms:{k:{value:front},tc:{value:new THREE.Vector3(...frontTint)}},
    vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
    fragmentShader:'varying vec2 v;uniform float k;uniform vec3 tc;void main(){float g=smoothstep(0.,1.,v.y);float s=1.-abs(v.x-.5)*1.6;gl_FragColor=vec4(tc*k*mix(.08,1.,g)*s,1.);}'}));
  fr.position.set(0,1,9);fr.rotation.y=Math.PI;sc.add(fr);      // panel frontal degradado (detrás de cámara)
  const pm=new THREE.PMREMGenerator(renderer);const rt=pm.fromScene(sc,.035);return rt.texture;
}
export function makeRenderer(canvas,{w=1080,h=1350,exposure=1.05}={}){
  const r=new THREE.WebGLRenderer({canvas,antialias:true,alpha:true,preserveDrawingBuffer:true});
  r.setPixelRatio(1);r.setSize(w,h,false);r.toneMapping=THREE.ACESFilmicToneMapping;r.toneMappingExposure=exposure;
  r.outputColorSpace=THREE.SRGBColorSpace;return r;
}
export const MAT={
  grafito:()=>{const m=new THREE.MeshPhysicalMaterial({color:0x4a4c52,metalness:1,roughness:.30,clearcoat:.35,clearcoatRoughness:.2});
     m.roughnessMap=brushed('lin');m.anisotropy=.7;m.anisotropyRotation=Math.PI/4;return m;},
  plataLin:()=>{const m=new THREE.MeshPhysicalMaterial({color:0xd4d6db,metalness:1,roughness:.24,clearcoat:.25,clearcoatRoughness:.15});
     m.roughnessMap=brushed('lin');m.anisotropy=.6;m.anisotropyRotation=Math.PI/4;return m;},
  plata:()=>{const m=new THREE.MeshPhysicalMaterial({color:0xdcdde1,metalness:1,roughness:.16});m.roughnessMap=brushed('rad',1024,11);m.anisotropy=.5;return m;},
  pulido:()=>new THREE.MeshPhysicalMaterial({color:0xe6e7ea,metalness:1,roughness:.06}),
  azul:()=>new THREE.MeshPhysicalMaterial({color:0x007AFF,metalness:.2,roughness:.25,clearcoat:1,emissive:0x003a99,emissiveIntensity:.25}),
};
// construye el isotipo: devuelve {group, parts:{barL,barR,legL,legR,ring}}; unidades: 1 = 1000px del SVG
export function buildIso({depth=60,bevel=10,matBars=MAT.grafito(),matRing=MAT.plata(),ringDepth=90}={}){
  const S=1/1000,cx=(D.ISO[0]+D.ISO[2])/2,cy=(D.ISO[1]+D.ISO[3])/2;
  const group=new THREE.Group();const parts={};
  const mk=(name,shapes,dep,mat)=>{
    const g=new THREE.ExtrudeGeometry(shapes,{depth:dep,bevelEnabled:true,bevelThickness:bevel,bevelSize:bevel*.8,bevelSegments:6,curveSegments:96});
    g.translate(-cx,-cy,-dep/2);g.scale(S,-S,-S);g.computeBoundingBox();const c=new THREE.Vector3();g.boundingBox.getCenter(c);g.translate(-c.x,-c.y,-c.z);
    g.computeVertexNormals();
    // UV planos para el cepillado
    const pos=g.attributes.position,uv=g.attributes.uv,nr=g.attributes.normal;
    for(let i=0;i<pos.count;i++){const x=(pos.getX(i)+c.x)*1.2,y=(pos.getY(i)+c.y)*1.2,z=(pos.getZ(i)+c.z)*1.2;
      if(Math.abs(nr.getZ(i))>.6)uv.setXY(i,x,y);else uv.setXY(i,(x+y)*.7,z);}
    const m=new THREE.Mesh(g,mat);const pv=new THREE.Group();pv.position.copy(c);pv.add(m);pv.userData.home=c.clone();
    group.add(pv);parts[name]=pv;return pv;};
  ['barL','barR','legL','legR'].forEach(n=>mk(n,shapesOf(D[n]),depth,matBars));
  const ring=new THREE.Shape();ring.absarc(D.C[0],D.C[1],D.RO,0,Math.PI*2,false);
  const hole=new THREE.Path();hole.absarc(D.C[0],D.C[1],D.RI,0,Math.PI*2,true);ring.holes.push(hole);
  mk('ring',[ring],ringDepth,matRing);
  return {group,parts};
}

// Acumulador de sub-cuadros: desenfoque de movimiento real (promedia K instantes dentro del obturador)
export function makeAccum(renderer,w=1080,h=1350,ss=1){w*=ss;h*=ss;
  const opt={type:THREE.HalfFloatType,colorSpace:THREE.LinearSRGBColorSpace,samples:4};
  const one=new THREE.WebGLRenderTarget(w,h,opt),acc=new THREE.WebGLRenderTarget(w,h,{type:THREE.HalfFloatType});
  const cam=new THREE.OrthographicCamera(-1,1,1,-1,0,1);
  const addM=new THREE.ShaderMaterial({uniforms:{tex:{value:one.texture},k:{value:1}},transparent:true,blending:THREE.AdditiveBlending,depthTest:false,depthWrite:false,
    vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:'varying vec2 v;uniform sampler2D tex;uniform float k;void main(){gl_FragColor=texture2D(tex,v)*k;}'});
  const outM=new THREE.ShaderMaterial({uniforms:{tex:{value:acc.texture}},depthTest:false,depthWrite:false,toneMapped:true,
    vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',
    fragmentShader:'varying vec2 v;uniform sampler2D tex;void main(){vec4 c=texture2D(tex,v);vec3 rgb=c.a>0.?c.rgb/c.a:vec3(0.);gl_FragColor=vec4(rgb,c.a);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\ngl_FragColor.rgb*=gl_FragColor.a;}'});
  addM.premultipliedAlpha=true;outM.premultipliedAlpha=true;outM.blending=THREE.NoBlending;
  const quad=new THREE.Mesh(new THREE.PlaneGeometry(2,2),addM),qs=new THREE.Scene();qs.add(quad);
  return function render(scene,camera,t,K,shutter,apply){
    renderer.setClearColor(0x000000,0);renderer.setRenderTarget(acc);renderer.clear();
    for(let i=0;i<K;i++){const ti=K>1?t-shutter/2+shutter*(i+.5)/K:t;apply(ti);
      renderer.setRenderTarget(one);renderer.clear();renderer.render(scene,camera);
      quad.material=addM;addM.uniforms.k.value=1/K;renderer.autoClear=false;renderer.setRenderTarget(acc);renderer.render(qs,cam);renderer.autoClear=true;}
    renderer.setRenderTarget(null);renderer.clear();quad.material=outM;renderer.render(qs,cam);
  };
}
