# Story sets (1080x1920) y flyers (1080x1440) enero 2027. Uso: python3 build_s.py
from build_g import GCSS, CK, SHIELD, photo, duo, RIF
def page(cid,css,slides,story=True):
    k=' story ST' if story else ' FL'
    body=''.join(f'<div class="slide {cid[:2]} G{k}" data-name="{cid}_{i+1}" data-i="{i}" data-cover="0">{h}</div>\n' for i,h in enumerate(slides))
    open(f'{cid}.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"><style>{GCSS}{SCSS}{css}</style></head><body>{body}</body></html>')
def ft(color=False): return f'<div class="sfoot"><img src="img/LCA_logo_{"color" if color else "blanco"}.svg"><span>{RIF}</span></div>'
def tag(t,inv=False): return f'<span class="stag{" inv" if inv else ""}" data-in=".05">{t}</span>'
def src(t,top,ink=False): return f'<div class="ssrc" data-in=".9" style="top:{top}px;{"color:#8E8882;text-shadow:none" if ink else ""}">{t}</div>'
def slot(top,label,ink=False):
    return ''  # espacio libre para el sticker de Instagram (no se dibuja)
    c='#45413E' if ink else '#F4F0EA'
    return f'<div class="slot" style="top:{top}px;border-color:{c};color:{c}" data-in=".8"><span>{label}</span></div>'
SCSS='''.ST{height:1920px}
.ST .stag{position:absolute;top:250px;left:72px;border:3px solid var(--bg);border-radius:40px;padding:6px 24px 8px;font-size:27px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;z-index:5;color:var(--bg)}
.ST .stag.inv{border-color:var(--o);color:var(--o)}
.ST .sfoot,.FL .sfoot{position:absolute;left:72px;right:72px;bottom:70px;display:flex;justify-content:space-between;align-items:center;z-index:6}
.FL .sfoot{bottom:30px}
.ST .sfoot img,.FL .sfoot img{height:62px}.ST .sfoot span,.FL .sfoot span{font-size:23px;font-weight:500}
.ST .ssrc,.FL .ssrc{position:absolute;left:72px;right:72px;font-size:21px;line-height:1.25;z-index:5;text-shadow:0 1px 6px rgba(80,30,10,.5)}
.ST h1,.FL h1{font-size:104px;line-height:1.12;font-weight:900;letter-spacing:-.03em}
.ST h2{font-size:80px;line-height:1.14;font-weight:900;letter-spacing:-.025em}
.ST .sx{position:absolute;left:72px;right:72px;z-index:4}
.ST .sb{font-size:40px;line-height:1.24;font-weight:500;margin-top:22px}
.slot{position:absolute;left:150px;right:150px;height:250px;border:4px dashed;border-radius:34px;display:flex;align-items:flex-start;justify-content:center;z-index:4}
.slot span{margin-top:-24px;background:inherit;padding:0 18px;font-size:26px;font-weight:800;letter-spacing:.1em;text-transform:uppercase}
.bgb{background:var(--bg);color:var(--ink)}
.ink{color:var(--ink)}.oo{color:var(--o)}
.arch{position:absolute;background:var(--bg);padding:18px;border-radius:400px 400px 22px 22px;box-shadow:0 26px 40px rgba(60,30,10,.28);z-index:3}
.arch .in{position:relative;width:100%;height:100%;overflow:hidden;border-radius:382px 382px 8px 8px;border:5px solid var(--o)}
'''
# ---------- S1 · Cuenta regresiva Divina Pastora (velas)
FLAME='<svg viewBox="0 0 40 60" width="44" height="66"><path d="M20 2 C30 18 36 28 36 40 C36 52 28 58 20 58 C12 58 4 52 4 40 C4 28 12 18 20 2Z" fill="#EC6C2D"/><path d="M20 26 C25 34 28 39 28 45 C28 51 24 54 20 54 C16 54 12 51 12 45 C12 39 15 34 20 26Z" fill="#FFD9A8"/></svg>'
def candles(lit,new):
    h=''
    for k in range(5):
        on=k<lit
        fl=f'<div class="fl" data-flame="{.6 if k==new else 0}" style="{"" if on else "visibility:hidden"}">{FLAME}</div>'
        h+=f'<div class="cd">{fl}<div class="wk"></div><div class="wax" style="background:{"#fff" if on else "#E4DDD3"}"></div></div>'
    return f'<div class="cds">{h}</div>'
