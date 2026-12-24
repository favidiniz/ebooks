import random, math
src = open('/tmp/claude-0/s/473072857870/scratchpad/mknb.py').read()
exec(src[:src.index('pages = {}')])   # HEAD, helpers, STAR, HEART, logo, words, letters, dust, stars
random.seed(77)
_b0 = src.index("bow = '''"); _b1 = src.index("'''", _b0 + 9) + 3
exec(src[_b0:_b1])
OUT = '/home/user/ebooks/carrusel-imperia/'
T = 8

# ---------- continuous gold thread ----------
Y = [None, 1240, 1255, 1190, 1265, 1250, 1270, 1240, 1250, 1240]


def thread_path(i):
    """path for slide i (0-based)"""
    if i == 0:
        return "M250 975 C 420 1120, 700 1290, 1080 1240"
    yin = Y[i]
    if i == 9:
        return f"M0 {yin} C 220 {yin}, 380 1290, 540 1215"
    yout = Y[i + 1]
    a = 70 if i % 2 else -70
    if i == 5:   # little heart-ish loop on the emotional call slide
        return f"M0 {yin} C 260 {yin}, 420 {yin-120}, 520 {yin-60} C 600 {yin-10}, 500 {yin+30}, 460 {yin-10} C 430 {yin-50}, 600 {yin-90}, 700 {yin-20} C 820 {yin+40}, 960 {yout}, 1080 {yout}"
    return f"M0 {yin} C 300 {yin+a}, 760 {yout-a}, 1080 {yout}"


THREAD_CSS = '''
.thr{position:absolute;left:0;top:0;width:1080px;height:1350px;z-index:50;pointer-events:none;overflow:visible}
.thr path{fill:none;stroke-linecap:round}
.thr .g{stroke:#EBD7A0;stroke-width:12;opacity:.28;filter:blur(6px)}
.thr .c{stroke:#EBD7A0;stroke-width:4}
.thr .d{stroke-dasharray:2600;stroke-dashoffset:2600;animation:thDraw 2.6s cubic-bezier(.45,.05,.4,1) .15s forwards}
@keyframes thDraw{to{stroke-dashoffset:0}}
.spark{position:absolute;left:0;top:0;width:26px;height:26px;margin:-13px;border-radius:50%;z-index:51;background:radial-gradient(circle,#FFFFFF,#FFF3CF 35%,rgba(235,215,160,0) 70%);
 offset-rotate:0deg;animation:spk2 2.6s cubic-bezier(.45,.05,.4,1) .15s both}
@keyframes spk2{0%{offset-distance:0%;opacity:1}96%{opacity:1}100%{offset-distance:100%;opacity:0}}
.clk{position:absolute;left:60px;top:56px;z-index:55;display:flex;align-items:center;gap:12px;padding:10px 20px 10px 12px;border-radius:40px;
 background:rgba(12,11,9,.72);border:1.5px solid rgba(201,170,92,.75);font:700 24px Montserrat;color:#EBD7A0;letter-spacing:.04em;animation:popIn .6s cubic-bezier(.2,1.5,.4,1) .1s both}
.clk svg{width:34px;height:34px}
.clk .mh{transform-origin:17px 17px;animation:mh 1.4s cubic-bezier(.3,0,.2,1) .2s both}
@keyframes mh{from{transform:rotate(-300deg)}to{transform:none}}
.nar{position:absolute;left:80px;right:80px;text-align:center;z-index:30;font:500 60px/1.12 "Cormorant Garamond",serif;color:var(--iv);text-shadow:0 4px 26px rgba(0,0,0,.85)}
.nar i{color:var(--hi)}
.sil{filter:brightness(0) drop-shadow(0 0 2px #EBD7A0) drop-shadow(0 0 18px rgba(201,170,92,.55))}
'''


