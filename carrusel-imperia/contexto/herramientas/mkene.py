import random
src = open('/tmp/claude-0/s/473072857870/scratchpad/mknb.py').read()
exec(src[:src.index('pages = {}')])
random.seed(2027)
OUT = '/home/user/ebooks/carrusel-imperia/'
H = HEAD.replace('height:1350px', 'height:1920px').replace('1420px', '1990px').replace('-1450px', '-2020px')
A = 'assets/ene27/'
CROWN = 'assets/reel3/crown.png'
STORE = '<svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"><path d="M3 9l1.5-5h15L21 9M3 9v11h18V9M3 9c0 1.7 1.3 3 3 3s3-1.3 3-3c0 1.7 1.3 3 3 3s3-1.3 3-3c0 1.7 1.3 3 3 3s3-1.3 3-3M9 20v-5h6v5"/></svg>'

CSS = '''
.cream{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 30%,#FBF7EE,#EFE7D6 80%)}
.cream:after{content:"";position:absolute;inset:0;opacity:.35;background-image:radial-gradient(rgba(143,112,48,.18) 1px,transparent 1.2px);background-size:6px 6px}
.dark{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,#221B10,#0C0B09 70%)}
.kick{position:absolute;left:90px;right:90px;z-index:30;font:700 22px Montserrat;letter-spacing:.34em;text-transform:uppercase;color:var(--dk)}
.dk .kick{color:var(--hi)}
.hd{position:absolute;left:90px;right:90px;z-index:30;font:500 104px/1.0 "Cormorant Garamond",serif;color:var(--ink)}
.hd i{color:var(--dk)}
.dk .hd{color:var(--iv)} .dk .hd i{color:var(--hi)}
.bd{position:absolute;left:90px;right:90px;z-index:30;font:500 34px/1.45 Montserrat;color:#3A3227}
.dk .bd{color:rgba(251,248,241,.85)}
.bd b{color:var(--ink)} .dk .bd b{color:var(--hi)}
.lg{position:absolute;left:50%;top:262px;width:250px;margin-left:-125px;z-index:40;animation:fadeIn .8s ease-out .1s both}
.rif2{position:absolute;left:0;right:0;top:362px;text-align:center;z-index:40;font:600 15px Montserrat;letter-spacing:.3em;color:rgba(26,23,18,.55);animation:fadeIn .8s ease-out .3s both}
.dk .rif2{color:rgba(251,248,241,.6)}
.mat{position:absolute;z-index:20;animation:matIn 1.1s cubic-bezier(.2,.9,.3,1) .5s both}
.mat img{width:100%;display:block;filter:drop-shadow(0 40px 40px rgba(0,0,0,.35));animation:flo 3.4s ease-in-out 1.6s infinite alternate}
.dk .mat img{filter:drop-shadow(0 40px 50px rgba(0,0,0,.7)) drop-shadow(0 0 30px rgba(201,170,92,.15))}
@keyframes matIn{from{opacity:0;transform:translateY(80px) scale(.94)}to{opacity:1;transform:none}}
@keyframes flo{from{transform:none}to{transform:translateY(-14px)}}
.shadow{position:absolute;z-index:19;height:60px;border-radius:50%;background:radial-gradient(ellipse,rgba(0,0,0,.28),rgba(0,0,0,0) 70%);animation:fadeIn 1s ease-out 1s both}
.pill{display:inline-flex;align-items:center;gap:12px;padding:16px 30px;border-radius:50px;font:600 25px Montserrat;border:1.5px solid var(--gold);color:var(--ink);background:rgba(255,255,255,.55)}
.dk .pill{color:var(--iv);background:rgba(12,11,9,.5)}
.pill b{color:var(--dk)} .dk .pill b{color:var(--hi)}
.foot{position:absolute;left:0;right:0;top:1580px;text-align:center;z-index:30;animation:wIn .8s ease-out 2.2s both}
.stk{position:absolute;left:150px;right:150px;z-index:25;border:2.5px dashed rgba(143,112,48,.55);border-radius:36px;display:flex;align-items:center;justify-content:center;
 font:700 20px Montserrat;letter-spacing:.3em;color:rgba(143,112,48,.75);text-transform:uppercase}
.dk .stk{border-color:rgba(235,215,160,.45);color:rgba(235,215,160,.7)}
.card{position:absolute;z-index:22;border-radius:28px;background:#FFFDF8;box-shadow:0 18px 50px rgba(60,45,20,.16);border:1px solid rgba(201,170,92,.45)}
.dk .card{background:rgba(251,248,241,.05);border-color:rgba(201,170,92,.5);box-shadow:none}
.ck{position:absolute;left:90px;right:90px;z-index:30}
.ck li{list-style:none;display:flex;gap:26px;align-items:center;padding:30px 34px;margin-bottom:22px;border-radius:24px;background:#FFFDF8;border:1px solid rgba(201,170,92,.45);font:600 33px/1.3 Montserrat;color:var(--ink);box-shadow:0 10px 30px rgba(60,45,20,.1)}
.dk .ck li{background:rgba(251,248,241,.05);color:var(--iv);box-shadow:none}
.ck li i{flex:none;width:52px;height:52px;border-radius:50%;background:var(--gold);color:#1A1712;font:800 26px Montserrat;display:flex;align-items:center;justify-content:center;font-style:normal}
.big{position:absolute;left:0;right:0;text-align:center;z-index:30;font:600 300px/1 "Cormorant Garamond",serif;color:var(--gold)}
.stamp{position:absolute;z-index:35;padding:18px 46px;border:7px solid var(--dk);border-radius:20px;font:800 120px/1 Montserrat;letter-spacing:.06em;color:var(--dk);transform:rotate(-12deg);animation:stIn .45s cubic-bezier(.3,1.6,.5,1) 1.4s both;mix-blend-mode:multiply}
@keyframes stIn{0%{opacity:0;transform:scale(2.4) rotate(-30deg)}100%{opacity:1;transform:rotate(-12deg)}}
.hand{font-family:"Cormorant Garamond",serif;font-style:italic}
.chat{position:absolute;z-index:30;max-width:760px;padding:28px 36px;border-radius:34px;font:500 34px/1.35 Montserrat}
.chat.q{left:90px;background:#2A241A;color:var(--iv);border-bottom-left-radius:8px}
.chat.a{right:90px;background:var(--gold);color:#1A1712;border-bottom-right-radius:8px}
.split{position:absolute;left:0;right:0;height:50%;z-index:2}
.vs{position:absolute;left:50%;top:960px;width:150px;height:150px;margin:-75px 0 0 -75px;z-index:35;border-radius:50%;background:var(--gold);color:#1A1712;font:italic 600 64px/150px "Cormorant Garamond",serif;text-align:center;animation:popIn .6s cubic-bezier(.2,1.5,.4,1) 1s both}
.opt{position:absolute;left:0;right:0;text-align:center;z-index:30;font:500 96px/1 "Cormorant Garamond",serif}
.cal{position:absolute;z-index:22;left:240px;width:600px;border-radius:30px;overflow:hidden;background:#FFFDF8;box-shadow:0 24px 60px rgba(60,45,20,.2);text-align:center;animation:matIn 1s cubic-bezier(.2,.9,.3,1) .4s both}
.cal .top{background:#1A1712;color:var(--hi);font:700 30px Montserrat;letter-spacing:.3em;padding:26px 0}
.cal .num{font:600 260px/1.1 "Cormorant Garamond",serif;color:var(--ink)}
.cal .dw{font:600 30px Montserrat;letter-spacing:.3em;color:var(--dk);padding-bottom:34px}
.clockrow{display:flex;justify-content:space-between;align-items:center;padding:28px 40px;border-bottom:1px solid rgba(201,170,92,.35);font:500 40px Montserrat;color:var(--iv)}
.clockrow b{font:600 64px "Cormorant Garamond",serif;color:var(--hi)}
.lines{position:absolute;inset:0;z-index:1;background:repeating-linear-gradient(180deg,transparent 0 78px,rgba(143,112,48,.18) 78px 80px);background-position:0 30px}
.margin{position:absolute;top:0;bottom:0;left:150px;width:2px;background:rgba(201,170,92,.6);z-index:2}
'''


