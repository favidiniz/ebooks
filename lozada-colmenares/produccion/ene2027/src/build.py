# Genera los HTML de los carruseles de enero 2027 (modelos). Uso: python3 build.py
import math, html
PH=500
FACE={'P1_1':.40,'P1_2':.45,'P1_3':.43,'P1_4':.42,'P2_1':.42,'P2_2':.42,'P2_3':.42,'P2_4':.52,'P3_1':.48,'P3_2':.50,'P3_3':.40,'P3_4':.40,'P4_1':.45,'P4_2':.42,'P4_3':.45,'P4_4':.38}
def pos(s,i):
    f=FACE[s['img'][:4]]; area=1336-s.get('ph',PH); target=area*0.42 if i==0 else 200
    return round(max(0,min(100,(f*1440-target)/(1440-area)*100)))
LOGO='img/LCA_logo_blanco.svg'; RIF='RIF J-30215603-3'
def thread_svg(i):
    pts=[]
    for x in range(0,4321,20): pts.append(f"{x},1336")
    d="M"+" L".join(pts)
    return f'''<svg class="thread" viewBox="{i*1080} 0 1080 1440"><defs><clipPath id="c{i}"><rect class="clipr" x="0" y="0" width="0" height="1440"/></clipPath></defs>
<path d="{d}" fill="none" stroke="#F4F0EA" stroke-opacity=".35" stroke-width="4" stroke-dasharray="2 14" stroke-linecap="round"/>
<g clip-path="url(#c{i})"><path class="tpath" d="{d}" fill="none" stroke="#F4F0EA" stroke-width="6" stroke-linecap="round"/></g>
<circle class="head" r="14" fill="#F4F0EA" stroke="#EC6C2D" stroke-width="5"/></svg>'''
def card(c):
    if not c: return ''
    h=f'<div class="card" data-in="{c.get("d",.9)}">'
    if 'big' in c: h+=f'<div class="big" data-count="{c.get("d",.9)+.2}">{c["big"]}</div>'
    if 'ul' in c: h+='<ul>'+''.join(f'<li>{x}</li>' for x in c['ul'])+'</ul>'
    if 'p' in c: h+=f'<p>{c["p"]}</p>'
    if 'src' in c: h+=f'<div class="src">{c["src"]}</div>'
    return h+'</div>'
def slide(cid,i,s,motif):
    cover='1' if i==0 else '0'
    title=f'<h1 data-in=".2">{s["t"]}</h1>' if i==0 else f'<h2 data-in=".25">{s["t"]}</h2>'
    return f'''<div class="slide" data-name="{cid}_{i+1}" data-i="{i}" data-cover="{cover}">
<div class="ph" style="top:{s.get("ph",PH)}px"><img class="bg" src="../img_modelos/{s["img"]}" data-z="{1 if i%2==0 else -1}" style="object-position:50% {pos(s,i)}%"></div><div class="grain"></div>
{thread_svg(i)}
<div class="top"><span class="tag" data-in=".05">{s["tag"]}</span>{title}<div class="sub" data-in=".45" style="max-width:{s.get("subw",600)}px">{s["sub"]}</div></div>
<div class="count">{i+1}/4</div>
{motif(i)}
{card(s.get("card"))}
<div class="band"><img src="{LOGO}"><span class="rif">{RIF}</span></div></div>'''
def page(cid,slides,motif,extra_css=''):
    body='\n'.join(slide(cid,i,s,motif) for i,s in enumerate(slides))
    open(f'{cid}.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"><style>{extra_css}</style></head><body>{body}</body></html>')

# ---------- P1 · La lista de la nevera (Carolina)
NOTE_CSS='''.note{position:absolute;top:120px;right:60px;width:320px;background:var(--bg);color:var(--ink);border-radius:8px;padding:26px 26px 22px;rotate:3deg;box-shadow:0 18px 30px rgba(60,30,10,.3)}
.note:before{content:"";position:absolute;top:-16px;left:50%;margin-left:-22px;width:44px;height:44px;border-radius:50%;background:var(--o);border:6px solid var(--bg);box-shadow:0 4px 8px rgba(0,0,0,.2)}
.note b{display:block;font-size:20px;letter-spacing:.14em;color:var(--o);margin:14px 0 10px}
.note .it{position:relative;font-size:31px;font-weight:700;line-height:1.45;padding-left:40px}
.note .it:before{content:"";position:absolute;left:0;top:12px;width:24px;height:24px;border:3px solid var(--ink);border-radius:5px}
.note .it .strike{left:34px}'''
def p1motif(i):
    items=['Ahorrar','Cuidarme','Estar tranquila']; h='<div class="note" data-float="6"><b>MI LISTA 2027</b>'
    for k,it in enumerate(items):
        st='' if k>=i else (f'<span class="strike" data-strike="{1.1 if k==i-1 else 0}" data-anim="1"></span>' if k==i-1 else '<span class="strike" data-strike="0"></span>')
        h+=f'<div class="it">{it}{st}</div>'
    return h+'</div>'
