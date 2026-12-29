# Carruseles enero 2027 con modelos: 4 composiciones distintas. Uso: python3 build.py
RIF='RIF J-30215603-3'
def thread(i,y,color,w=6,dash=None,head=True,headfill='#F4F0EA'):
    d=f"M-20,{y} L4340,{y}"
    da=f' stroke-dasharray="{dash}"' if dash else ''
    h=f'<circle class="head" r="14" fill="{headfill}" stroke="{color}" stroke-width="5"/>' if head else ''
    return f'''<svg class="thread" viewBox="{i*1080} 0 1080 1440"><defs><clipPath id="c{i}"><rect class="clipr" x="0" y="0" width="0" height="1440"/></clipPath></defs>
<path d="{d}" fill="none" stroke="{color}" stroke-opacity=".3" stroke-width="3" stroke-dasharray="2 14" stroke-linecap="round"/>
<g clip-path="url(#c{i})"><path class="tpath" d="{d}" fill="none" stroke="{color}" stroke-width="{w}"{da} stroke-linecap="round"/></g>{h}</svg>'''
def page(cid,css,slides):
    body=''.join(f'<div class="slide {cid[:2]}" data-name="{cid}_{i+1}" data-i="{i}" data-cover="{1 if i==0 else 0}">{h}</div>\n' for i,h in enumerate(slides))
    open(f'{cid}.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"><style>{css}</style></head><body>{body}</body></html>')
def img(f,pos='50% 40%',z=1,cls='bg'): return f'<img class="{cls}" src="../img_modelos/{f}" data-z="{z}" style="object-position:{pos}">'
def tt(i,t): return f'<h1 data-in=".2">{t}</h1>' if i==0 else f'<h2 data-in=".25">{t}</h2>'