def page(dark, inner, logo=True, rif=False, t=7):
    bg = '<div class="dark"></div>' if dark else '<div class="cream"></div>'
    lg = f'<img class="lg" src="assets/{"logo.png" if dark else "logo-dark.png"}" alt="Colchones Imperia">' if logo else ''
    r = f'<div class="rif2">{RIF}</div>' if rif else ''
    return dict(T=t, html=f'<div class="{"dk" if dark else "lt"}" style="position:absolute;inset:0">{bg}{dust(14) if dark else ""}{lg}{r}{inner}</div>')


def mat(f, x, y, w, d=.5):
    return (f'<div class="shadow" style="left:{x+w*.08:.0f}px;top:{y+w*.32:.0f}px;width:{w*.84:.0f}px"></div>'
            f'<div class="mat" style="left:{x}px;top:{y}px;width:{w}px;animation-delay:{d}s"><img src="{A}{f}" alt=""></div>')


def W(t, d, st=.11):
    return words(t, d, st)


def tienda(top=1560, d=2.2):
    return f'<div class="foot" style="top:{top}px;animation-delay:{d}s"><span class="pill">{STORE}<span><b>¡Llegamos a donde estés!</b> En tiendas aliadas a nivel nacional.</span></span></div>'


def stk(top, h, label, d=1.6):
    return f'<div class="stk" style="top:{top}px;height:{h}px;animation:fadeIn .8s ease-out {d}s both">Espacio sticker · {label}</div>'