P1=[dict(img='P1_1.jpg',tag='Propósitos 2027',t='La lista de<br>la nevera',sub='Tres propósitos para 2027. Esta vez, con plan. <b>Desliza →</b>',pos='50% 40%'),
    dict(img='P1_2.jpg',tag='Propósito 1',t='Ahorrar…<br>en automático.',sub='El día que cobras, aparta una parte antes de gastar.',
         card=dict(big='361%',p='de inflación estimada al cierre de 2026: el dinero quieto pierde valor.',src='Fuente: Summa Consulting & Strategy, proyección 2026 (vía Bitácora Económica).')),
    dict(img='P1_3.jpg',tag='Propósito 2',t='Cuidarme:<br>el chequeo va<br>en la agenda.',sub='Una cita en enero vale más que mil «después».',
         card=dict(big='44%',p='de los adultos con hipertensión no sabe que la tiene.',src='Fuente: OMS, informe mundial sobre hipertensión 2025.')),
    dict(img='P1_4.jpg',tag='Propósito 3',t='Estar tranquila:<br>póliza revisada.',sub='Saber qué cubre, hasta cuándo y a qué número llamar.',
         card=dict(ul=['Fecha de vencimiento anotada','Número de emergencias guardado','Beneficiarios al día'],p='<b>¿Dudas con tu póliza? Te orientamos.</b>',src='Recomendación Lozada Colmenares & Asociados.'))]
page('P1_lista_de_la_nevera',P1,p1motif,NOTE_CSS)

# ---------- P2 · El bolso del peregrino (Familia)
def p2motif(i):
    items=['Agua y protector','Rosario','Cédula y carnet']; h='<div class="note" data-float="6"><b>EN EL BOLSO</b>'
    for k,it in enumerate(items):
        if k<i: a=f' data-pop="{0.9 if k==i-1 else 0}"' if k==i-1 else ''
        h+=f'<div class="it2">' + (f'<span class="ck"{a if k<i else ""}>✓</span>' if k<i else '<span class="ck0"></span>') + f'<span style="opacity:{1 if k<i else .35}">{it}</span></div>'
    return h+'</div>'
P2CSS=NOTE_CSS+'''.it2{display:flex;gap:14px;align-items:center;font-size:27px;font-weight:700;line-height:1.5}
.ck,.ck0{display:inline-flex;width:34px;height:34px;border-radius:50%;flex:none;align-items:center;justify-content:center;font-size:22px}
.ck{background:var(--o);color:var(--bg)}.ck0{border:3px dashed var(--g)}'''
P2=[dict(img='P2_1.jpg',tag='Divina Pastora · Visita 169',t='El bolso<br>del peregrino',sub='Lo que llevamos el 14 de enero. <b>Desliza y arma el tuyo →</b>'),
    dict(img='P2_2.jpg',tag='Para el cuerpo',t='Agua, protector<br>solar y abanico.',sub='El sol de Barquisimeto no perdona.',
         card=dict(big='7,5 km',p='y cerca de 7 horas de camino, de Santa Rosa a la Catedral.',src='Fuente: El Diario, recorrido de la Divina Pastora.')),
    dict(img='P2_3.jpg',tag='Para el corazón',t='El rosario<br>y la estampita.',sub='Lo que llevamos para pedir y para agradecer.',
         card=dict(big='+2,7 millones',p='de fieles acompañaron a la Divina Pastora en 2024.',src='Fuente: ACI Prensa.')),
    dict(img='P2_4.jpg',tag='Lo que no puede faltar',t='Cédula, cargador<br>y carnet del seguro.',sub='Con tanta gente en la calle, mejor tenerlo a mano.',
         card=dict(ul=['Número de emergencias guardado','Punto de encuentro acordado','Niños con pulsera y teléfono'],p='<b>Caminamos contigo este 14 de enero.</b>',src='Recomendación Lozada Colmenares & Asociados.'))]
page('P2_bolso_del_peregrino',P2,p2motif,P2CSS)

