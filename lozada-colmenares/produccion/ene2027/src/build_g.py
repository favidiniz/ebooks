# Carruseles gráficos enero 2027 (fondo naranja, letras beige, fotos intervenidas). Uso: python3 build_g.py
RIF='RIF J-30215603-3'
def page(cid,css,slides,story=False):
    k=' story' if story else ''
    body=''.join(f'<div class="slide {cid[:2]} G{k}" data-name="{cid}_{i+1}" data-i="{i}" data-cover="{1 if i==0 else 0}">{h}</div>\n' for i,h in enumerate(slides))
    open(f'{cid}.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"><style>{GCSS}{css}</style></head><body>{body}</body></html>')
def duo(f,pos='50% 50%',op=.5,z=1,src='img/bq/'):
    return f'<div class="duo"><img class="bg" src="{src}{f}" data-z="{z}" style="object-position:{pos};opacity:{op}"></div>'
def photo(f,pos='50% 50%',z=1,src='img/dp/',filt=''):
    return f'<img class="bg" src="{src}{f}" data-z="{z}" style="object-position:{pos};{filt}">'
def head(i,n,tag): return f'<span class="gtag" data-in=".05">{tag}</span><span class="gcnt">{i+1}/{n}</span>'
def foot(color=False): return f'<div class="gfoot"><img src="img/LCA_logo_{"color" if color else "blanco"}.svg"><span>{RIF}</span></div>'
def T(i,t,sub='',style=''):
    h=f'<h1 data-in=".2">{t}</h1>' if i==0 else f'<h2 data-in=".25">{t}</h2>'
    return f'<div class="gtxt" style="{style}">{h}{f"<div class=gsub data-in=.5>{sub}</div>" if sub else ""}</div>'
def src(t,style=''): return f'<div class="gsrc" data-in=".9" style="{style}">{t}</div>'
CK='<svg viewBox="0 0 24 24" width="26" height="26"><path d="M5 12.5l4.2 4.2L19 7" fill="none" stroke="#F4F0EA" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SHIELD='<svg viewBox="0 0 100 116" width="{w}" height="{h}"><path d="M50 4 L92 20 V56 C92 84 72 104 50 112 C28 104 8 84 8 56 V20 Z" fill="{f}" stroke="{s}" stroke-width="7" stroke-linejoin="round"/><path d="M30 58 l14 14 l26 -28" fill="none" stroke="{s}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg>'

GCSS='''.G{background:var(--o);color:var(--bg)}
.G .duo{position:absolute;inset:0;background:var(--o);overflow:hidden}
.G .duo .bg{filter:grayscale(1) contrast(1.2);mix-blend-mode:multiply}
.G .gtag{position:absolute;top:60px;left:64px;border:3px solid var(--bg);border-radius:40px;padding:5px 22px 7px;font-size:25px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--bg);z-index:5}
.G .gcnt{position:absolute;top:66px;right:66px;font-size:26px;font-weight:700;letter-spacing:.1em;color:var(--bg);z-index:5}
.G .gtxt{position:absolute;left:64px;right:64px;top:140px;z-index:4}
.G h1{font-size:96px;line-height:1.2;font-weight:900;letter-spacing:-.03em;margin:0}
.G h2{font-size:74px;line-height:1.22;font-weight:900;letter-spacing:-.025em;margin:0}
.G .gsub{font-size:34px;line-height:1.22;font-weight:500;margin-top:20px;max-width:900px}
.G .gsrc{position:absolute;left:64px;right:64px;font-size:19px;line-height:1.25;z-index:4;text-shadow:0 1px 6px rgba(80,30,10,.6)}
.G .gfoot{position:absolute;left:64px;right:64px;bottom:26px;display:flex;justify-content:space-between;align-items:center;z-index:6}
.G .gfoot img{height:56px}.G .gfoot span{font-size:21px;font-weight:500}
.G .hl{background:var(--bg);color:var(--o);padding:0 14px 4px;border-radius:8px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.G .ul{color:var(--ink)}
.G .card{position:absolute;background:var(--bg);color:var(--ink);border-radius:26px;padding:30px 34px;box-shadow:0 20px 40px rgba(70,30,10,.25);z-index:4;left:auto;right:auto;bottom:auto}
.G .big{font-weight:900;letter-spacing:-.04em;line-height:.9}
.G .print{position:absolute;background:#fff;padding:12px 12px 40px;box-shadow:0 18px 30px rgba(0,0,0,.3);z-index:3}
.G .print .in{position:relative;width:100%;height:100%;overflow:hidden}
.G .print i{position:absolute;left:0;right:0;bottom:8px;text-align:center;font-style:normal;font-size:19px;font-weight:700;color:var(--ink)}
.G .ckrow{display:flex;gap:16px;align-items:center;font-size:32px;font-weight:700;line-height:1.25;margin-top:16px}
.G .ckb{width:44px;height:44px;border-radius:50%;background:var(--o);display:flex;align-items:center;justify-content:center;flex:none}
'''