def thread(i):
    d = thread_path(i)
    return (f'<svg class="thr" viewBox="0 0 1080 1350"><path class="g d" d="{d}"/><path class="c d" d="{d}"/></svg>'
            f'<div class="spark" style="offset-path:path(\'{d}\')"></div>')


def clock(label, hh, mm):
    ha = (hh % 12 + mm / 60) * 30
    ma = mm * 6
    return (f'<div class="clk"><svg viewBox="0 0 34 34"><circle cx="17" cy="17" r="15" fill="none" stroke="#C9AA5C" stroke-width="2"/>'
            f'<line x1="17" y1="17" x2="{17+8*math.sin(math.radians(ha)):.1f}" y2="{17-8*math.cos(math.radians(ha)):.1f}" stroke="#EBD7A0" stroke-width="2.6" stroke-linecap="round"/>'
            f'<g class="mh" style="transform:rotate({ma}deg)"><line x1="17" y1="17" x2="17" y2="5" stroke="#EBD7A0" stroke-width="2" stroke-linecap="round"/></g></svg>{label}</div>')


pages = {}
SIL = 'assets/nochebuena/sanremo-pt.png'

# 1 ---------------- PORTADA
p1css = '''
.bg1{position:absolute;inset:0;background:radial-gradient(ellipse 90% 60% at 50% 70%,#2A2112 0%,#14110B 45%,#0C0B09 80%)}
.cone{position:absolute;left:190px;top:-100px;width:700px;height:1150px;z-index:3;background:linear-gradient(180deg,rgba(235,215,160,.0),rgba(235,215,160,.16) 60%,rgba(235,215,160,.0));clip-path:polygon(40% 0,60% 0,100% 100%,0 100%);animation:fadeIn 2.4s ease-out .3s both}
.silw{position:absolute;left:150px;top:740px;width:780px;z-index:10;animation:silIn 1.6s ease-out .2s both,floatS 4s ease-in-out 1.8s infinite alternate}
.silw img{width:100%;display:block}
@keyframes silIn{from{opacity:0;transform:translateY(40px) scale(.95)}to{opacity:1;transform:none}}
@keyframes floatS{from{transform:none}to{transform:translateY(-12px)}}
.pool{position:absolute;left:150px;top:1010px;width:780px;height:70px;border-radius:50%;background:radial-gradient(ellipse,rgba(235,215,160,.28),rgba(235,215,160,0) 70%);z-index:4;animation:fadeIn 2s ease-out 1s both}
'''
pages['cama-01'] = dict(bgs=[], css=p1css, html=f'''
<div class="bg1"></div><div class="cone"></div>{dust(34)}
<div class="pool"></div><div class="silw"><img class="sil" src="{SIL}" alt="" style="filter:brightness(.16) sepia(.5) drop-shadow(0 0 2px #EBD7A0) drop-shadow(0 0 18px rgba(201,170,92,.55))"></div>
{logo(64, 220, .4)}
<div class="caps" style="top:200px;animation:wIn .8s ease-out .8s both">Una historia de Nochebuena</div>
<div class="nar" style="top:260px;font-size:84px;line-height:1.04">{words('Cada 24 de diciembre <br> la casa se llena…', 1.1, .12)}</div>
<div class="nar" style="top:500px;font-size:92px"><i>{letters('…y yo lo veo todo.', 2.9, .05)}</i></div>
{clock('6:00 p. m.', 6, 0)}
{stars([(170,640,44,3.6,2.4),(920,600,36,4.1,2.8),(880,1120,30,4.6,2.2)])}
<div class="rif" style="top:1296px;animation:fadeIn 1s ease-out 3.6s both">{RIF}</div>
{thread(0)}
''')