# ===================== P1 · LA LISTA DE LA NEVERA (fondo BEIGE, foto tipo impresión pegada con imán)
P1CSS='''.P1{background:var(--bg);color:var(--ink)}
.P1 .tagx{position:absolute;top:60px;left:64px;border:3px solid var(--o);color:var(--o);border-radius:40px;padding:5px 22px 7px;font-size:25px;font-weight:700;letter-spacing:.08em;text-transform:uppercase}
.P1 .cnt{position:absolute;top:66px;right:66px;font-size:26px;font-weight:700;letter-spacing:.1em;color:var(--o)}
.P1 .frame{position:absolute;left:64px;top:140px;width:720px;height:860px;background:#fff;padding:16px;rotate:-2.2deg;box-shadow:0 26px 40px rgba(70,50,30,.22);border-radius:6px}
.P1 .frame .in{position:relative;width:100%;height:100%;overflow:hidden;border-radius:2px}
.P1 .mag{position:absolute;top:-22px;left:330px;width:58px;height:58px;border-radius:50%;background:var(--o);box-shadow:0 6px 10px rgba(0,0,0,.25);z-index:2}
.P1 .note{position:absolute;right:56px;top:300px;width:330px;background:#fff;color:var(--ink);padding:34px 28px 26px;rotate:4deg;box-shadow:0 20px 34px rgba(70,50,30,.25);border-top:14px solid var(--o)}
.P1 .note b{display:block;font-size:21px;letter-spacing:.14em;color:var(--o);margin-bottom:12px}
.P1 .it{position:relative;font-size:34px;font-weight:700;line-height:1.55;padding-left:46px}
.P1 .it:before{content:"";position:absolute;left:0;top:14px;width:28px;height:28px;border:3px solid var(--ink);border-radius:6px}
.P1 .it .strike{left:40px;height:7px}
.P1 .stat{position:absolute;right:70px;top:760px;width:300px;height:300px;border-radius:50%;background:var(--o);color:var(--bg);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;rotate:-6deg;box-shadow:0 18px 30px rgba(120,50,10,.3)}
.P1 .stat .n{font-size:84px;font-weight:900;line-height:1;letter-spacing:-.03em}.P1 .stat .l{font-size:22px;line-height:1.2;font-weight:500;margin-top:8px;padding:0 34px}
.P1 .txt{position:absolute;left:64px;right:64px;top:1048px}
.P1 h1,.P1 h2{font-size:74px;line-height:.98;font-weight:900;letter-spacing:-.025em}.P1 h2{font-size:64px}
.P1 .sub{font-size:31px;line-height:1.25;margin-top:14px;max-width:900px}
.P1 .src{position:absolute;left:64px;bottom:118px;font-size:19px;color:#8E8882;max-width:640px}
.P1 .foot{position:absolute;left:64px;right:64px;bottom:28px;display:flex;justify-content:space-between;align-items:center}
.P1 .foot img{height:56px}.P1 .foot span{font-size:21px;font-weight:500;color:var(--ink)}
.o{color:var(--o)}
.P1 .post{position:absolute;right:76px;top:660px;width:290px;height:320px;background:#fff;padding:12px 12px 46px;rotate:5deg;box-shadow:0 18px 30px rgba(70,50,30,.25)}
.P1 .post .in{position:relative;width:100%;height:100%;overflow:hidden}.P1 .post i{position:absolute;left:0;right:0;bottom:10px;text-align:center;font-style:normal;font-size:20px;font-weight:700;color:var(--o)}
.P1 .post .mg{position:absolute;top:-16px;left:130px;width:40px;height:40px;border-radius:50%;background:var(--ink);opacity:.85;z-index:2}'''
P1=[dict(img='P1_1.jpg',pos='50% 30%',tag='Febrero · Repaso',t='La lista <span class="o">de la nevera</span>',sub='Enero pasó volando. ¿Cómo va la tuya? Repasémosla, esta vez con plan. <b>Desliza →</b>',post=('bq1.jpg','Barquisimeto, febrero')),
    dict(img='P1_2.jpg',pos='50% 35%',tag='Sigue en la lista',t='Ahorrar… <span class="o">en automático.</span>',sub='Si enero se fue en gastos, febrero es buen mes para empezar: el día que cobras, aparta una parte antes de gastar.',post=('bq2.jpg','Paso a paso'),src='Recomendación Lozada Colmenares & Asociados.'),
    dict(img='P1_3.jpg',pos='40% 35%',tag='Sigue en la lista',t='Cuidarme: <span class="o">el chequeo va en la agenda.</span>',sub='Si no la hiciste en enero, que sea en febrero. Una cita vale más que mil «después».',n='44%',l='de los adultos con hipertensión no sabe que la tiene',src='Fuente: OMS, informe mundial sobre hipertensión 2025.'),
    dict(img='P1_4.jpg',pos='35% 40%',tag='Tachado en febrero',t='Estar tranquila: <span class="o">póliza revisada.</span>',sub='Vencimiento anotado, número de emergencias guardado y beneficiarios al día. <b>¿Dudas? Te orientamos.</b>',post=('bq3.jpg','Mi ciudad, mi casa'),src='Recomendación Lozada Colmenares & Asociados.')]
def p1(i,s):
    items=['Ahorrar','Cuidarme','Estar tranquila']; note='<div class="note" data-float="6"><b>MI LISTA 2027</b>'
    for k,it in enumerate(items):
        st='' if k>=i else (f'<span class="strike" data-strike="1.0" data-anim="1"></span>' if k==i-1 else '<span class="strike" data-strike="0"></span>')
        note+=f'<div class="it">{it}{st}</div>'
    note+='</div>'
    stat=f'<div class="stat" data-pop=".9"><div class="n" data-count="1.1">{s["n"]}</div><div class="l">{s["l"]}</div></div>' if 'n' in s else ''
    if 'post' in s: stat=f'<div class="post" data-pop=".8"><div class="mg"></div><div class="in"><img class="bg" src="img/bq/{s["post"][0]}" style="object-position:50% 40%"></div><i>{s["post"][1]}</i></div>'
    return f'''<div class="frame"><div class="mag"></div><div class="in">{img(s["img"],s["pos"],1 if i%2==0 else -1)}</div></div>
{thread(i,1346,'#EC6C2D',6,None,True,'#F4F0EA')}
<span class="tagx" data-in=".05">{s["tag"]}</span><span class="cnt">{i+1}/4</span>{note}{stat}
<div class="txt">{tt(i,s["t"])}<div class="sub" data-in=".45">{s["sub"]}</div></div>
{f'<div class="src" data-in=".8">{s["src"]}</div>' if 'src' in s else ''}
<div class="foot"><img src="img/LCA_logo_color.svg"><span>{RIF}</span></div>'''
page('P1_lista_de_la_nevera',P1CSS,[p1(i,s) for i,s in enumerate(P1)])