# ============ G1 · EL PROPÓSITO QUE NO SE RINDE (batería que baja y se blinda)
G1CSS='''.G1 .bat{position:absolute;left:64px;top:1112px;width:740px;height:132px;border:8px solid var(--bg);border-radius:30px;padding:10px;z-index:4}
.G1 .bat:after{content:"";position:absolute;right:-34px;top:34px;width:22px;height:50px;background:var(--bg);border-radius:0 10px 10px 0}
.G1 .fill{height:100%;background:var(--bg);border-radius:16px;position:relative;overflow:hidden}
.G1 .pct{position:absolute;left:850px;top:1140px;font-size:62px;font-weight:900;letter-spacing:-.03em;z-index:4}
.G1 .shield{position:absolute;left:370px;top:1092px;z-index:5}
.G1 .cal{left:64px;top:610px;width:600px;rotate:-3deg;padding:26px 30px}
.G1 .cal b{display:block;font-size:30px;color:var(--o);letter-spacing:.1em;margin-bottom:10px}
.G1 .grid{display:grid;grid-template-columns:repeat(7,1fr);gap:4px;text-align:center;font-size:26px;font-weight:600}
.G1 .grid span{position:relative;height:44px;line-height:44px}.G1 .grid .h{color:#8E8882;font-size:20px}
.G1 .grid .x{color:var(--o);font-weight:900}
.G1 .grid .x svg{position:absolute;left:-16px;top:-12px;width:90px;height:68px;overflow:visible}
'''
def cal():
    g=''.join(f'<span class="h">{d}</span>' for d in 'LMMJVSD')+'<span></span>'*4
    for d in range(1,32):
        g+=(f'<span class="x">12<svg viewBox="0 0 90 68"><path d="M45 4 C76 4 88 20 86 36 C84 56 62 64 42 64 C16 64 3 50 4 32 C5 16 24 6 52 8" fill="none" stroke="#EC6C2D" stroke-width="5" stroke-linecap="round" pathLength="1" data-draw="1.3" data-anim="1"/></svg></span>' if d==12 else f'<span>{d}</span>')
    return f'<div class="card cal" data-pop=".7"><b>ENERO 2027</b><div class="grid">{g}</div></div>'
G1=[dict(ph='bq1.jpg',pos='50% 40%',tag='Propósitos 2027',t='1 de enero:<br>arrancaste<br><span class="hl">con todo.</span>',sub='Guarda este carrusel. Lo vas a necesitar el día 12.',lv=(100,100)),
    dict(ph='bq6.jpg',pos='50% 50%',tag='El día marcado',t='Pero hay<br>un día marcado.',sub='El <b>martes 12 de enero de 2027</b>: el día en que más gente abandona sus propósitos.',lv=(100,30),w=cal(),s='Fuente: Strava y Runna, «Quitter\'s Day» (segundo martes de enero).'),
    dict(ph='bq2.jpg',pos='50% 45%',tag='La buena noticia',t='Lo que sí<br>funciona:',sub='',lv=(30,60),w='<div class="abs" style="left:58px;top:430px;z-index:4"><div class="big" style="font-size:300px" data-count=".6">15%</div><div style="font-size:38px;font-weight:600;line-height:1.2;max-width:860px;margin-top:10px" data-in="1">más propensos a seguir fueron quienes se pusieron <span class="hl">una meta concreta.</span></div></div>',s='Fuente: Strava, informe «Year in Sport» / análisis de Quitter\'s Day.'),
    dict(ph='bq4.jpg',pos='50% 40%',tag='Se hacen una vez',t='Hay propósitos<br>que te cuidan<br><span class="hl">todo el año.</span>',sub='',lv=(60,100),sh=True,
         w='<div class="card" style="left:64px;top:600px;width:820px" data-in=".6">'+''.join(f'<div class="ckrow"><span class="ckb" data-pop="{1+k*.35}">{CK}</span>{x}</div>' for k,x in enumerate(['Revisar cuándo vence tu póliza','Guardar el número de emergencias','Agendar tu chequeo médico']))+'<div style="font-size:26px;color:var(--o);font-weight:800;margin-top:22px">Guarda este post para el 12.</div></div>',s='Recomendación Lozada Colmenares & Asociados.')]