S1CSS='''.S1{background:var(--bg);color:var(--ink)}
.S1 .cds{position:absolute;left:0;right:0;top:1400px;display:flex;justify-content:center;gap:56px;z-index:4}
.S1 .cd{position:relative;width:70px;height:250px}
.S1 .fl{position:absolute;left:13px;top:0;transform-origin:50% 90%}
.S1 .wk{position:absolute;left:33px;top:62px;width:4px;height:16px;background:var(--ink)}
.S1 .wax{position:absolute;left:0;bottom:0;width:70px;height:172px;border-radius:12px 12px 6px 6px;box-shadow:inset -10px 0 0 rgba(0,0,0,.05),0 10px 20px rgba(60,30,10,.12)}
.S1 .n{font-size:200px;font-weight:900;color:var(--o);line-height:.85;letter-spacing:-.05em}
.S1 .k{font-size:52px;font-weight:900;line-height:1.05}
'''
S1D=[(9,5,'virgen_flores_vertical.jpg','50% 18%','Faltan 5 días para la <span class="oo">visita 169.</span>'),
     (10,4,'procesion_cielo_azul.jpg','50% 50%','¿Ya acordaron su <span class="oo">punto de encuentro?</span>'),
     (11,3,'santarosa_arco_tarde.jpg','50% 50%','El 13 hay <span class="oo">vigilia en Santa Rosa.</span>'),
     (12,2,'virgen_dorado.jpg','50% 30%','Hoy: <span class="oo">Misa del Cultor Larense</span> y serenata.'),
     (13,1,'santarosa_arco_atardecer.jpg','50% 50%','Mañana <span class="oo">caminamos juntos.</span>')]
def s1(i,d):
    day,left,f,pos,line=d; lit=5-left+1
    n=f'<div class="n" data-pop=".3">{left}</div>' if left>1 else '<div class="n" data-pop=".3" style="font-size:150px">¡Mañana!</div>'
    lab='' if left==1 else f'<div class="k">{"días" if left>1 else ""}</div>'
    return f'''{tag(f"{day} de enero · Divina Pastora",True)}
<div class="arch" style="left:150px;right:150px;top:340px;height:760px" data-pop=".1"><div class="in">{photo(f,pos,1)}</div></div>
<div class="sx" style="top:1130px;display:flex;align-items:flex-end;gap:24px">{n}{lab}</div>
<div class="sx" style="top:1320px;font-size:42px;font-weight:700;line-height:1.2;top:1300px" data-in=".6">{line}</div>
{candles(lit,lit-1)}
{src("Cronograma: Arquidiócesis de Barquisimeto, visita 169.",1690,True)}{ft(True)}'''
page('S1_cuenta_regresiva_divina_pastora',S1CSS,[s1(i,d) for i,d in enumerate(S1D)])

# ---------- S2 · Quitter's Day (batería que se recarga)
S2CSS='''.S2 .vb{position:absolute;left:50%;margin-left:-150px;top:860px;width:300px;height:520px;border:12px solid var(--bg);border-radius:40px;padding:14px;z-index:4;display:flex;align-items:flex-end}
.S2 .vb:before{content:"";position:absolute;top:-40px;left:90px;width:96px;height:26px;background:var(--bg);border-radius:12px 12px 0 0}
.S2 .vf{width:100%;background:var(--bg);border-radius:20px}
.S2 .vp{position:absolute;left:0;right:0;top:1410px;text-align:center;font-size:70px;font-weight:900;z-index:4}
.S2 .bolt{position:absolute;left:50%;margin-left:-55px;top:1020px;z-index:5}
'''
S2D=[(10,20,'Hoy, 12 de enero,','es el día en que más gente <b>abandona sus propósitos.</b>','Fuente: Strava y Runna, «Quitter\'s Day» 2027.',None),
     (20,45,'¿Sigues con<br>el tuyo?','','',('Encuesta aquí',1500)),
     (45,75,'Un truco que funciona:','quienes se ponen <b>una meta concreta</b> son <b>15% más propensos</b> a seguir.','Fuente: Strava.',None),
     (75,100,'Recárgate con algo fácil:','revisa hoy cuándo vence tu póliza. Se hace una vez y te cuida todo el año.','Recomendación Lozada Colmenares & Asociados.',None)]