# 2 ---------------- ABRAZO
p2css = '''
.stamp{position:absolute;left:66px;top:930px;width:230px;height:230px;z-index:32;border-radius:50%;border:5px solid #EBD7A0;color:#EBD7A0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;
 font:800 19px Montserrat;letter-spacing:.2em;background:rgba(12,11,9,.4);box-shadow:inset 0 0 0 13px rgba(0,0,0,0),inset 0 0 0 16px #EBD7A0;animation:stampIn .5s cubic-bezier(.3,1.6,.5,1) 3.6s both}
.stamp b{font:italic 600 50px/1 "Cormorant Garamond",serif;letter-spacing:0;margin:6px 0}
@keyframes stampIn{0%{opacity:0;transform:scale(2.6) rotate(-30deg)}100%{opacity:1;transform:rotate(-14deg)}}
.shk{position:absolute;inset:0;animation:shk .35s linear 3.85s both}
@keyframes shk{0%,100%{transform:none}25%{transform:translate(6px,-4px)}50%{transform:translate(-5px,4px)}75%{transform:translate(3px,2px)}}
'''
pages['cama-02'] = dict(bgs=['assets/nochebuena/abrazo.jpg'], css=p2css, html=f'''
<div class="shk"><div class="ph" style="background-image:url(assets/nochebuena/abrazo.jpg);background-position:50% 70%;--ky:30px;animation:kb 8s ease-out 0s both"></div></div>
<div class="vig"></div>{dust(20)}
<div class="nar" style="top:130px">{words('Primero llega <br> el que vive lejos.', .5, .13)}</div>
<div class="nar sm" style="top:1050px;left:330px;right:70px;text-align:right;font-size:54px">{words('Y yo ya sé que esta noche <br> <i>duerme</i> <i>conmigo.</i>', 2.3, .12)}</div>
<div class="stamp">CASA<b>Llegada</b>24 · DIC</div>
{clock('6:30 p. m.', 6, 30)}
{thread(1)}
''')

# 3 ---------------- SÁBANAS
p3css = '''
.bg3{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 60%,#2A2112,#0C0B09 72%)}
.stack{position:absolute;left:290px;top:860px;width:500px;z-index:10;animation:silIn 1s ease-out .2s both}
@keyframes silIn{from{opacity:0;transform:translateY(40px)}to{opacity:1;transform:none}}
.fold{height:62px;margin-top:-6px;border-radius:14px;background:linear-gradient(180deg,#FFFCF6,#EDE6D6);box-shadow:0 8px 18px rgba(0,0,0,.35),inset 0 -6px 0 rgba(143,112,48,.12);border:1px solid rgba(143,112,48,.25);position:relative}
.fold:after{content:"";position:absolute;left:14px;right:14px;top:10px;border-top:1.5px dashed rgba(143,112,48,.45)}
.rb{position:absolute;z-index:12;background:linear-gradient(90deg,#8F7030,#EBD7A0 35%,#C9AA5C 60%,#8F7030)}
.rbv{left:520px;top:850px;width:40px;height:220px;animation:rbOff .7s cubic-bezier(.6,0,.3,1) 1.5s forwards}
@keyframes rbOff{to{transform:translateY(900px);opacity:0}}
.bowS{position:absolute;left:450px;top:790px;width:180px;height:144px;z-index:13;animation:bowOff 1s cubic-bezier(.5,-.4,.5,1) 1.2s forwards}
@keyframes bowOff{0%{transform:none}30%{transform:scale(1.2) rotate(-8deg)}100%{transform:translateY(-800px) rotate(40deg) scale(.6);opacity:0}}
.sheet{position:absolute;left:170px;top:400px;width:740px;height:620px;z-index:11;border-radius:18px;transform-origin:50% 100%;
 background:linear-gradient(160deg,#FFFCF6 0%,#F5F0E4 40%,#EBE3D1 100%);box-shadow:0 30px 60px rgba(0,0,0,.5);
 animation:unfurl 1.3s cubic-bezier(.2,1.2,.3,1) 2.0s both,wave 3s ease-in-out 3.3s infinite alternate}
.sheet:before{content:"";position:absolute;inset:22px;border:2px solid rgba(201,170,92,.7);border-radius:10px}
.sheet:after{content:"";position:absolute;inset:34px;border:1px dashed rgba(201,170,92,.55);border-radius:6px}
.sheet .fl{position:absolute;inset:0;border-radius:18px;background:repeating-linear-gradient(100deg,rgba(143,112,48,0) 0 90px,rgba(143,112,48,.07) 120px,rgba(143,112,48,0) 150px)}
@keyframes unfurl{0%{opacity:0;transform:scaleY(.08) translateY(400px)}40%{opacity:1}100%{opacity:1;transform:none}}
@keyframes wave{from{transform:skewX(0) scaleY(1)}to{transform:skewX(-1.2deg) scaleY(.985)}}
.mono{position:absolute;left:50%;top:150px;width:180px;margin-left:-90px;opacity:0;animation:wIn .9s ease-out 3.0s both;filter:sepia(1) saturate(1.4) brightness(.85)}
.mtxt{position:absolute;left:0;right:0;top:380px;text-align:center;font:400 64px "Pinyon Script",cursive;color:#8F7030;opacity:0;animation:wIn .9s ease-out 3.4s both}
'''
bowS = bow.replace('class="bow"', 'class="bowS"').replace('id="gb"', 'id="gbs"').replace('url(#gb)', 'url(#gbs)')
pages['cama-03'] = dict(bgs=[], css=p3css, html=f'''
<div class="bg3"></div>{dust(24)}
<div class="stack"><div class="fold"></div><div class="fold"></div><div class="fold"></div><div class="fold"></div></div>
<div class="rb rbv"></div>{bowS}
<div class="sheet"><div class="fl"></div><img class="mono" src="assets/reel3/crown.png" alt=""><div class="mtxt">Para diciembre</div></div>
<div class="nar" style="top:110px">{words('Me ponen las sábanas buenas,', .5, .11)}</div>
<div class="nar sm" style="top:1080px;font-size:56px">{words('las que la abuela guarda <br> <i>solo</i> <i>para</i> <i>diciembre.</i>', 3.4, .12)}</div>
{clock('8:00 p. m.', 8, 0)}
{thread(2)}
''')