def g1(i,s):
    a,b=s['lv']
    sh=f'<div class="shield" data-pop="2">{SHIELD.format(w=150,h=174,f="#EC6C2D",s="#F4F0EA")}</div>' if s.get('sh') else ''
    return f'''{duo(s["ph"],s["pos"],.5,1 if i%2==0 else -1)}<div class="grain"></div>{head(i,4,s["tag"])}
{T(i,s["t"],s["sub"])}{s.get("w","")}
<div class="bat"><div class="fill" data-wd="{a},{b},.5" data-anim="1" data-lab=".pct" style="width:{b}%"></div></div><div class="pct">{b}%</div>{sh}
{src(s["s"],"top:1290px") if "s" in s else ""}{foot()}'''
page('G1_el_proposito_que_no_se_rinde',G1CSS,[g1(i,s) for i,s in enumerate(G1)])

# ============ G2 · GUÍA DEL PEREGRINO (la ruta avanza en la franja inferior)
STOPS=['Santa Rosa','1','2','3','4','5','Catedral']
G2CSS='''.G2 .rbar{position:absolute;left:0;right:0;bottom:0;height:214px;background:var(--bg);color:var(--ink);z-index:5}
.G2 .rbar svg{position:absolute;left:0;top:0}
.G2 .gfoot span{color:var(--ink)}
.G2 .blk{position:absolute;left:64px;background:var(--o);padding:28px 34px 30px;z-index:4;max-width:880px}
.G2 .tl{position:absolute;left:64px;right:64px;top:560px;z-index:4}
.G2 .row{display:flex;gap:26px;align-items:flex-start;margin-bottom:22px}
.G2 .dt{flex:none;width:150px;background:var(--bg);color:var(--o);border-radius:16px;text-align:center;padding:8px 0 10px;font-weight:900;line-height:1}
.G2 .dt b{display:block;font-size:52px;letter-spacing:-.03em}.G2 .dt small{font-size:20px;letter-spacing:.14em}
.G2 .row p{font-size:30px;line-height:1.22;font-weight:500;padding-top:6px}.G2 .row p b{font-weight:800}
.G2 .row.k .dt{background:var(--ink);color:var(--bg)}
.G2 .map{position:absolute;left:40px;top:470px;width:1000px;height:640px;z-index:4}
.G2 .chip{position:absolute;background:var(--bg);color:var(--o);font-weight:900;border-radius:40px;padding:10px 28px 12px;font-size:40px;z-index:4}
'''
def rbar(i):
    pr=[0,1,3,5,6]; x0=110; dx=(1080-220)/6
    a=pr[i-1] if i>0 else 0; b=pr[i]
    nodes=''
    for k,n in enumerate(STOPS):
        x=x0+k*dx; done=k<=b
        r=20 if n in('Santa Rosa','Catedral') else 15
        nodes+=f'<circle cx="{x}" cy="62" r="{r}" fill="{"#EC6C2D" if done else "#F4F0EA"}" stroke="#EC6C2D" stroke-width="5"/>'
        nodes+=f'<text x="{x}" y="{118}" text-anchor="middle" font-family="Jost" font-weight="{800 if n in("Santa Rosa","Catedral") else 600}" font-size="{22 if len(n)>1 else 24}" fill="#45413E">{n}</text>'
    xa=x0+a*dx; xb=x0+b*dx
    walker=f'<g data-move="{xa},0,{xb},0,.4"><circle cx="0" cy="62" r="30" fill="#EC6C2D" opacity=".25"/><circle cx="0" cy="62" r="12" fill="#45413E"/></g>'
    return f'''<div class="rbar"><svg width="1080" height="150" viewBox="0 0 1080 150"><line x1="{x0}" y1="62" x2="{x0+6*dx}" y2="62" stroke="#ADADAD" stroke-width="5" stroke-dasharray="2 12" stroke-linecap="round"/>
<line x1="{x0}" y1="62" x2="{xa}" y2="62" stroke="#EC6C2D" stroke-width="9" stroke-linecap="round"/>
<line x1="{xa}" y1="62" x2="{xb if b>a else xa+0.01}" y2="62" stroke="#EC6C2D" stroke-width="9" stroke-linecap="round" pathLength="1" data-draw=".4" data-dur="2" data-anim="1"/>{nodes}{walker}</svg>{foot(True)}</div>'''
def gmap():
    P=[(70,70,'Iglesia Santa Rosa de Lima','r'),(250,150,'Av. Lara c/ Bracamonte','r'),(400,250,'Plaza Macario Yépez','r'),(540,330,'Av. Morán c/ Venezuela','r'),(690,410,'Av. Venezuela c/ Av. Vargas','l'),(800,490,'Calle 26 c/ Av. Venezuela','l'),(920,560,'Catedral','l')]
    d='M'+' L'.join(f'{x},{y}' for x,y,_,_ in P)
    g=f'<path d="{d}" fill="none" stroke="#F4F0EA" stroke-opacity=".35" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
    g+=f'<path d="{d}" fill="none" stroke="#F4F0EA" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" pathLength="1" data-draw=".4" data-dur="3.4" data-anim="1"/>'
    for k,(x,y,l,side) in enumerate(P):
        lab=STOPS[k] if 0<k<6 else ''
        g+=f'<g data-pop="{.5+k*.5}" style="transform-origin:{x}px {y}px;transform-box:view-box"><circle cx="{x}" cy="{y}" r="{26 if lab=="" else 24}" fill="{"#45413E" if lab=="" else "#F4F0EA"}" stroke="#F4F0EA" stroke-width="5"/>'
        g+=f'<text x="{x}" y="{y+9}" text-anchor="middle" font-family="Jost" font-weight="900" font-size="26" fill="#EC6C2D">{lab}</text>'
        tx=x+40 if side=='r' else x-40
        g+=f'<text x="{tx}" y="{y-14 if side=="r" else y+48}" text-anchor="{"start" if side=="r" else "end"}" font-family="Jost" font-weight="{800 if lab=="" else 600}" font-size="{30 if lab=="" else 27}" fill="#F4F0EA">{l}</text></g>'
    return f'<svg class="map" viewBox="0 0 1000 640">{g}</svg>'