def s2(i,d):
    a,b,t,sb,s,sl=d
    bolt='<svg class="bolt" viewBox="0 0 110 180" width="110" height="180" data-pop="1.6"><path d="M66 4 L10 104 H52 L40 176 L100 70 H58 Z" fill="#EC6C2D"/></svg>' if b==100 else ''
    vb=f'<div class="vb"><div class="vf" data-lvl="{a},{b},.6" style="height:{b}%"></div></div><div class="vp lvl">{b}%</div>{bolt}' if True else ''
    return f'''{duo("bq1.jpg","50% 50%",.35,1)}<div class="grain"></div>{tag("Quitter's Day")}
<div class="sx" style="top:350px"><h2 data-in=".2">{t}</h2><div class="sb" data-in=".5">{sb}</div></div>{vb}
{slot(520,sl[0]) if sl else ""}{src(s,1700) if s else ""}{ft()}'''
page('S2_quitters_day',S2CSS,[s2(i,d) for i,d in enumerate(S2D)])
# en la 2 la batería queda debajo de la encuesta
# ---------- S3 · Tu petición camina con nosotros (libreta)
S3CSS='''.S3{background:var(--bg);color:var(--ink)}
.S3 .nb{position:absolute;left:110px;right:110px;top:820px;height:780px;background:#fff;border-radius:10px 26px 26px 10px;box-shadow:0 26px 40px rgba(60,30,10,.2);z-index:3;
 background-image:repeating-linear-gradient(#fff 0 78px,#D9D2C7 78px 80px);background-position:0 40px;border-left:26px solid var(--o)}
.S3 .ln{position:absolute;left:150px;font-size:40px;font-weight:600;color:var(--ink);z-index:4}
.S3 .ln:before{content:"♡ ";color:var(--o)}
'''
def s3(i):
    if i==0:
        return f'''{tag("12 y 13 de enero",True)}<div class="print" style="left:140px;right:140px;top:360px;height:620px;rotate:-3deg" data-pop=".2"><div class="in">{photo("virgen_flores_horizontal.jpg","50% 30%",1)}</div><i>Divina Pastora</i></div>
<div class="sx" style="top:1060px"><h2 data-in=".4">Tu petición<br><span class="oo">camina con nosotros.</span></h2><div class="sb" data-in=".7">El 14 llevamos en nuestra libreta lo que nos cuentes.</div></div>{ft(True)}'''
    if i==1:
        return f'''{tag("Cuéntanos",True)}<div class="sx" style="top:360px"><h2 data-in=".2">¿Qué le pides<br>o agradeces a la<br><span class="oo">Divina Pastora?</span></h2></div>
<div class="nb"></div>{slot(980,"Caja de preguntas aquí",True)}{ft(True)}'''
    L=['Salud para mi familia','Gracias por un año más','Que lleguemos todos bien','Trabajo y tranquilidad','Por los que están lejos']
    lines=''.join(f'<div class="ln" style="top:{900+k*80}px" data-in="{.6+k*.5}">{x}</div>' for k,x in enumerate(L))
    return f'''{tag("Así se llena la libreta",True)}<div class="sx" style="top:360px"><h2 data-in=".2">Gracias por<br><span class="oo">confiarnos tu petición.</span></h2><div class="sb" data-in=".4">Nos vemos el 14 en el camino.</div></div>
<div class="nb"></div>{lines}{src("Ejemplos ilustrativos.",1640,True)}{ft(True)}'''
page('S3_tu_peticion_camina_con_nosotros',S3CSS,[s3(i) for i in range(3)])