# 4 ---------------- MESA (reuse animated table, narrative text)
mesa_src = src[src.index('# =============== 3. MESA (animada) ==============='):src.index('# =============== 4. RECETA ===============')]
pg = {}
exec(mesa_src.replace("pages['nb-03-mesa']", "pg['m']"), dict(globals(), pg=pg, pages=pg, words=words, dust=dust))
m = pg['m']
mh = m['html'].replace(words('…y la mesa <br> se queda <i>pequeña.</i>', .3, .15), '')
mh = mh.replace('<div class="tx" style="top:110px"></div>', '')
pages['cama-04'] = dict(bgs=[], css=m['css'], html=mh + f'''
<div class="nar" style="top:120px">{words('Desde el cuarto <br> escucho las risas.', .4, .12)}</div>
<div class="nar sm" style="top:1100px;font-size:54px">{words('La mesa se quedó <i>pequeña</i> otra vez.', 3.2, .12)}</div>
{clock('9:00 p. m.', 9, 0)}
{thread(3)}
''')
pages['cama-04']['html'] = pages['cama-04']['html'].replace('<div class="foot3" style="animation:wIn .8s ease-out 4.6s both">(Siempre cabe uno más.)</div>', '')

# 5 ---------------- LINTERNA
p5css = '''
.dark{position:absolute;inset:0;z-index:20;background:radial-gradient(circle 260px at var(--x) var(--y),rgba(12,11,9,0) 0%,rgba(12,11,9,.15) 45%,rgba(8,7,5,.93) 100%);animation:sweep 3.4s ease-in-out .2s both,open 1.2s ease-out 3.6s forwards}
@property --x{syntax:'<length>';inherits:false;initial-value:540px}
@property --y{syntax:'<length>';inherits:false;initial-value:800px}
@keyframes sweep{0%{--x:150px;--y:500px}30%{--x:900px;--y:620px}60%{--x:300px;--y:900px}100%{--x:540px;--y:840px}}
@keyframes open{to{opacity:0}}
'''
pages['cama-05'] = dict(bgs=['assets/nochebuena/linterna.jpg'], css=p5css, html=f'''
<div class="ph" style="background-image:url(assets/nochebuena/linterna.jpg);animation:kbIn 8s linear 0s both"></div>
<div class="dark"></div><div class="vig" style="z-index:21"></div>{dust(16)}
{stars([(150,560,46,3.8,2.2),(940,520,40,4.1,2.6),(860,700,30,4.5,2.4)])}
<div class="nar" style="top:120px">{words('Los niños me convierten <br> en su <i>fuerte</i> <i>secreto.</i>', .5, .13)}</div>
{clock('11:00 p. m.', 11, 0)}
{thread(4)}
''')