# ===================== P2 · EL BOLSO DEL PEREGRINO (foto a sangre + textos en etiquetas naranja + etiqueta de equipaje)
P2CSS='''.P2{background:var(--o)}
.P2 .tagx{position:absolute;top:60px;left:60px;background:var(--bg);color:var(--o);border-radius:40px;padding:7px 22px 9px;font-size:25px;font-weight:800;letter-spacing:.08em;text-transform:uppercase}
.P2 .cnt{position:absolute;top:66px;right:66px;font-size:26px;font-weight:800;letter-spacing:.1em;color:var(--bg);background:var(--o);padding:4px 14px;border-radius:20px}
.P2 .ttl{position:absolute;left:60px;top:132px;max-width:760px;rotate:-2deg}
.P2 h1,.P2 h2{font-size:78px;line-height:1.18;font-weight:900;letter-spacing:-.02em;color:var(--bg)}.P2 h2{font-size:64px}
.P2 h1 span,.P2 h2 span{background:var(--o);padding:0 18px 6px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.P2 .sub{display:inline-block;margin-top:18px;background:var(--bg);color:var(--ink);font-size:29px;line-height:1.25;padding:10px 18px 12px;max-width:620px}
.P2 .ltag{position:absolute;right:50px;top:150px;width:330px;background:var(--bg);color:var(--ink);padding:56px 24px 24px;border-radius:10px 10px 10px 10px;rotate:7deg;transform-origin:50% 0;box-shadow:0 20px 30px rgba(0,0,0,.25);clip-path:polygon(22% 0,78% 0,100% 12%,100% 100%,0 100%,0 12%)}
.P2 .ltag:before{content:"";position:absolute;top:18px;left:50%;margin-left:-14px;width:28px;height:28px;border-radius:50%;background:var(--o)}
.P2 .ltag b{display:block;font-size:20px;letter-spacing:.14em;color:var(--o);margin-bottom:10px;text-align:center}
.P2 .it2{display:flex;gap:12px;align-items:center;font-size:27px;font-weight:700;line-height:1.55}
.P2 .ck,.P2 .ck0{display:inline-flex;width:34px;height:34px;border-radius:50%;flex:none;align-items:center;justify-content:center;font-size:21px}
.P2 .ck{background:var(--o);color:var(--bg)}.P2 .ck0{border:3px dashed var(--g)}
.P2 .stat{position:absolute;left:60px;bottom:140px;max-width:640px;background:var(--bg);color:var(--ink);padding:24px 30px 22px;border-left:16px solid var(--o)}
.P2 .stat .n{font-size:72px;font-weight:900;color:var(--o);line-height:1;letter-spacing:-.03em}.P2 .stat p{font-size:28px;line-height:1.25;margin-top:6px}.P2 .stat .s{font-size:18px;color:#8E8882;margin-top:10px}
.P2 .band{position:absolute;left:0;right:0;bottom:0;height:104px;background:var(--o);display:flex;justify-content:space-between;align-items:center;padding:0 60px}
.P2 .band img{height:58px}.P2 .band span{font-size:21px;font-weight:500;color:var(--bg)}'''
P2CSS+='''
.P2 .pol{position:absolute;background:#fff;padding:14px 14px 54px;box-shadow:0 22px 34px rgba(0,0,0,.35);z-index:3}
.P2 .pol .in{position:relative;width:100%;height:100%;overflow:hidden}
.P2 .pol i{position:absolute;left:0;right:0;bottom:12px;text-align:center;font-style:normal;font-size:22px;font-weight:700;color:var(--ink)}
.P2 .est{position:absolute;background:var(--bg);padding:18px;border-radius:260px 260px 18px 18px;box-shadow:0 26px 40px rgba(0,0,0,.35);z-index:2}
.P2 .est .in{position:relative;width:100%;height:100%;overflow:hidden;border-radius:244px 244px 6px 6px;border:4px solid var(--o)}
.P2 .est i{position:absolute;left:0;right:0;bottom:-58px;text-align:center;font-style:normal;font-size:24px;font-weight:800;letter-spacing:.12em;color:var(--bg);text-transform:uppercase}'''
P2=[dict(bg='multitud_calle.jpg',pos='50% 55%',tag='Divina Pastora · Visita 169',t='<span>El bolso</span><br><span>del peregrino</span>',sub='Lo que llevamos el 14 de enero. <b>Desliza y arma el tuyo →</b>',
         lt='left:60px;top:auto;bottom:150px;rotate:-6deg',pol=('P2_1.jpg','50% 60%','right:60px;bottom:140px;width:430px;height:540px;rotate:4deg','Nosotros, el 14')),
    dict(bg='procesion_urna_arboles.jpg',pos='88% 50%',tag='Para el cuerpo',t='<span>Agua, protector</span><br><span>solar y abanico.</span>',sub='El sol de Barquisimeto no perdona.',
         lt='left:60px;right:auto;top:520px;rotate:-5deg',n='7,5 km',p='y cerca de 7 horas de camino, de Santa Rosa a la Catedral.',s='Fuente: El Diario, recorrido de la Divina Pastora.',st='max-width:560px'),
    dict(bg=None,tag='Para el corazón',t='<span>El rosario</span><br><span>y la estampita.</span>',sub='Lo que llevamos para pedir y para agradecer.',
         lt='left:60px;right:auto;top:520px;rotate:-5deg',est=('virgen_flores_vertical.jpg','50% 20%','right:60px;top:340px;width:460px;height:660px;rotate:4deg','Divina Pastora'),
         n='+2,7 millones',p='de fieles acompañaron a la Divina Pastora en 2024.',s='Fuente: ACI Prensa.',st='max-width:560px'),
    dict(bg='procesion_obelisco_catedral.jpg',pos='12% 50%',tag='Lo que no puede faltar',t='<span>Cédula, cargador</span><br><span>y carnet del seguro.</span>',sub='Y el número de emergencias guardado, el punto de encuentro acordado y los niños con pulsera.',
         lt='right:50px;top:auto;bottom:640px;rotate:6deg',pol=('P2_4.jpg','50% 70%','left:60px;bottom:150px;width:380px;height:470px;rotate:-4deg','Punto de encuentro: ✓')),
    dict(bg='virgen_blanco_corona.jpg',pos='68% 30%',tag='14 de enero',t='<span>Caminamos</span><br><span>contigo.</span>',sub='Que la Divina Pastora nos acompañe en el camino. <b>Feliz visita 169, Barquisimeto.</b>',
         lt='right:50px;top:auto;bottom:150px;rotate:6deg',ttl='top:auto;bottom:150px',subw='max-width:560px')]