# ---------- S4 · Depresión: pronóstico del tiempo interior
CLOUD='<path d="M120 300 C60 300 30 260 40 215 C50 175 90 160 120 168 C130 110 185 80 240 95 C285 105 310 140 315 170 C360 160 400 190 400 235 C400 275 370 300 330 300 Z" fill="{c}"/>'
UMB='<g data-pop="{d}" style="transform-origin:220px 200px;transform-box:view-box"><path d="M60 170 C70 80 150 30 220 30 C290 30 370 80 380 170 C350 150 320 150 290 170 C260 150 240 150 220 170 C200 150 180 150 150 170 C120 150 90 150 60 170Z" fill="#EC6C2D"/><path d="M220 30 V300 C220 330 190 330 186 306" fill="none" stroke="#45413E" stroke-width="10" stroke-linecap="round"/></g>'
S4CSS='''.S4{background:var(--bg);color:var(--ink)}
.S4 .wx{position:absolute;left:72px;right:72px;top:360px;background:#fff;border-radius:34px;padding:40px 44px;box-shadow:0 20px 40px rgba(60,30,10,.15);z-index:4}
.S4 .wx b{font-size:28px;letter-spacing:.12em;color:var(--o)}
.S4 .wx .d{font-size:84px;font-weight:900;line-height:1.05;margin-top:10px}
.S4 .sig{font-size:40px;font-weight:700;line-height:1.3;margin-top:18px;display:flex;gap:18px;align-items:center}
.S4 .sig i{width:22px;height:22px;border-radius:50%;background:var(--o);flex:none}
.S4.o{background:var(--o);color:var(--bg)}
'''
def wx(day,txt,c,rain=False,umb=None):
    r=''
    if rain: r=''.join(f'<line x1="{x}" y1="320" x2="{x-14}" y2="370" stroke="#ADADAD" stroke-width="7" stroke-linecap="round"/>' for x in (120,190,260,330))
    u=UMB.format(d=umb) if umb is not None else ''
    return f'''<div class="wx" data-in=".2"><b>PRONÓSTICO DEL TIEMPO INTERIOR · {day}</b><div class="d">{txt}</div></div>
<svg class="abs" viewBox="0 0 440 400" style="left:320px;top:720px;width:440px;height:400px;z-index:4" data-float="8">{"" if umb is None else u}<g transform="translate(0,{60 if umb is not None else 0})">{CLOUD.format(c=c)}{r}</g></svg>'''
def s4(i):
    if i==0:
        return f'''{tag("Tiempo interior",True)}{wx("HOY","Nublado.","#ADADAD",True)}
<div class="sx" style="top:1200px"><h2 data-in=".6" style="font-size:66px">A veces el clima de adentro<br>no se ve <span class="oo">desde afuera.</span></h2><div class="sb" data-in=".9">Esta semana fue el Día Mundial de Lucha contra la Depresión (13 de enero).</div></div>{ft(True)}'''
    if i==1:
        return f'''{tag("Un dato",True)}<div class="sx" style="top:420px"><div class="big oo" style="font-size:230px" data-count=".4">332</div><div style="font-size:74px;font-weight:900;line-height:1.05">millones de personas</div><div class="sb">viven con depresión en el mundo. No es debilidad: es una condición de salud.</div></div>
<svg class="abs" viewBox="0 0 440 400" style="left:320px;top:1150px;width:440px;height:400px" data-float="8">{CLOUD.format(c="#ADADAD")}</svg>{src("Fuente: OMS, nota descriptiva «Depresión».",1640,True)}{ft(True)}'''
    if i==2:
        S=['Tristeza que no se va','Perder el interés en todo','Cambios en el sueño o el apetito','Cansancio constante']
        sg=''.join(f'<div class="sig" data-in="{.6+k*.35}"><i></i>{x}</div>' for k,x in enumerate(S))
        return f'''{tag("Señales",True)}<div class="sx" style="top:360px"><h2 data-in=".2">Si dura más de<br><span class="oo">dos semanas:</span></h2><div style="margin-top:30px">{sg}</div></div>
<div class="sx" style="top:1260px;font-size:40px;font-weight:700" data-in="2.2">…conversa con un profesional de la salud.</div>{src("Fuente: OMS, nota descriptiva «Depresión».",1640,True)}{ft(True)}'''
    return f'''{tag("Mañana",True)}{wx("MAÑANA","Claros.","#C9C4BD",False,.8)}
<div class="sx" style="top:1230px"><h2 data-in="1" style="font-size:72px">No tienes que<br><span class="oo">cargarlo solo.</span></h2><div class="sb" data-in="1.3">Habla con alguien de confianza o busca ayuda profesional.</div></div>{ft(True)}'''
page('S4_tiempo_interior',S4CSS,[s4(i) for i in range(4)])