# 6 ---------------- VIDEOLLAMADA
hearts = ''.join(f'<div class="hh" style="left:{x}px;width:{s}px;height:{s*.9:.0f}px;animation:hrise {d:.1f}s ease-out {t:.2f}s infinite">{HEART.format(c=c)}</div>'
                 for x, s, t, d, c in [(80, 50, 1.0, 3.0, '#EBD7A0'), (110, 36, 1.4, 3.4, '#C9AA5C'), (60, 30, 1.8, 2.8, '#FFF3CF'), (120, 44, 2.2, 3.2, '#EBD7A0'),
                                       (70, 32, 2.6, 3.0, '#C9AA5C'), (100, 56, 3.0, 3.6, '#EBD7A0'), (60, 38, 3.4, 3.1, '#FFF3CF'), (110, 30, 3.8, 2.9, '#C9AA5C')])
p6css = '''
.hh{position:absolute;top:500px;z-index:31;opacity:0;--hx:-30px;filter:drop-shadow(0 0 10px rgba(235,215,160,.7))}
@keyframes hrise{0%{opacity:0;transform:translate(0,0) scale(.4)}15%{opacity:1}100%{opacity:0;transform:translate(var(--hx),-480px) scale(1.1) rotate(12deg)}}
.glow{position:absolute;left:-10px;top:400px;width:260px;height:260px;border-radius:50%;z-index:29;background:radial-gradient(circle,rgba(255,243,207,.5),rgba(255,243,207,0) 70%);animation:gl 1.6s ease-in-out .8s infinite alternate both}
@keyframes gl{from{opacity:.3}to{opacity:1}}
'''
pages['cama-06'] = dict(bgs=['assets/nochebuena/llamada.jpg'], css=p6css, html=f'''
<div class="ph" style="background-image:url(assets/nochebuena/llamada.jpg);--kx:-20px;animation:kb 8s ease-out 0s both"></div>
<div class="vig"></div><div class="glow"></div>{hearts}{dust(14)}
<div class="nar" style="top:120px;font-size:56px">{words('A las 12, alguien llama desde lejos…', .4, .11)}</div>
<div class="nar" style="top:200px;font-size:56px">{words('…y por un momento, <i>estamos</i> <i>todos.</i>', 2.6, .12)}</div>
{clock('12:00 a. m.', 12, 0)}
{thread(5)}
''')

# 7 ---------------- DORMIDOS
zz = ''.join(f'<span class="z" style="left:{x}px;top:{y}px;font-size:{s}px;animation:zz 3s ease-out {t}s infinite">Z</span>' for x, y, s, t in
             [(720, 700, 70, 2.6), (780, 640, 54, 3.1), (830, 590, 40, 3.6), (280, 720, 60, 3.0), (230, 660, 44, 3.5)])