def p2(i,s):
    items=['Agua y protector','Rosario','Cédula y carnet']; tag=f'<div class="ltag" data-float="5" style="{s["lt"]}"><b>EN EL BOLSO</b>'
    for k,it in enumerate(items):
        a=' data-pop="0.9"' if k==i-1 else ''
        tag+='<div class="it2">'+(f'<span class="ck"{a}>✓</span>' if k<i else '<span class="ck0"></span>')+f'<span style="opacity:{1 if k<i else .4}">{it}</span></div>'
    tag+='</div>'
    stat=f'<div class="stat" data-in=".9" style="{s.get("st","")}"><div class="n" data-count="1.1">{s["n"]}</div><p>{s["p"]}</p><div class="s">{s["s"]}</div></div>' if 'n' in s else ''
    bg=f'<img class="bg" src="img/dp/{s["bg"]}" data-z="{1 if i%2==0 else -1}" style="object-position:{s["pos"]}">' if s['bg'] else ''
    pol=''
    if 'pol' in s: f,pp,css,cap=s['pol']; pol=f'<div class="pol" data-pop=".6" style="{css}"><div class="in">{img(f,pp)}</div><i>{cap}</i></div>'
    if 'est' in s: f,pp,css,cap=s['est']; pol=f'<div class="est" data-pop=".5" style="{css}"><div class="in"><img class="bg" src="img/dp/{f}" data-z="1" style="object-position:{pp}"></div><i>{cap}</i></div>'
    return f'''{bg}<div class="grain"></div>
<span class="tagx" data-in=".05">{s["tag"]}</span><span class="cnt">{i+1}/{len(P2)}</span>
<div class="ttl" style="{s.get("ttl","")}">{tt(i,s["t"])}<div class="sub" data-in=".45" style="{s.get("subw","")}">{s["sub"]}</div></div>{tag}{stat}{pol}
<div class="band"><img src="img/LCA_logo_blanco.svg"><span>{RIF}</span></div>
{thread(i,1336,'#F4F0EA',8,'1 22',True,'#EC6C2D')}'''
page('P2_bolso_del_peregrino',P2CSS,[p2(i,s) for i,s in enumerate(P2)])