# ---------- S5 · Quiz ¿Qué tan preparado empiezas 2027? (escudo que se completa)
S5CSS='''.S5 .sh{position:absolute;left:50%;margin-left:-200px;top:1080px;width:400px;height:464px;z-index:4}
.S5 .q{font-size:34px;font-weight:800;letter-spacing:.1em}
'''
def shield(n,new):
    segs=''
    for k in range(3):
        y=4+k*36
        on=k<n
        segs+=f'<rect x="0" y="{4+ (2-k)*36}" width="100" height="36" fill="{"#F4F0EA" if on else "none"}" {"data-pop=%s"%(.9) if k==new else ""} style="transform-origin:50px {22+(2-k)*36}px;transform-box:view-box"/>'
    return f'''<svg class="sh" viewBox="0 0 100 116"><defs><clipPath id="shc"><path d="M50 4 L92 20 V56 C92 84 72 104 50 112 C28 104 8 84 8 56 V20 Z"/></clipPath></defs>
<g clip-path="url(#shc)">{segs}</g><path d="M50 4 L92 20 V56 C92 84 72 104 50 112 C28 104 8 84 8 56 V20 Z" fill="none" stroke="#F4F0EA" stroke-width="5" stroke-linejoin="round"/>
{'<path d="M30 58 l14 14 l26 -28" fill="none" stroke="#EC6C2D" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" pathLength="1" data-draw="1.4" data-anim="1"/>' if n==3 else ''}</svg>'''
S5Q=['¿Sabes cuándo vence<br>tu póliza?','¿Tienes guardado el número de emergencias de tu seguro?','¿Tu familia tiene un<br>punto de encuentro?']
def s5(i):
    if i==0:
        return f'''{duo("bq2.jpg","50% 50%",.35,1)}<div class="grain"></div>{tag("Quiz 2027")}<div class="sx" style="top:360px"><h1 data-in=".2" style="font-size:96px">¿Qué tan<br>preparado<br><span class="hl">empiezas 2027?</span></h1><div class="sb" data-in=".5">Responde 3 preguntas y completa tu escudo.</div></div>{shield(0,-1)}{ft()}'''
    if i<4:
        return f'''{duo("bq2.jpg","50% 50%",.35,1)}<div class="grain"></div>{tag(f"Pregunta {i} de 3")}<div class="sx" style="top:360px"><h2 data-in=".2" style="font-size:72px">{S5Q[i-1]}</h2></div>
{slot(700,"Sticker de quiz aquí")}{shield(i,i-1)}{ft()}'''
    return f'''{duo("bq2.jpg","50% 50%",.35,1)}<div class="grain"></div>{tag("Resultado")}<div class="sx" style="top:360px"><h1 data-in=".2" style="font-size:96px">Escudo<br><span class="hl">completo.</span></h1><div class="sb" data-in=".5">¿Dudaste en alguna? Escríbenos y te orientamos.</div></div>{shield(3,-1)}{ft()}'''
page('S5_quiz_preparado_2027',S5CSS,[s5(i) for i in range(5)])

# ---------- S6 · Este o este barquisimetano (balanza)
S6CSS='''.S6{background:var(--bg);color:var(--ink)}
.S6 .scale{position:absolute;left:0;top:640px;width:1080px;height:1000px;z-index:3}
.S6 .pan{position:absolute;width:400px;text-align:center;z-index:4}
.S6 .pan .ph{width:400px;height:300px;border-radius:24px;overflow:hidden;position:relative;border:8px solid #fff;box-shadow:0 18px 30px rgba(60,30,10,.2)}
.S6 .pan .w{height:300px;border-radius:24px;background:var(--o);color:var(--bg);display:flex;align-items:center;justify-content:center;font-size:62px;font-weight:900}
.S6 .pan b{display:block;font-size:40px;font-weight:800;margin-top:14px}
'''
def balance(a,b,ang=0,d=.6):
    L=(a if isinstance(a,str) else '');R=(b if isinstance(b,str) else '')
    def pan(x,it):
        if isinstance(it,tuple): inner=f'<div class="ph">{photo(it[0],"50% 50%",1,"img/bq/")}</div><b>{it[1]}</b>'
        else: inner=f'<div class="w">{it}</div>'
        return f'<div class="pan" style="left:{x}px;top:240px">{inner}</div>'
    beam=f'''<svg class="scale" viewBox="0 0 1080 1000"><path d="M540 120 V820 M420 840 H660" stroke="#45413E" stroke-width="16" stroke-linecap="round"/><circle cx="540" cy="110" r="22" fill="#EC6C2D"/>
<g data-rot="0,{ang},{d}" style="transform-origin:540px 120px;transform-box:view-box"><path d="M140 120 H940" stroke="#45413E" stroke-width="14" stroke-linecap="round"/><path d="M200 120 L180 230 M200 120 L220 230 M880 120 L860 230 M880 120 L900 230" stroke="#ADADAD" stroke-width="5"/></g></svg>'''
    return beam+f'<div data-rot="0,{ang},{d}" style="position:absolute;left:0;top:640px;width:1080px;height:1000px;transform-origin:540px 120px;z-index:4">{pan(40,a)}{pan(640,b)}</div>'