p7css = '''
.dim{position:absolute;inset:0;z-index:5;background:rgba(5,4,3,0);animation:dim 3s ease-in-out 2s forwards}
@keyframes dim{to{background:rgba(5,4,3,.3)}}
.z{position:absolute;z-index:31;font-family:"Cormorant Garamond",serif;font-style:italic;font-weight:600;color:#EBD7A0;text-shadow:0 0 20px rgba(235,215,160,.7);opacity:0}
@keyframes zz{0%{opacity:0;transform:translate(0,0) scale(.6)}30%{opacity:1}100%{opacity:0;transform:translate(60px,-160px) scale(1.2) rotate(-12deg)}}
.clk2 .lbl{display:inline-block;position:relative;width:118px;height:30px;overflow:hidden}
.clk2 .lbl span{position:absolute;left:0;top:0;opacity:0}
@keyframes dgs{0%,99%{opacity:1}100%{opacity:0}}
@keyframes keep{from{opacity:1}to{opacity:1}}
'''
dg = ['12:00', '12:01', '12:02', '12:03', '12:04', '12:05']
dspans = ''.join(f'<span style="animation:dgs .35s linear {.6+i*.35:.2f}s forwards{",keep 1s "+str(round(.6+i*.35+.35,2))+"s forwards" if i==len(dg)-1 else ""}">{d} a. m.</span>' for i, d in enumerate(dg))
clk7 = clock('X', 12, 5).replace('class="clk"', 'class="clk clk2"').replace('</svg>X</div>', f'</svg><span class="lbl" style="width:150px">{dspans}</span></div>')
pages['cama-07'] = dict(bgs=['assets/nochebuena/dormidos.jpg'], css=p7css, html=f'''
<div class="ph" style="background-image:url(assets/nochebuena/dormidos.jpg);--ky:-20px;animation:kb 8s ease-out 0s both"></div>
<div class="dim"></div><div class="vig"></div>{zz}{dust(12)}
<div class="nar" style="top:120px">{words('A las 12:05 caen rendidos.', 2.6, .12)}</div>
<div class="nar" style="top:200px">{words('Encima de mí, <i>como</i> <i>cada</i> <i>año.</i>', 3.6, .13)}</div>
{clk7}
{thread(6)}
''')