# ===================== P3 · APAGÓN (fondo naranja, foto dentro de un reloj gigante, hora enorme)
P3CSS='''.P3{background:var(--o);color:var(--bg)}
.P3 .tagx{position:absolute;top:60px;left:64px;border:3px solid var(--bg);border-radius:40px;padding:5px 22px 7px;font-size:25px;font-weight:700;letter-spacing:.08em;text-transform:uppercase}
.P3 .cnt{position:absolute;top:66px;right:66px;font-size:26px;font-weight:700;letter-spacing:.1em}
.P3 .hour{position:absolute;left:58px;top:110px;font-size:190px;font-weight:900;letter-spacing:-.05em;line-height:1}
.P3 .hour small{font-size:60px;letter-spacing:0;margin-left:10px}
.P3 .dial{position:absolute;left:150px;top:330px;width:780px;height:780px}
.P3 .dial .circ{position:absolute;inset:40px;border-radius:50%;overflow:hidden;border:12px solid var(--bg)}
.P3 .dial svg{position:absolute;inset:0;overflow:visible}
.P3 .stat{position:absolute;right:54px;top:860px;width:290px;height:290px;border-radius:50%;background:var(--bg);color:var(--ink);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;box-shadow:0 18px 30px rgba(100,40,10,.3)}
.P3 .stat .n{font-size:66px;font-weight:900;color:var(--o);line-height:1;letter-spacing:-.03em}.P3 .stat .l{font-size:21px;line-height:1.2;margin-top:6px;padding:0 30px}
.P3 .txt{position:absolute;left:64px;right:64px;top:1112px}
.P3 h1,.P3 h2{font-size:66px;line-height:1;font-weight:900;letter-spacing:-.02em}.P3 h1{font-size:72px}
.P3 .sub{font-size:29px;line-height:1.25;margin-top:12px;max-width:940px}
.P3 .src{font-size:18px;opacity:.85;margin-top:10px}
.P3 .foot{position:absolute;left:64px;right:64px;bottom:28px;display:flex;justify-content:space-between;align-items:center}
.P3 .foot img{height:54px}.P3 .foot span{font-size:21px;font-weight:500}'''
HR=[(7,'7:00','am'),(11,'11:00','am'),(16,'4:00','pm'),(19,'7:00','pm')]
P3=[dict(img='P3_1.jpg',pos='45% 45%',tag='Un martes en Barquisimeto',t='Un día de apagón en el negocio',sub='Lo hemos vivido todos en Lara. Así se termina tranquilo. <b>Desliza →</b>'),
    dict(img='P3_2.jpg',pos='40% 48%',tag='Se fue la luz',t='Se fue la luz.',sub='La caja, la nevera, los equipos… todo en pausa.',n='6 a 8 h',l='de cortes continuos en algunas zonas en 2026',src='Fuente: El Diario, agosto 2026.'),
    dict(img='P3_3.jpg',pos='40% 40%',tag='Volvió la luz',t='Volvió… con un bajón.',sub='Protector de voltaje en cada equipo, inventario al día con fotos y respaldo de la información del negocio.',src='Recomendación Lozada Colmenares & Asociados.'),
    dict(img='P3_4.jpg',pos='55% 40%',tag='Al cierre',t='Cerró tranquilo.',sub='<b>¿Tu negocio está protegido ante daños e imprevistos?</b> Escríbenos y te orientamos.',src='Lozada Colmenares & Asociados · Corretaje de seguros.')]