sets = {}

# 1 · San Remo · TEST
sets[1] = dict(name='¿Qué tipo de durmiente eres?', mat='San Remo', sticker='Historia 2: Cuestionario (De lado / Boca arriba / Boca abajo)', pages=[
    page(False, f'''<div class="kick" style="top:470px;animation:wIn .7s ease-out .3s both">Test de enero · San Remo</div>
<div class="hd" style="top:540px">{W("¿Qué tipo de <br> <i>durmiente</i> <br> eres?", .5)}</div>
{mat("m7234.png", 90, 1100, 900)}
<div class="bd" style="top:1450px;text-align:center;animation:wIn .8s ease-out 2s both">Desliza y descúbrelo 👉</div>''', rif=True),
    page(False, f'''<div class="hd" style="top:470px;text-align:center;font-size:92px">{W("¿En qué posición <br> <i>amaneces?</i>", .3)}</div>
{stk(820, 560, "Cuestionario")}
<div class="bd" style="top:1450px;text-align:center;animation:wIn .8s ease-out 2s both">Responde y mira tu resultado en la siguiente 👀</div>'''),
    page(False, f'''<div class="hd" style="top:440px;font-size:86px">{W("Lo que dice <br> <i>tu posición</i>", .3)}</div>
<ul class="ck" style="top:720px">
<li style="animation:wIn .7s ease-out .9s both"><i>1</i><span><b>De lado:</b> buscas abrazo. Necesitas una superficie que acolche hombros y caderas.</span></li>
<li style="animation:wIn .7s ease-out 1.2s both"><i>2</i><span><b>Boca arriba:</b> eres de rutina. Tu espalda pide soporte firme y parejo.</span></li>
<li style="animation:wIn .7s ease-out 1.5s both"><i>3</i><span><b>Boca abajo:</b> espíritu libre. Mejor una superficie que no se hunda.</span></li></ul>'''),
    page(True, f'''<div class="hd" style="top:450px;text-align:center">{W("Las tres <br> posiciones, <br> <i>un</i> <i>San</i> <i>Remo.</i>", .3)}</div>
{mat("m7234.png", 90, 1040, 900)}
<div class="bd" style="top:1380px;text-align:center;animation:wIn .8s ease-out 1.8s both">Superficie acolchada y <b>soporte firme</b>.</div>{tienda(1510)}'''),
])