# ---------- P3 · Un día de apagón en el negocio (Rafael)
HRS=[(7,'7:00 am'),(11,'11:00 am'),(16,'4:00 pm'),(19,'7:00 pm')]
def ang(h): return (h%12)*30 + (360 if h>=12 else 0)
def p3motif(i):
    a0=ang(HRS[i-1][0]) if i>0 else ang(7); a1=ang(HRS[i][0]); m0=(HRS[i-1][0] if i>0 else 7)*360; m1=HRS[i][0]*360
    ticks=''.join(f'<line x1="0" y1="-118" x2="0" y2="{-104 if k%3 else -96}" stroke="#45413E" stroke-width="{6 if k%3==0 else 3}" transform="rotate({k*30})"/>' for k in range(12))
    return f'''<div class="clock" data-float="5"><svg viewBox="-140 -140 280 280" width="250" height="250">
<circle r="134" fill="#F4F0EA" stroke="#45413E" stroke-width="6"/>{ticks}
<g data-rot="{m0},{m1},.5"><line x1="0" y1="14" x2="0" y2="-100" stroke="#45413E" stroke-width="7" stroke-linecap="round"/></g>
<g data-rot="{a0},{a1},.5"><line x1="0" y1="12" x2="0" y2="-66" stroke="#EC6C2D" stroke-width="12" stroke-linecap="round"/></g>
<circle r="10" fill="#EC6C2D"/></svg><div class="hr">{HRS[i][1]}</div></div>'''
P3CSS='''.clock{position:absolute;top:110px;right:66px;width:250px;text-align:center;filter:drop-shadow(0 16px 24px rgba(60,30,10,.3))}
.clock .hr{margin-top:8px;font-size:34px;font-weight:900;background:var(--bg);color:var(--o);border-radius:30px;display:inline-block;padding:2px 22px 6px}'''
P3=[dict(img='P3_1.jpg',tag='Historia de un martes',t='Un día de<br>apagón en<br>el negocio',sub='Lo hemos vivido todos. Así se termina tranquilo. <b>Desliza →</b>'),
    dict(img='P3_2.jpg',tag='Mediodía',t='Se fue<br>la luz.',sub='La caja, la nevera, los equipos… todo en pausa.',
         card=dict(big='6 a 8 horas',p='de cortes continuos se reportaron en algunas zonas del país en 2026.',src='Fuente: El Diario, agosto 2026.')),
    dict(img='P3_3.jpg',tag='La tarde',t='Volvió…<br>con un bajón.',sub='Ahí es cuando se dañan los equipos.',
         card=dict(ul=['Protector de voltaje en cada equipo','Inventario al día (con fotos)','Respaldo de la información del negocio'],src='Recomendación Lozada Colmenares & Asociados.')),
    dict(img='P3_4.jpg',tag='Al cierre',t='Cerró<br>tranquilo.',sub='Porque sabe qué hacer si mañana pasa algo.',
         card=dict(p='<b>¿Tu negocio está protegido ante daños e imprevistos?</b> Escríbenos y te orientamos.',src='Lozada Colmenares & Asociados · Corretaje de seguros.'))]
page('P3_apagon_en_el_negocio',P3,p3motif,P3CSS)

# ---------- P4 · Volver a la rutina (Valentina)
POST=['Hoy:<br>TODO.','Hoy:<br>respirar.','Hoy:<br>pedir ayuda.','Hoy:<br>me toca<br>a mí.']
def p4motif(i):
    prev=f'<div class="pt old" data-in="0" style="opacity:1">{POST[i-1]}</div>' if False else ''
    return f'<div class="postit" data-float="6"><div class="tape"></div><div class="pt" data-pop=".7">{POST[i]}</div></div>'
P4CSS='''.postit{position:absolute;top:118px;right:70px;width:270px;height:270px;background:#F7E7A6;color:var(--ink);rotate:-4deg;padding:34px 28px;box-shadow:0 18px 26px rgba(60,30,10,.32)}
.postit .tape{position:absolute;top:-18px;left:80px;width:110px;height:38px;background:rgba(236,108,45,.85);rotate:3deg}
.postit .pt{font-size:44px;font-weight:900;line-height:1.02;letter-spacing:-.02em}'''
P4=[dict(img='P4_1.jpg',tag='Semana 4 de enero',t='Volvió<br>la rutina',sub='Y con ella, la lista infinita. Hablemos de lo que no se ve. <b>Desliza →</b>'),
    dict(img='P4_2.jpg',tag='Lo que no se ve',t='A veces la mente<br>pesa más que<br>la agenda.',sub='Y eso también es salud.',
         card=dict(big='332 millones',p='de personas viven con depresión en el mundo.',src='Fuente: OMS, nota descriptiva «Depresión».')),
    dict(img='P4_3.jpg',tag='Pedir ayuda',t='Hablar con<br>alguien también<br>es cuidarse.',sub='Muchas pólizas de salud incluyen orientación médica o telemedicina: revisa la tuya.',
         card=dict(big='1 de cada 3',p='personas con depresión recibe la atención que necesita, en muchos países.',src='Fuente: OMS / OPS, septiembre 2025.')),
    dict(img='P4_4.jpg',tag='Tu turno',t='Hoy me<br>toca a mí.',sub='Muévete, descansa, conversa.',
         card=dict(p='Si sientes que pesa demasiado, <b>busca ayuda profesional.</b> Cuidarte también es parte del plan 2027.',src='Recomendación Lozada Colmenares & Asociados.'))]
page('P4_volver_a_la_rutina',P4,p4motif,P4CSS)
print('ok')