def p3(i,s):
    f0=((HR[i-1][0] if i>0 else 7)-7)/12; f1=(HR[i][0]-7)/12
    ticks=''.join(f'<line x1="0" y1="-388" x2="0" y2="{-362 if k%3 else -350}" stroke="#F4F0EA" stroke-width="{8 if k%3==0 else 4}" stroke-linecap="round" transform="rotate({k*30})"/>' for k in range(12))
    if i==0: f0=f1=0.0
    arc=f'''<g transform="translate(390,390)">{ticks}<circle r="330" fill="none" stroke="#F4F0EA" stroke-opacity=".25" stroke-width="18"/>
<g transform="rotate({210})"><circle r="330" fill="none" stroke="#F4F0EA" stroke-width="18" stroke-linecap="round" pathLength="100" transform="rotate(90)" data-arc="{f0},{f1 if i else 0.0001},.4"/>
<circle class="arcdot" r="26" cx="0" cy="-330" fill="#F4F0EA" stroke="#EC6C2D" stroke-width="8" transform="rotate(-90) rotate(90)"/></g></g>'''
    stat=f'<div class="stat" data-pop=".9"><div class="n" data-count="1.1">{s["n"]}</div><div class="l">{s["l"]}</div></div>' if 'n' in s else ''
    return f'''<div class="grain"></div><span class="tagx" data-in=".05">{s["tag"]}</span><span class="cnt">{i+1}/4</span>
<div class="hour" data-in=".1">{HR[i][1]}<small>{HR[i][2]}</small></div>
<div class="dial"><div class="circ">{img(s["img"],s["pos"],1 if i%2==0 else -1)}</div><svg viewBox="0 0 780 780">{arc}</svg></div>{stat}
<div class="txt">{tt(i,s["t"])}<div class="sub" data-in=".45">{s["sub"]}</div>{f'<div class="src" data-in=".7">{s["src"]}</div>' if 'src' in s else ''}</div>
<div class="foot"><img src="img/LCA_logo_blanco.svg"><span>{RIF}</span></div>'''
page('P3_apagon_en_el_negocio',P3CSS,[p3(i,s) for i,s in enumerate(P3)])