# 2 · San Remo Pillow top blanco · ESTE O ESTE
def vs(a, b, ea, eb):
    return f'''<div class="split" style="top:0;background:#FBF7EE"></div><div class="split" style="top:50%;background:#0C0B09"></div>
<div class="opt" style="top:560px;color:var(--ink);animation:wIn .7s ease-out .3s both">{ea}<br><i style="color:var(--dk)">{a}</i></div>
<div class="opt" style="top:1150px;color:var(--iv);animation:wIn .7s ease-out .6s both">{eb}<br><i style="color:var(--hi)">{b}</i></div>
<div class="vs">o</div>'''
sets[2] = dict(name='Este o este · edición 2027', mat='San Remo Pillow top', sticker='Historias 2 y 3: Encuesta (sobre el círculo dorado)', pages=[
    page(False, f'''<div class="kick" style="top:470px;text-align:center;animation:wIn .7s ease-out .3s both">Edición 2027</div>
<div class="hd" style="top:540px;text-align:center;font-size:130px">{W("¿Este <br> <i>o</i> <i>este?</i>", .5)}</div>
{mat("m7201.png", 90, 1080, 900)}
<div class="bd" style="top:1430px;text-align:center;animation:wIn .8s ease-out 2s both">Vota sin pensarlo mucho ✨</div>''', rif=True),
    page(False, vs('Domingo de cama', 'Domingo de plan', '🛏️', '🚗'), logo=True),
    page(False, vs('Siesta de 20 min', 'Siesta de 2 horas', '⏱️', '😴'), logo=True),
    page(True, f'''<div class="hd" style="top:450px;text-align:center">{W("Elijas lo que elijas, <br> <i>aquí</i> <i>se</i> <i>vuelve.</i>", .3)}</div>
{mat("m7201.png", 90, 1000, 900)}
<div class="bd" style="top:1350px;text-align:center;animation:wIn .8s ease-out 1.8s both"><b>San Remo Pillow top:</b> suavidad y soporte extra.</div>{tienda(1490)}'''),
])

# 3 · Therapy Pillow · MITO O VERDAD
sets[3] = dict(name='¿Mito o verdad?', mat='Therapy Pillow', sticker='Historia 2: Cuestionario (Mito / Verdad)', pages=[
    page(False, f'''<div class="kick" style="top:470px;animation:wIn .7s ease-out .3s both">Therapy Pillow · ortopédico</div>
<div class="hd" style="top:540px;font-size:140px">{W("¿Mito <br> <i>o</i> <i>verdad?</i>", .5)}</div>
{mat("m7257.png", 120, 1040, 840)}
<div class="bd" style="top:1460px;text-align:center;animation:wIn .8s ease-out 2s both">El que más se repite en enero 👇</div>''', rif=True),
    page(False, f'''<div class="card" style="left:90px;right:90px;top:470px;height:460px;animation:matIn .8s ease-out .3s both"></div>
<div class="hd" style="top:540px;left:150px;right:150px;text-align:center;font-size:76px">{W("“Mientras más duro <br> el colchón, <i>mejor</i> <br> <i>para</i> <i>la</i> <i>espalda.</i>”", .6, .09)}</div>
{stk(1030, 460, "Cuestionario")}'''),
    page(False, f'''<div class="stamp" style="left:250px;top:470px">MITO</div>
<div class="hd" style="top:760px;font-size:80px">{W("Tu espalda no pide <br> dureza: pide <br> <i>alineación.</i>", .9)}</div>
<div class="bd" style="top:1130px;animation:wIn .8s ease-out 2s both">Lo ideal es un <b>núcleo firme</b> que mantenga recta la columna y una <b>capa suave</b> que acompañe tu cuerpo.</div>'''),
    page(True, f'''<div class="hd" style="top:450px;text-align:center">{W("Firme por dentro, <br> <i>suave</i> <i>por</i> <i>fuera.</i>", .3)}</div>
{mat("m7257.png", 120, 960, 840)}
<div class="bd" style="top:1360px;text-align:center;animation:wIn .8s ease-out 1.8s both"><b>Therapy Pillow:</b> capa tipo pillow envolvente y núcleo firme.</div>{tienda(1500)}'''),
])