# 8 ---------------- 3 A.M.
p8css = '''
.bg8{position:absolute;inset:0;background:radial-gradient(ellipse at 70% 30%,#16140F 0%,#0A0907 70%)}
.win{position:absolute;left:640px;top:180px;width:300px;height:380px;z-index:4;border:6px solid #3A3220;border-radius:150px 150px 8px 8px;background:radial-gradient(circle at 60% 35%,#26261F,#0E0E0B 70%);box-shadow:inset 0 0 40px rgba(0,0,0,.8)}
.win:before{content:"";position:absolute;left:50%;top:0;bottom:0;width:6px;margin-left:-3px;background:#3A3220}
.win:after{content:"";position:absolute;left:0;right:0;top:55%;height:6px;background:#3A3220}
.mn{position:absolute;left:780px;top:250px;width:90px;height:90px;border-radius:50%;z-index:5;background:radial-gradient(circle at 40% 40%,#FFF8E2,#EBD7A0 65%);box-shadow:0 0 50px rgba(235,215,160,.6);animation:fadeIn 1.5s ease-out .3s both}
.beam{position:absolute;left:180px;top:300px;width:800px;height:900px;z-index:6;background:linear-gradient(200deg,rgba(235,215,160,.24),rgba(235,215,160,.04) 70%,rgba(235,215,160,0));
 clip-path:polygon(62% 0,92% 0,70% 100%,0 100%);animation:beamIn 2.4s ease-out .6s both,beamF 4s ease-in-out 3s infinite alternate}
@keyframes beamIn{from{opacity:0}to{opacity:1}}
@keyframes beamF{from{opacity:1}to{opacity:.75}}
.silw8{position:absolute;left:140px;top:900px;width:800px;z-index:8;animation:breath 3.2s ease-in-out 0s infinite alternate;transform-origin:50% 100%}
.silw8 img{width:100%;display:block}
@keyframes breath{from{transform:scaleY(1)}to{transform:scaleY(1.015)}}
.mote{position:absolute;width:5px;height:5px;border-radius:50%;background:#FFF3CF;z-index:7;opacity:0}
@keyframes mote{0%{opacity:0;transform:translate(0,0)}30%{opacity:.9}100%{opacity:0;transform:translate(var(--x),var(--y))}}
.z{position:absolute;z-index:31;font-family:"Cormorant Garamond",serif;font-style:italic;font-weight:600;color:#EBD7A0;text-shadow:0 0 20px rgba(235,215,160,.7);opacity:0}
@keyframes zz{0%{opacity:0;transform:translate(0,0) scale(.6)}30%{opacity:1}100%{opacity:0;transform:translate(60px,-160px) scale(1.2) rotate(-12deg)}}
'''
motes = ''.join(f'<i class="mote" style="left:{random.uniform(350,800):.0f}px;top:{random.uniform(420,1000):.0f}px;--x:{random.uniform(-60,60):.0f}px;--y:{random.uniform(-120,-30):.0f}px;animation:mote {random.uniform(3,5):.1f}s ease-in-out {random.uniform(0,4):.1f}s infinite"></i>' for _ in range(40))
z8 = ''.join(f'<span class="z" style="left:{x}px;top:{y}px;font-size:{s}px;animation:zz 3.4s ease-out {t}s infinite">Z</span>' for x, y, s, t in [(560, 860, 60, 2.0), (610, 800, 46, 2.6), (650, 750, 34, 3.2)])
pages['cama-08'] = dict(bgs=[], css=p8css, html=f'''
<div class="bg8"></div><div class="win"></div><div class="mn"></div><div class="beam"></div>{motes}
<div class="silw8"><img class="sil" src="{SIL}" alt="" style="filter:brightness(.12) sepia(.4) drop-shadow(0 0 2px #EBD7A0) drop-shadow(0 0 14px rgba(201,170,92,.45))"></div>
{z8}
<div class="nar" style="top:130px;left:70px;right:470px;text-align:left;font-size:58px">{words('Esta es mi <br> parte favorita:', .6, .12)}</div>
<div class="nar" style="top:600px;left:70px;right:470px;text-align:left;font-size:54px">{words('la casa duerme… <br> y <i>nadie</i> <i>quiere</i> <br> <i>levantarse.</i>', 2.4, .13)}</div>
{clock('3:00 a. m.', 3, 0)}
{thread(7)}
''')