# ===================== P4 · VOLVER A LA RUTINA (foto arriba, mitad inferior BEIGE, post-it gigante en el corte)
P4CSS='''.P4{background:var(--bg);color:var(--ink)}
.P4 .ph{position:absolute;left:0;right:0;top:0;height:800px;overflow:hidden}
.P4 .tagx{position:absolute;top:60px;left:60px;background:var(--o);color:var(--bg);border-radius:40px;padding:7px 22px 9px;font-size:25px;font-weight:800;letter-spacing:.08em;text-transform:uppercase}
.P4 .cnt{position:absolute;top:66px;right:66px;font-size:26px;font-weight:800;letter-spacing:.1em;color:var(--bg);background:var(--o);padding:4px 14px;border-radius:20px}
.P4 .statbox{position:absolute;left:60px;top:520px;background:var(--o);color:var(--bg);padding:20px 28px 22px;max-width:560px}
.P4 .statbox .n{font-size:70px;font-weight:900;line-height:1;letter-spacing:-.03em}.P4 .statbox p{font-size:25px;line-height:1.2;margin-top:6px}
.P4 .postit{position:absolute;right:64px;top:640px;width:330px;height:330px;background:#F7E7A6;rotate:-5deg;padding:46px 30px;box-shadow:0 22px 30px rgba(60,40,20,.28)}
.P4 .postit .tape{position:absolute;top:-20px;left:100px;width:120px;height:40px;background:rgba(236,108,45,.9);rotate:3deg}
.P4 .postit .pt{font-size:50px;font-weight:900;line-height:1.02;letter-spacing:-.02em}
.P4 .txt{position:absolute;left:60px;right:430px;top:860px}
.P4 h1,.P4 h2{font-size:84px;line-height:.98;font-weight:900;letter-spacing:-.025em}.P4 h2{font-size:66px}
.P4 h1 em,.P4 h2 em{font-style:normal;color:var(--o)}
.P4 .sub{font-size:32px;line-height:1.25;margin-top:18px}
.P4 .src{position:absolute;left:60px;bottom:110px;font-size:19px;color:#8E8882;max-width:700px}
.P4 .foot{position:absolute;left:60px;right:60px;bottom:28px;display:flex;justify-content:space-between;align-items:center}
.P4 .foot img{height:56px}.P4 .foot span{font-size:21px;font-weight:500}'''
P4=[dict(img='P4_1.jpg',pos='50% 45%',tag='Semana 4 de enero',t='Volvió la <em>rutina.</em>',sub='Y con ella, la lista infinita. Hablemos de lo que no se ve. <b>Desliza →</b>',pt='Hoy:<br>TODO.'),
    dict(img='P4_2.jpg',pos='50% 40%',tag='Lo que no se ve',t='A veces la mente pesa <em>más que la agenda.</em>',sub='Y eso también es salud.',pt='Hoy:<br>respirar.',n='332 millones',p='de personas viven con depresión en el mundo.',src='Fuente: OMS, nota descriptiva «Depresión».'),
    dict(img='P4_3.jpg',pos='50% 45%',tag='Pedir ayuda',t='Hablar con alguien <em>también es cuidarse.</em>',sub='Muchas pólizas de salud incluyen orientación médica o telemedicina: revisa la tuya.',pt='Hoy:<br>pedir<br>ayuda.',n='1 de cada 3',p='personas con depresión recibe la atención que necesita, en muchos países.',src='Fuente: OMS / OPS, septiembre 2025.'),
    dict(img='P4_4.jpg',pos='50% 38%',tag='Tu turno',t='Hoy me <em>toca a mí.</em>',sub='Muévete, descansa, conversa. Y si pesa demasiado, busca ayuda profesional.',pt='Hoy:<br>me toca<br>a mí.',src='Recomendación Lozada Colmenares & Asociados.')]
def p4(i,s):
    stat=f'<div class="statbox" data-in=".9"><div class="n" data-count="1.1">{s["n"]}</div><p>{s["p"]}</p></div>' if 'n' in s else ''
    return f'''<div class="ph">{img(s["img"],s["pos"],1 if i%2==0 else -1)}</div><div class="grain"></div>
{thread(i,800,'#EC6C2D',10,None,True,'#F4F0EA')}
<span class="tagx" data-in=".05">{s["tag"]}</span><span class="cnt">{i+1}/4</span>{stat}
<div class="postit" data-float="6"><div class="tape"></div><div class="pt" data-pop=".7">{s["pt"]}</div></div>
<div class="txt">{tt(i,s["t"])}<div class="sub" data-in=".45">{s["sub"]}</div></div>
{f'<div class="src" data-in=".8">{s["src"]}</div>' if 'src' in s else ''}
<div class="foot"><img src="img/LCA_logo_color.svg"><span>{RIF}</span></div>'''
page('P4_volver_a_la_rutina',P4CSS,[p4(i,s) for i,s in enumerate(P4)])
print('ok')