# 4 · Premium Pillow top · ¿SE JUBILA?
sets[4] = dict(name='¿A tu colchón le toca jubilarse?', mat='Premium Pillow top', sticker='Historia 2: Deslizador con emoji 😴', pages=[
    page(True, f'''<div class="kick" style="top:470px;text-align:center;animation:wIn .7s ease-out .3s both">Premium Pillow top</div>
<div class="hd" style="top:540px;text-align:center;font-size:110px">{W("¿A tu colchón <br> le toca <br> <i>jubilarse?</i>", .5)}</div>
{mat("m7163.png", 90, 1150, 900)}''', rif=True),
    page(True, f'''<div class="hd" style="top:470px;text-align:center;font-size:88px">{W("¿Qué tan bien <br> dormiste <i>anoche?</i>", .3)}</div>
{stk(860, 300, "Deslizador 😴")}
<div class="bd" style="top:1260px;text-align:center;animation:wIn .8s ease-out 2s both">Sé honesto. Nadie te está viendo… bueno, nosotros sí 👀</div>'''),
    page(True, f'''<div class="hd" style="top:440px;font-size:84px">{W("4 señales <br> de <i>retiro</i>", .3)}</div>
<ul class="ck" style="top:700px">
<li style="animation:wIn .7s ease-out .9s both"><i>✓</i>Se hunde en el centro</li>
<li style="animation:wIn .7s ease-out 1.15s both"><i>✓</i>Suena cuando te mueves</li>
<li style="animation:wIn .7s ease-out 1.4s both"><i>✓</i>Amaneces con dolor</li>
<li style="animation:wIn .7s ease-out 1.65s both"><i>✓</i>Duermes mejor en un hotel</li></ul>
<div class="bd" style="top:1420px;text-align:center;animation:wIn .8s ease-out 2.2s both">¿Marcaste dos o más? Es hora del relevo.</div>'''),
    page(False, f'''<div class="hd" style="top:450px;text-align:center">{W("Su reemplazo: <br> una <i>suite</i> <i>de</i> <br> <i>cinco</i> <i>estrellas.</i>", .3)}</div>
{mat("m7163.png", 90, 1050, 900)}
<div class="bd" style="top:1350px;text-align:center;animation:wIn .8s ease-out 1.8s both">Acogida envolvente y <b>sensación de ingravidez</b>.</div>{tienda(1490)}'''),
])

# 5 · San Remo Doble Pillow top · CALCULADORA
rows = [('5:30 a. m.', '9:45 p. m.'), ('6:00 a. m.', '10:15 p. m.'), ('6:30 a. m.', '10:45 p. m.'), ('7:00 a. m.', '11:15 p. m.')]
sets[5] = dict(name='Calculadora de sueño', mat='San Remo Doble Pillow top', sticker='Historia 2: Caja de preguntas ("¿A qué hora suena tu alarma?")', pages=[
    page(True, f'''<div class="kick" style="top:470px;text-align:center;animation:wIn .7s ease-out .3s both">San Remo Doble Pillow top</div>
<div class="big" style="top:520px;animation:wIn 1s ease-out .4s both">10:15</div>
<div class="hd" style="top:850px;text-align:center;font-size:84px">{W("La hora que <br> <i>tu</i> <i>alarma</i> no te dice", .8)}</div>
{mat("m7213.png", 120, 1140, 840)}''', rif=True),
    page(True, f'''<div class="hd" style="top:470px;text-align:center;font-size:92px">{W("¿A qué hora <br> suena <i>tu</i> <i>alarma?</i>", .3)}</div>
{stk(820, 460, "Caja de preguntas")}
<div class="bd" style="top:1380px;text-align:center;animation:wIn .8s ease-out 2s both">Te respondemos a qué hora deberías acostarte ⏰</div>'''),
    page(True, f'''<div class="hd" style="top:440px;text-align:center;font-size:80px">{W("Si te levantas a las… <br> <i>acuéstate</i> <i>a</i> <i>las…</i>", .3)}</div>
<div class="card" style="left:110px;right:110px;top:720px;animation:matIn .8s ease-out .8s both">{"".join(f'<div class="clockrow"><span>{a}</span><b>{b}</b></div>' for a, b in rows)}</div>
<div class="bd" style="top:1360px;font-size:28px;text-align:center;animation:wIn .8s ease-out 2s both">Cálculo para 5 ciclos de sueño de unos 90 minutos, más 15 minutos para quedarte dormido.</div>'''),
    page(False, f'''<div class="hd" style="top:450px;text-align:center">{W("La hora la pones tú. <br> <i>El</i> <i>lujo,</i> <i>nosotros.</i>", .3)}</div>
{mat("m7213.png", 120, 980, 840)}
<div class="bd" style="top:1400px;text-align:center;animation:wIn .8s ease-out 1.8s both">Capas acolchadas en <b>ambos lados</b>.</div>{tienda(1510)}'''),
])