# 9 ---------------- REVELACIÓN 7 A.M.
p9css = '''
.night{position:absolute;inset:0;background:#0A0907}
.dawn{position:absolute;inset:0;background:radial-gradient(ellipse 110% 70% at 50% 100%,#6B5426 0%,#3A2E16 35%,#14110B 70%);opacity:0;animation:fadeIn 2.6s ease-in-out .2s forwards}
.sun{position:absolute;left:50%;top:1100px;width:1200px;height:1200px;margin-left:-600px;border-radius:50%;background:radial-gradient(circle,rgba(255,236,190,.45),rgba(235,215,160,.1) 40%,rgba(235,215,160,0) 65%);z-index:2;animation:sunUp 4s ease-out .2s both}
@keyframes sunUp{from{transform:translateY(300px);opacity:0}to{transform:none;opacity:1}}
.mat{position:absolute;left:110px;top:640px;width:860px;z-index:10;animation:zoomL 8s ease-in-out 0s both}
.mat img{width:100%;display:block;filter:drop-shadow(0 40px 50px rgba(0,0,0,.6))}
.mat .s{position:absolute;inset:0;animation:silOut 2s ease-in-out 1.2s forwards}
.mat .c{position:absolute;left:0;top:0;opacity:0;animation:fadeIn 2s ease-in-out 1.2s forwards}
@keyframes silOut{to{opacity:0}}
@keyframes zoomL{from{transform:scale(.96)}to{transform:scale(1.04)}}
.sweep{position:absolute;left:110px;top:640px;width:860px;height:330px;z-index:12;background:linear-gradient(100deg,rgba(255,255,255,0) 35%,rgba(255,250,230,.5) 50%,rgba(255,255,255,0) 65%);background-size:300% 100%;background-position:100% 0;
 -webkit-mask:url(assets/nochebuena/sanremo-pt.png) center/100% 100% no-repeat;mask:url(assets/nochebuena/sanremo-pt.png) center/100% 100% no-repeat;animation:sw 1.6s ease-in-out 3.0s both}
@keyframes sw{from{background-position:100% 0}to{background-position:0 0}}
.tagI{position:absolute;left:0;right:0;top:1070px;text-align:center;z-index:30;animation:popIn .6s cubic-bezier(.2,1.5,.4,1) 4.2s both}
.tagI span{display:inline-block;padding:14px 32px;border:1.5px solid rgba(201,170,92,.85);border-radius:40px;font:700 22px Montserrat;letter-spacing:.3em;color:#EBD7A0;text-transform:uppercase;background:rgba(12,11,9,.55)}
'''
pages['cama-09'] = dict(bgs=[], css=p9css, html=f'''
<div class="night"></div><div class="dawn"></div><div class="sun"></div>{dust(28, 'rise', 3)}
<div class="mat"><img src="{SIL}" alt="" style="visibility:hidden"><img class="s sil" src="{SIL}" alt=""><img class="c" src="{SIL}" alt="San Remo Pillow top"></div>
<div class="sweep"></div>
<div class="nar" style="top:120px;font-size:64px">{words('Soy un <i>San</i> <i>Remo</i> <i>Pillow</i> <i>top</i> <br> de Imperia.', 1.6, .12)}</div>
<div class="nar" style="top:380px;font-size:60px">{words('Y el próximo 24… <br> <i>aquí</i> <i>voy</i> <i>a</i> <i>estar.</i>', 3.6, .13)}</div>
<div class="tagI"><span>Colchones Imperia</span></div>
{stars([(160,700,46,3.4,2.4),(930,680,40,3.9,2.8),(880,1000,30,4.4,2.2),(200,1010,34,4.8,3)])}
{clock('7:00 a. m.', 7, 0)}
{thread(8)}
''')

# 10 --------------- CIERRE
cierre_src = src[src.index('# =============== 10. CIERRE ==============='):src.index('titles = {')]
pg = {}
exec(cierre_src.replace("pages['nb-10-cierre']", "pg['c']"), dict(globals(), pg=pg, pages=pg))
c = pg['c']
ch = c['html']
ch = ch.replace('<div class="caps" style="top:290px;animation:wIn .8s ease-out 1.7s both">De nuestra familia a la tuya</div>',
                f'<div class="nar" style="top:240px;font-size:56px">{words("Que esta noche <i>tu</i> <i>casa</i> se llene.", 1.4, .11)}</div>')
ch = ch.replace("top:360px;font:italic 600 150px/1", "top:330px;font:italic 600 150px/1")
ch = ch.replace('<div class="sig">Familia Imperia</div>', f'<div class="sig">Familia Imperia</div><div class="nar" style="top:850px;font-size:44px;color:var(--hi)">{words("Del descanso nos encargamos nosotros.", 5.0, .09)}</div>')
pages['cama-10'] = dict(bgs=[], css=c['css'] + '.sig{top:650px!important}', html=ch + thread(9))

for k, p in pages.items():
    open(OUT + k + '.html', 'w').write(HEAD.format(title='La cama de la abuela · ' + k[-2:], css=p['css'] + THREAD_CSS, html=p['html'], T=T, bgs=str(p['bgs'])))
print('ok', len(pages))