S6D=[('¿Atardecer en el Obelisco o en la Flor de Venezuela?',('bq1.jpg','Obelisco'),('bq2.jpg','Flor de Venezuela')),
     ('¿Cachapa o arepa?','Cachapa','Arepa'),
     ('¿Teatro Juares o el Cuatro gigante?',('bq4.jpg','Teatro Juares'),('bq3.jpg','El Cuatro'))]
def s6(i):
    if i<3:
        t,a,b=S6D[i]
        return f'''{tag("Este o este",True)}<div class="sx" style="top:360px"><h2 data-in=".2" style="font-size:72px">{t}</h2></div>{balance(a,b,[-4,4,-3][i])}
<div class="sx" style="top:1560px;text-align:center;font-size:30px;font-weight:700;color:var(--o)" data-in="1">Vota con la encuesta 👆</div>{ft(True)}'''
    sh=SHIELD.format(w=220,h=255,f="#EC6C2D",s="#F4F0EA")
    return f'''{tag("Y al final",True)}<div class="sx" style="top:360px"><h2 data-in=".2" style="font-size:76px">Lo que sí<br>no se negocia:<br><span class="oo">estar cuidado.</span></h2></div>
{balance("Todo lo demás",'<span style="display:block">'+sh+'</span>',-14,.8)}{ft(True)}'''
page('S6_este_o_este_barquisimetano',S6CSS,[s6(i) for i in range(4)])