# 6 · Premium · RUTINA (cuaderno)
nb = '<div class="lines"></div><div class="margin"></div>'
sets[6] = dict(name='Mi rutina de noche 2027', mat='Premium', sticker='Historia 3: Encuesta ("¿Cuál vas a cumplir primero?")', pages=[
    page(False, f'''{nb}<div class="kick" style="top:470px;left:190px;animation:wIn .7s ease-out .3s both">Propósitos que sí se cumplen</div>
<div class="hd hand" style="top:520px;left:190px;font-size:130px;font-weight:600;line-height:.95">{W("Mi rutina <br> de noche <br> <i>2027</i>", .5)}</div>
<div style="position:absolute;left:330px;top:1060px;width:600px;z-index:20;transform:rotate(-5deg);animation:matIn 1s cubic-bezier(.2,.9,.3,1) 1.2s both"><div style="padding:22px 22px 70px;background:#FFFDF8;box-shadow:0 20px 50px rgba(60,45,20,.25)"><img src="assets/enero/label-premium.png" style="width:100%;display:block"><div class="hand" style="text-align:center;font-size:48px;color:var(--ink);margin-top:14px">mi nuevo hábito ♡</div></div><div style="position:absolute;left:220px;top:-22px;width:160px;height:44px;background:rgba(235,215,160,.75);transform:rotate(3deg)"></div></div>''', rif=True),
    page(False, f'''{nb}<div class="hd hand" style="top:450px;left:190px;font-size:92px;font-weight:600">{W("Lo que <i>sí</i> voy a hacer:", .3)}</div>
<div class="bd hand" style="top:660px;left:190px;font-size:52px;line-height:80px;color:var(--ink)">{W("1. Pantallas fuera 30 min antes. <br> 2. Cuarto oscuro y fresco. <br> 3. Misma hora, incluso el sábado. <br> 4. Cama solo para descansar.", .8, .07)}</div>'''),
    page(False, f'''{nb}<div class="hd hand" style="top:450px;left:190px;font-size:92px;font-weight:600">{W("¿Cuál vas a <i>cumplir</i> primero?", .3)}</div>
{stk(820, 420, "Encuesta")}'''),
    page(True, f'''<div class="hd" style="top:450px;text-align:center">{W("El propósito más fácil: <br> <i>dormir</i> <i>como</i> <i>realeza.</i>", .3)}</div>
{mat("m7168.png", 260, 860, 560)}
<div class="bd" style="top:1400px;text-align:center;animation:wIn .8s ease-out 1.8s both"><b>Premium:</b> acabados artesanales e ingeniería de soporte superior.</div>{tienda(1530)}'''),
])

# 7 · Premium Doble Pillow top · VOLTEA
sets[7] = dict(name='Enero: día de voltear el colchón', mat='Premium Doble Pillow top', sticker='Historia 2: Cuenta regresiva ("Domingo de voltear el colchón", 3 de enero)', pages=[
    page(False, f'''<div class="cal" style="top:450px"><div class="top">ENERO 2027</div><div class="num">3</div><div class="dw">DOMINGO</div></div>
<div class="hd" style="top:1020px;text-align:center;font-size:92px">{W("Primer domingo del año: <br> <i>se</i> <i>voltea</i> <i>el</i> <i>colchón.</i>", 1.0)}</div>
<div class="bd" style="top:1330px;text-align:center;animation:wIn .8s ease-out 2s both">Una tradición que tu espalda va a agradecer 🔄</div>''', rif=True),
    page(False, f'''<div class="hd" style="top:470px;text-align:center;font-size:92px">{W("Que no se te <br> <i>olvide</i> 👇", .3)}</div>
{stk(780, 380, "Cuenta regresiva")}
<div class="bd" style="top:1260px;text-align:center;animation:wIn .8s ease-out 2s both">Actívale el recordatorio y nos vemos el domingo.</div>'''),
    page(False, f'''<div class="hd" style="top:440px;font-size:84px">{W("Cómo hacerlo <br> <i>en</i> <i>3</i> <i>pasos</i>", .3)}</div>
<ul class="ck" style="top:720px">
<li style="animation:wIn .7s ease-out .9s both"><i>1</i>Quita sábanas y protector</li>
<li style="animation:wIn .7s ease-out 1.2s both"><i>2</i>Gíralo de la cabecera a los pies</li>
<li style="animation:wIn .7s ease-out 1.5s both"><i>3</i>Si es de dos caras, voltéalo</li></ul>
<div class="bd" style="top:1320px;text-align:center;animation:wIn .8s ease-out 2s both">Así se desgasta parejo y te dura más.</div>'''),
    page(True, f'''<div class="hd" style="top:450px;text-align:center">{W("Lo volteas… <br> <i>y</i> <i>sigue</i> <i>siendo</i> <br> <i>pillow</i> <i>top.</i>", .3)}</div>
{mat("m7166.png", 120, 1000, 840)}
<div class="bd" style="top:1430px;text-align:center;animation:wIn .8s ease-out 1.8s both"><b>Premium Doble Pillow top:</b> nube por ambos lados.</div>{tienda(1540)}'''),
])