G2=[dict(k='cover'),dict(k='crono'),dict(k='ruta'),dict(k='solo'),dict(k='camino')]
def g2(i,s):
    k=s['k']; n=5
    if k=='cover':
        body=f'''{photo("virgen_urna_noche.jpg","30% 32%",1)}<div class="grain"></div>
<div class="blk" style="top:810px">{'<h1 style="font-size:84px">¿Vienes a<br>Barquisimeto<br>el 14?</h1>'}<div class="gsub" style="margin-top:14px">Esta guía es para ti. <b>Desliza →</b></div></div>'''
        tag='Divina Pastora · Visita 169'
    elif k=='crono':
        R=[('5','ENE','<b>Bajada de la imagen</b> (10:00 am) y recorrido por la Plaza Bolívar.'),('6','ENE','<b>Misa del Deporte</b> e inicio de la ruta turística.'),('12','ENE','<b>Misa del Cultor Larense</b> y serenata a la Virgen.'),('13','ENE','<b>Vigilia</b> en Santa Rosa.'),('14','ENE','<b>Misa de salida</b> presidida por el arzobispo y <b>procesión a la Catedral.</b>')]
        rows=''.join(f'<div class="row{" k" if d=="14" else ""}" data-in="{.5+j*.3}"><div class="dt"><b>{d}</b><small>{m}</small></div><p>{t}</p></div>' for j,(d,m,t) in enumerate(R))
        body=f'''{duo("santarosa_arco_atardecer.jpg","50% 50%",.45,1,"img/dp/")}<div class="grain"></div>{T(1,'Antes del 14<br>también <span class="hl">hay cita.</span>')}
<div class="print" style="right:64px;top:150px;width:300px;height:260px;rotate:5deg" data-pop=".4"><div class="in">{photo("santarosa_arco_tarde.jpg","50% 40%",1)}</div><i>Santa Rosa</i></div>
<div class="tl">{rows}</div>{src("Fuente: Arquidiócesis de Barquisimeto, Comisión Central de la visita 169 (dic. 2026).","top:1170px")}'''
        tag='Cronograma 2027'
    elif k=='ruta':
        body=f'''{duo("procesion_obelisco_catedral.jpg","50% 50%",.35,-1,"img/dp/")}<div class="grain"></div>{T(1,'La ruta,<br><span class="hl">parada a parada.</span>')}
{gmap()}<div class="chip" style="right:64px;top:400px" data-pop="3">≈7,5 km · ≈7 h</div>
{src("Esquema referencial. Fuentes: recorrido publicado por la Arquidiócesis de Barquisimeto (vía Últimas Noticias) y El Diario.","top:1150px")}'''
        tag='El recorrido'
    elif k=='solo':
        body=f'''{duo("multitud_calle.jpg","50% 50%",.4,1,"img/dp/")}<div class="grain"></div>{T(1,'No vas solo.')}
<div class="print" style="left:64px;top:300px;width:450px;height:330px;rotate:-4deg" data-pop=".4"><div class="in">{photo("procesion_cielo_azul.jpg","50% 50%",1)}</div><i>Av. Venezuela</i></div>
<div class="print" style="right:64px;top:340px;width:430px;height:320px;rotate:4deg" data-pop=".7"><div class="in">{photo("multitud_aerea.jpg","50% 50%",-1)}</div><i>Llegada a la Catedral</i></div>
<div class="abs" style="left:64px;top:700px;z-index:4"><div class="big" style="font-size:150px" data-count="1">+2,7 millones</div><div style="font-size:34px;font-weight:600;margin-top:8px">de fieles se estimaron en 2024.</div></div>
<div class="card" style="left:64px;right:64px;top:930px;padding:24px 30px" data-in="1.4"><div style="font-size:30px;line-height:1.25"><b style="color:var(--o)">Acuerda un punto de encuentro</b> con tu familia (por ejemplo, una de las 5 paradas) y deja a los niños con pulsera y teléfono.</div></div>
{src("Fuente: ACI Prensa (2024).","top:1170px")}'''
        tag='En familia'
    else:
        items=['Hidratación y protector solar','Calzado cómodo','Cédula y carnet del seguro','Número de emergencias guardado']
        body=f'''{photo("catedral_interior.jpg","50% 30%",1)}<div class="grain"></div>
<div class="blk" style="top:140px;max-width:none;right:64px"><h2>Llegamos<br>a la Catedral.</h2><div class="gsub" style="margin-top:10px">La ruta termina al atardecer. Para el camino:</div></div>
<div class="card" style="left:64px;right:64px;top:780px" data-in=".6">'''+''.join(f'<div class="ckrow"><span class="ckb" data-pop="{1+j*.3}">{CK}</span>{x}</div>' for j,x in enumerate(items))+'''<div style="font-size:28px;color:var(--o);font-weight:800;margin-top:20px">Caminamos contigo este 14 de enero.</div></div>'''
        tag='Para el camino'
    return f'''{body}{head(i,n,tag)}{rbar(i)}'''