# ================= FLYERS (1080x1440)
FCSS='''.FL h1{font-size:96px}
.FL .fx{position:absolute;left:72px;right:72px;z-index:4}
.FL .fs{font-size:36px;line-height:1.24;font-weight:500;margin-top:18px}
.FL .ftag{position:absolute;top:60px;left:72px;border:3px solid currentColor;border-radius:40px;padding:5px 22px 7px;font-size:25px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;z-index:5}
'''
def gift(x,lab,d,col='#EC6C2D'):
    return f'''<div class="abs" style="left:{x}px;top:640px;width:260px;height:420px;z-index:4" data-pop="{d}">
<svg viewBox="0 0 260 330" width="260" height="330"><rect x="20" y="120" width="220" height="200" rx="10" fill="{col}"/><rect x="118" y="120" width="24" height="200" fill="#F4F0EA"/>
<g data-rot="0,-14,{d+1}" style="transform-origin:20px 100px;transform-box:view-box"><rect x="6" y="80" width="248" height="52" rx="10" fill="{col}" stroke="#F4F0EA" stroke-width="0"/><rect x="118" y="80" width="24" height="52" fill="#F4F0EA"/>
<path d="M130 80 C100 40 70 50 80 70 C88 84 116 82 130 80 C144 82 172 84 180 70 C190 50 160 40 130 80Z" fill="none" stroke="#45413E" stroke-width="10"/></g></svg>
<div style="text-align:center;font-size:38px;font-weight:900;color:var(--ink);margin-top:14px">{lab}</div></div>'''
def F1():
    return f'''<span class="ftag" style="color:var(--o)">6 de enero</span><div class="fx" style="top:150px;color:var(--ink)"><h1 data-in=".2">Feliz Día<br><span class="oo">de Reyes.</span></h1><div class="fs" data-in=".5">Los regalos que duran todo el año:</div></div>
{gift(70,"Salud",.6)}{gift(410,"Hogar",.9)}{gift(750,"Tranquilidad",1.2)}
<div class="fx" style="top:1150px;font-size:34px;font-weight:700;color:var(--o)" data-in="2">Que este 2027 te encuentre cuidado.</div>{ft(True)}'''
def F2():
    return f'''{duo("bq6.jpg","50% 50%",.3,1)}<div class="grain"></div><span class="ftag">13 de enero</span>
<svg class="abs" viewBox="0 0 440 400" style="left:300px;top:200px;width:480px;height:440px;z-index:4" data-float="8">{UMB.format(d=.6)}<g transform="translate(0,60)">{CLOUD.format(c="#F4F0EA")}</g></svg>
<div class="fx" style="top:760px"><h1 data-in=".9" style="font-size:92px">No tienes que<br><span class="hl">cargarlo solo.</span></h1><div class="fs" data-in="1.2">Día Mundial de Lucha contra la Depresión. Habla, pide ayuda, acompaña.</div></div>{ft()}'''
def F3():
    sh='M300 60 L520 140 V320 C520 470 420 570 300 610 C180 570 80 470 80 320 V140 Z'
    return f'''<span class="ftag" style="color:var(--o)">15 de enero</span>
<svg class="abs" viewBox="0 0 600 680" style="left:240px;top:130px;width:600px;height:680px;z-index:4"><path d="{sh}" fill="none" stroke="#EC6C2D" stroke-width="22" stroke-linejoin="round" stroke-linecap="round" pathLength="1" data-draw=".3" data-dur="2.6" data-anim="1"/>
<path d="M200 330 l70 70 l130 -140" fill="none" stroke="#45413E" stroke-width="22" stroke-linecap="round" stroke-linejoin="round" pathLength="1" data-draw="2.9" data-dur=".9" data-anim="1"/>
<g data-move="300,60,300,610,.3" style="transform-box:view-box"><g transform="rotate(-35) translate(-14,-170)"><rect x="0" y="0" width="28" height="140" rx="4" fill="#F4C27A"/><rect x="0" y="0" width="28" height="22" fill="#ADADAD"/><path d="M0 140 L14 172 L28 140Z" fill="#E9D3B5"/><path d="M9 160 L14 172 L19 160Z" fill="#45413E"/></g></g></svg>
<div class="fx" style="top:860px;color:var(--ink)"><h1 data-in=".4" style="font-size:84px">Feliz Día<br><span class="oo">del Maestro.</span></h1><div class="fs" data-in=".7">Gracias a quienes nos enseñaron a cuidarnos.</div></div>
{src("La fecha recuerda el 15 de enero de 1932, fundación de la Sociedad Venezolana de Maestros de Instrucción Primaria. Fuente: La Patilla.",1270,True)}{ft(True)}'''
def F4():
    return f'''{duo("bq4.jpg","50% 50%",.3,1)}<div class="grain"></div><span class="ftag">24 de enero</span>
<div class="abs" style="left:300px;top:400px;width:480px;height:480px;border-radius:50%;overflow:hidden;border:12px solid var(--bg);z-index:3">{photo("familia.jpg","50% 35%",1,"../../../modelos/retratos/")}</div>
<svg class="abs" viewBox="0 0 800 400" style="left:140px;top:130px;width:800px;height:400px;z-index:4" data-pop=".5"><path d="M400 30 L40 300 L80 340 L400 100 Z" fill="#F4F0EA"/><path d="M400 30 L760 300 L720 340 L400 100 Z" fill="#F4F0EA"/>
<path d="M400 30 V100" stroke="#45413E" stroke-width="10" stroke-linecap="round"/><path d="M340 110 L120 275 M360 145 L170 290 M460 110 L680 275 M440 145 L630 290" stroke="#ADADAD" stroke-width="7" stroke-linecap="round"/></svg>
<div class="fx" style="top:960px"><h1 data-in=".9" style="font-size:84px">Aprender también<br><span class="hl">es protegerse.</span></h1><div class="fs" data-in="1.2" style="font-size:32px">Día Internacional de la Educación.</div></div>{ft()}'''
for cid,f,bg in [('F1_dia_de_reyes',F1,'var(--bg)'),('F2_dia_lucha_contra_la_depresion',F2,'var(--o)'),('F3_dia_del_maestro',F3,'var(--bg)'),('F4_dia_internacional_de_la_educacion',F4,'var(--o)')]:
    h=f()
    if h.startswith('<div class="duo">'):
        k=h.index('<div class="grain"></div>')+len('<div class="grain"></div>'); bgl,h=h[:k],h[k:]
    else: bgl=''
    h=bgl+'<div class="fwrap">'+h+'</div>'
    page(cid,FCSS+'.FL{height:1920px}.FL .fwrap{position:absolute;left:0;right:0;top:240px;height:1440px}'+f'.{cid[:2]}{{background:{bg}}}'+('.%s .sfoot span{color:var(--ink)}'%cid[:2] if 'bg' in bg else ''),[h],story=False)
print('ok s')