# 8 · San Remo Pillow top negro · PREGÚNTALE
sets[8] = dict(name='Pregúntale a Imperia', mat='San Remo Pillow top (negro)', sticker='Historia 2: Caja de preguntas ("¿Qué quieres saber de tu descanso?")', pages=[
    page(True, f'''<div class="kick" style="top:470px;text-align:center;animation:wIn .7s ease-out .3s both">Consultorio del descanso</div>
<div class="hd" style="top:540px;text-align:center;font-size:120px">{W("Pregúntale <br> <i>a</i> <i>Imperia</i>", .5)}</div>
{mat("m7266.png", 90, 1100, 900)}''', rif=True),
    page(True, f'''<div class="chat q" style="top:470px;animation:wIn .6s ease-out .3s both">¿Y si tengo dudas de qué colchón comprar? 🤔</div>
<div class="chat a" style="top:640px;animation:wIn .6s ease-out .9s both">¡Para eso estamos! Escríbenos aquí abajo 👇</div>
{stk(900, 440, "Caja de preguntas")}'''),
    page(True, f'''<div class="chat q" style="top:450px;animation:wIn .6s ease-out .3s both">¿Pillow top o colchón tradicional?</div>
<div class="chat a" style="top:610px;animation:wIn .6s ease-out .9s both">Si te gusta sentir que la cama te abraza, pillow top. Si prefieres una superficie más pareja, el tradicional.</div>
<div class="chat q" style="top:960px;animation:wIn .6s ease-out 1.6s both">¿Y dónde los consigo?</div>
<div class="chat a" style="top:1120px;animation:wIn .6s ease-out 2.2s both">En tiendas aliadas en todo el país 📍</div>'''),
    page(False, f'''<div class="hd" style="top:450px;text-align:center">{W("Tu duda de hoy, <br> <i>tu</i> <i>mejor</i> <i>noche</i> <br> <i>de</i> <i>mañana.</i>", .3)}</div>
{mat("m7266.png", 90, 1040, 900)}
<div class="bd" style="top:1390px;text-align:center;animation:wIn .8s ease-out 1.8s both"><b>San Remo Pillow top:</b> equilibrio entre suavidad y firmeza.</div>{tienda(1520)}'''),
])

# ---------- FLYERS ----------
crowns = ''.join(f'<img src="{CROWN}" alt="" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;z-index:20;filter:drop-shadow(0 0 30px rgba(235,215,160,.5));animation:crIn 1.2s cubic-bezier(.2,.9,.3,1) {d}s both,flo 3s ease-in-out {d+1.2}s infinite alternate">'
                 for x, y, w, d in [(150, 620, 220, .4), (420, 540, 240, .7), (710, 620, 220, 1.0)])