page('G2_guia_del_peregrino',G2CSS,[g2(i,s) for i,s in enumerate(G2)])

# ============ G3 · EL INVITADO SILENCIOSO (latido que cruza y se estabiliza)
def ecg():
    y=1200; pts=[]; x=-20
    import random; random.seed(4)
    while x<4340:
        seg=int(x//1080)
        if seg<3:
            amp=random.choice([60,120,180,90]); w=random.choice([140,190,240])
        else:
            amp=110; w=200
        pts+= [f'L{x+w*0.35:.0f},{y}',f'L{x+w*0.45:.0f},{y-amp}',f'L{x+w*0.55:.0f},{y+amp*0.5}',f'L{x+w*0.62:.0f},{y}',f'L{x+w:.0f},{y}']
        x+=w
    return f'M-20,{y} '+' '.join(pts)
ED=ecg()
def ethread(i,col='#F4F0EA'):
    return f'''<svg class="thread" viewBox="{i*1080} 0 1080 1440" style="z-index:3"><defs><clipPath id="e{i}"><rect class="clipr" x="0" y="0" width="0" height="1440"/></clipPath></defs>
<path d="{ED}" fill="none" stroke="{col}" stroke-opacity=".25" stroke-width="4"/>
<g clip-path="url(#e{i})"><path class="tpath" d="{ED}" fill="none" stroke="{col}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/></g><circle class="head" r="14" fill="#EC6C2D" stroke="{col}" stroke-width="6"/></svg>'''
PERSON='<svg viewBox="0 0 60 100" width="96" height="160"><circle cx="30" cy="20" r="16" fill="{c}"/><path d="M8 100 V56 C8 44 18 38 30 38 C42 38 52 44 52 56 V100 Z" fill="{c}"/></svg>'
G3CSS='''.G3 .qm{position:absolute;left:50%;top:520px;margin-left:-230px;width:460px;height:520px;z-index:4}
.G3 .ppl{position:absolute;left:64px;top:860px;display:flex;gap:30px;z-index:4}
.G3 .panel{position:absolute;left:64px;right:64px;top:480px;height:440px;border-radius:30px;overflow:hidden;border:10px solid var(--bg);z-index:4}
'''
G3=[dict(ph='bq6.jpg',tag='Salud',t='Hay un invitado<br>que vive en<br><span class="hl">millones de casas…</span>',sub='…y casi nadie lo nota.'),
    dict(ph='bq5.jpg',tag='Tiene nombre',t='Se llama<br><span class="hl">hipertensión.</span>',s='Fuente: OMS, nota descriptiva «Hipertensión» (2025).'),
    dict(ph='bq4.jpg',tag='El giro',t='Lo más<br>peligroso:',s='Fuente: OMS, informe mundial sobre hipertensión (sept. 2025).'),
    dict(ph=None,tag='Enero, mes del chequeo',t='Mídete la tensión<br><span class="hl">este mes.</span>',sub='Una póliza de salud suele respaldarte en consultas y emergencias: revisa qué incluye la tuya.',s='Recomendación Lozada Colmenares & Asociados.')]
def g3(i,s):
    w=''
    if i==0:
        w='<svg class="qm" viewBox="0 0 460 520" data-pop=".8"><circle cx="230" cy="230" r="200" fill="none" stroke="#F4F0EA" stroke-width="12" stroke-dasharray="4 24" stroke-linecap="round"/><text x="230" y="320" text-anchor="middle" font-family="Jost" font-weight="900" font-size="280" fill="#F4F0EA">?</text></svg>'
    elif i==1:
        w='<div class="abs" style="left:58px;top:520px;z-index:4"><div class="big" style="font-size:210px" data-count=".7">1.400</div><div style="font-size:64px;font-weight:900;margin-top:-6px" data-in="1">millones de adultos</div><div style="font-size:36px;font-weight:500;margin-top:8px" data-in="1.2">la tienen en el mundo.</div></div>'
    elif i==2:
        ppl=''.join(f'<div data-pop="{1.4+k*.2}">{PERSON.format(c="#F4F0EA" if k==0 else "rgba(244,240,234,.35)")}</div>' for k in range(4))
        w=f'''<div class="abs" style="left:58px;top:400px;z-index:4"><div class="big" style="font-size:220px" data-count=".6">44%</div><div style="font-size:40px;font-weight:700;margin-top:4px">no sabe que la tiene.</div></div>
<div class="ppl">{ppl}<div style="font-size:40px;font-weight:700;line-height:1.15;align-self:center;margin-left:14px" data-in="2">Y solo <span class="hl">1 de cada 4</span><br>la tiene controlada.</div></div>'''
    else:
        w=f'<div class="panel" data-pop=".4">{photo("R_2.jpg","50% 30%",1,"../img_modelos/")}</div>'
    bg=duo(s['ph'],'50% 50%',.45,1 if i%2==0 else -1) if s['ph'] else ''
    txt=T(i,s['t'],s.get('sub',''))
    if i==3: txt=T(i,s['t'],'')+f'<div class="gsub abs" style="left:64px;right:64px;top:950px;font-size:31px;z-index:4" data-in=".8">{s["sub"]}</div>'
    return f'''{bg}<div class="grain"></div>{head(i,4,s["tag"])}{txt}{w}{ethread(i)}
{src(s["s"],"top:1300px") if "s" in s else ""}{foot()}'''
page('G3_el_invitado_silencioso',G3CSS,[g3(i,s) for i,s in enumerate(G3)])

# ============ G4 · CIUDAD CREPUSCULAR (el sol baja de slide en slide hasta la noche)
G4CSS='''.G4 .ph4{position:absolute;inset:0;overflow:hidden}
.G4 .tint{position:absolute;inset:0;mix-blend-mode:multiply}
.G4 .sun{position:absolute;left:0;top:0;width:1080px;height:1440px;z-index:2;pointer-events:none}
.G4 .lights i{position:absolute;width:12px;height:12px;border-radius:50%;background:#FFE3B0;box-shadow:0 0 18px 6px rgba(255,200,120,.7);z-index:3}
.G4 .tips{display:flex;gap:18px;flex-wrap:wrap;margin-top:24px}
.G4 .tips span{background:var(--bg);color:var(--o);font-weight:800;font-size:30px;border-radius:40px;padding:8px 24px 10px}
'''
SUN=[(860,330,'#F4F0EA',1),(840,560,'#F4F0EA',1),(900,1010,'#F4F0EA',1),(910,500,'#F4F0EA',0)]
G4=[dict(ph='bq2.jpg',f='sepia(.35) saturate(1.5) brightness(1.05)',tint=('#F7B27A',.55),tag='Barquisimeto',t='Nos dicen<br>la Ciudad<br><span class="hl">Crepuscular.</span>',sub='Por nuestros atardeceres.',s='Fuente: Wikipedia, «Barquisimeto».'),
    dict(ph='bq1.jpg',f='sepia(.4) saturate(1.4) brightness(.9)',tint=('#EC6C2D',.6),tag='Cae la tarde',t='Cuando cae la tarde,<br>también <span class="hl">cambia la vía.</span>',s='Fuente: Observatorio de Seguridad Vial (OSV) y Paz Activa, vía El Diario (feb. 2025).',
         w='<div class="abs" style="left:58px;top:560px;z-index:4"><div class="big" style="font-size:200px" data-count=".7">332</div><div style="font-size:36px;font-weight:600;max-width:640px;line-height:1.2">accidentes de tránsito en Venezuela en enero de 2025: <b>127 fallecidos.</b> La mitad iba en moto.</div></div>'),
    dict(ph='bq3.jpg',f='saturate(.9) brightness(.62) hue-rotate(-12deg)',tint=('#B4532A',.55),tag='Atención',t='Noches y madrugadas<br>de fin de semana:',sub='los momentos de más riesgo en la vía, según el OSV.',s='Fuente: OSV, informe de diciembre de 2025.',
         w='<div class="abs" style="left:64px;right:64px;top:720px;z-index:4"><div class="tips"><span data-pop="1">Luces encendidas</span><span data-pop="1.3">Casco siempre</span><span data-pop="1.6">Cero alcohol</span><span data-pop="1.9">Celular guardado</span></div></div>'),
    dict(ph='bq5.jpg',f='saturate(.8) brightness(.45)',tint=('#7A3A1E',.55),tag='Llega la noche',t='Disfruta el atardecer.<br><span class="hl">Llega con un plan.</span>',sub='Tus papeles al día y tu póliza de auto vigente. ¿Dudas? Te orientamos.',s='Recomendación Lozada Colmenares & Asociados.',night=True)]
def g4(i,s):
    x0,y0,_,_=SUN[i-1] if i>0 else SUN[0]; x1,y1,c,sun=SUN[i]
    if i==3: x0,y0=x1,y1+200
    body=('<circle cx="0" cy="0" r="110" fill="#F4F0EA" opacity=".18"/><circle cx="0" cy="0" r="72" fill="#F4F0EA"/>' if sun else
          '<circle cx="0" cy="0" r="62" fill="#F4F0EA"/><circle cx="26" cy="-16" r="56" fill="#9A4A24"/>')
    sunsvg=f'<svg class="sun" viewBox="0 0 1080 1440"><g data-move="{x0},{y0},{x1},{y1},.2">{body}</g></svg>'
    lights=''
    if s.get('night'):
        import random; random.seed(7)
        lights='<div class="lights">'+''.join(f'<i data-tw="1" style="left:{random.randint(40,1040)}px;top:{random.randint(760,1250)}px"></i>' for _ in range(26))+'</div>'
    return f'''<div class="ph4">{photo(s["ph"],"50% 60%",1 if i%2==0 else -1,"img/bq/",f"filter:{s['f']}")}<div class="tint" style="background:{s['tint'][0]};opacity:{s['tint'][1]}"></div></div>{sunsvg}{lights}<div class="grain"></div>
{head(i,4,s["tag"])}{T(i,s["t"],s.get("sub",""))}{s.get("w","")}{src(s["s"],"top:1300px")}{foot()}'''
page('G4_ciudad_crepuscular',G4CSS,[g4(i,s) for i,s in enumerate(G4)])
print('ok')