flyers = {
    'reyes': dict(fecha='2027-01-06', name='Día de Reyes', pg=page(True, f'''<style>@keyframes crIn{{from{{opacity:0;transform:translateY(-200px) scale(.6)}}to{{opacity:1;transform:none}}}}</style>
{crowns}{stars([(200,560,40,1.8,2.4),(900,520,34,2.2,2.8),(560,470,30,2.6,2.2)])}
<div class="kick" style="top:470px;text-align:center;animation:wIn .7s ease-out .2s both">6 de enero</div>
<div class="hd" style="top:900px;text-align:center;font-size:120px">{W("Feliz Día <br> <i>de</i> <i>Reyes</i>", 1.4)}</div>
<div class="bd" style="top:1190px;text-align:center;font-size:38px;animation:wIn .8s ease-out 2.4s both">Vinieron de muy lejos… <br>y saben muy bien <b>dónde se descansa.</b></div>
<div class="bd" style="top:1400px;text-align:center;font:italic 500 56px 'Cormorant Garamond',serif;color:var(--hi);animation:wIn .8s ease-out 3s both">Descansa como realeza.</div>''')),
    'maestro': dict(fecha='2027-01-15', name='Día del Maestro', pg=page(False, f'''{nb}
<div class="kick" style="top:470px;left:190px;animation:wIn .7s ease-out .2s both">15 de enero · Día del Maestro</div>
<div class="hd hand" style="top:530px;left:190px;font-size:160px;font-weight:600;line-height:.95">{W("Gracias, <br> <i>profe.</i>", .5)}</div>
<div class="bd hand" style="top:930px;left:190px;font-size:52px;line-height:80px;color:var(--ink)">{W("Por cada noche corrigiendo, <br> cada clase preparada <br> y cada paciencia infinita…", 1.4, .07)}</div>
<div class="hd" style="top:1240px;left:190px;font-size:84px">{W("hoy te toca <br> <i>descansar.</i>", 2.8)}</div>
<div class="stamp" style="left:640px;top:1430px;font-size:46px;padding:14px 26px;border-width:5px;animation-delay:3.6s">10/10 ★</div>''')),
    'blue-monday': dict(fecha='2027-01-18', name='Blue Monday', pg=page(True, f'''<style>.strike{{position:relative;display:inline-block}}.strike:after{{content:"";position:absolute;left:-10px;right:-10px;top:52%;height:8px;background:var(--gold);transform-origin:0 50%;animation:stro .6s ease-out 1.6s both}}@keyframes stro{{from{{transform:scaleX(0)}}to{{transform:none}}}}</style>
<div class="kick" style="top:470px;text-align:center;animation:wIn .7s ease-out .2s both">Lunes 18 de enero</div>
<div class="hd" style="top:560px;text-align:center;font-size:96px;color:rgba(251,248,241,.55)">Dicen que hoy es el <br>lunes más triste del año:</div>
<div class="hd" style="top:800px;text-align:center;font-size:150px"><span class="strike" style="animation:wIn .8s ease-out .8s both">Blue</span> <br><i style="display:inline-block;animation:popIn .6s cubic-bezier(.2,1.5,.4,1) 2.2s both">Gold</i> Monday</div>
<div class="bd" style="top:1200px;text-align:center;font-size:38px;animation:wIn .8s ease-out 2.8s both">El mejor plan para hoy: <br><b>pijama, cobija y acostarte temprano.</b></div>
{mat("m7201.png", 190, 1380, 700, 3.2)}''')),
    'abrazo': dict(fecha='2027-01-21', name='Día Internacional del Abrazo', pg=page(False, f'''
<div class="kick" style="top:470px;text-align:center;animation:wIn .7s ease-out .2s both">21 de enero · Día del Abrazo</div>
<div class="hd" style="top:560px;text-align:center;font-size:118px">{W("Hay abrazos <br> que duran <br> <i>8</i> <i>horas.</i>", .5)}</div>
<div style="position:absolute;left:470px;top:960px;width:140px;height:126px;z-index:25;animation:popIn .6s cubic-bezier(.2,1.5,.4,1) 2s both,flo 1s ease-in-out 2.6s infinite alternate">{HEART.format(c="#C9AA5C")}</div>
{mat("m7201.png", 90, 1150, 900, 1.4)}
<div class="bd" style="top:1500px;text-align:center;animation:wIn .8s ease-out 2.6s both">Feliz día a los que abrazan… <b>y a los que nos dejan descansar.</b></div>''')),
}

pages = {}
for n, s in sets.items():
    for k, p in enumerate(s['pages'], 1):
        pages[f'ene-st{n}-{k}'] = p
for k, f in flyers.items():
    pages[f'ene-fl-{k}'] = f['pg']
for k, p in pages.items():
    open(OUT + k + '.html', 'w').write(H.format(title='Imperia enero 2027 · ' + k, css=CSS, html=p['html'], T=p['T'], bgs='[]'))
open('/tmp/claude-0/s/473072857870/scratchpad/ene_list.txt', 'w').write('\n'.join(pages))
print('ok', len(pages))
