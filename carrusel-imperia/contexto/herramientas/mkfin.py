import random, math, sys
src = open('/tmp/claude-0/s/473072857870/scratchpad/mknb.py').read()
exec(src[:src.index('pages = {}')])
random.seed(31)
OUT = '/home/user/ebooks/carrusel-imperia/'
T = 24
FINAL = sys.argv[1] if len(sys.argv) > 1 else 'assets/fiestas/fixed/vac-s4.png'
H = HEAD.replace('height:1350px', 'height:1920px').replace('1420px', '1990px').replace('-1450px', '-2020px')
CROWN = 'assets/reel3/crown.png'
NOISE = "url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/><feColorMatrix values='0 0 0 0 .45 0 0 0 0 .38 0 0 0 0 .25 0 0 0 .22 0'/></filter><rect width='240' height='240' filter='url(%23n)'/></svg>\")"


def win(a, b, fade=.35):
    """keyframes-free visibility: element visible from a to b"""
    return f'animation:fadeIn {fade}s ease-out {a}s both,vOut {fade}s ease-in {b-fade}s forwards'


css = f'''
@keyframes vOut{{to{{opacity:0;visibility:hidden}}}}
.scene{{position:absolute;inset:0;overflow:hidden}}
.chip{{position:absolute;left:0;right:0;top:300px;text-align:center;z-index:70}}
.chip span{{display:inline-block;padding:12px 26px;border-radius:40px;font:700 21px Montserrat;letter-spacing:.32em;text-transform:uppercase}}
.nar{{position:absolute;left:70px;right:70px;text-align:center;z-index:70;font:500 66px/1.08 "Cormorant Garamond",serif}}
.nar i{{color:var(--dk)}}
/* ---------- A: paper ---------- */
.kraft{{position:absolute;inset:0;background:#E9DFCB;background-image:{NOISE},radial-gradient(ellipse at 50% 40%,#F4EDDF,#DCCFB4 85%)}}
.stage{{position:absolute;left:70px;top:560px;width:940px;height:960px;perspective:2200px;animation:bookIn 1.6s cubic-bezier(.3,.9,.3,1) .9s both}}
@keyframes bookIn{{from{{transform:translateX(-235px)}}to{{transform:none}}}}
.spread{{position:absolute;inset:0;transform-style:preserve-3d;transform:rotateX(14deg);transform-origin:50% 100%}}
.page{{position:absolute;top:0;bottom:0;width:470px;background:#FBF6EA;background-image:{NOISE};box-shadow:0 30px 60px rgba(70,50,20,.25)}}
.page.l{{left:0;border-radius:18px 0 0 18px;background-color:#F6F0E2;animation:pageL .8s ease-out 1.2s both}}
@keyframes pageL{{from{{opacity:0}}to{{opacity:1}}}}
.page.r{{left:470px;border-radius:0 18px 18px 0}}
.fold{{position:absolute;left:440px;width:60px;top:0;bottom:0;background:linear-gradient(90deg,rgba(0,0,0,0),rgba(90,70,30,.22),rgba(0,0,0,0));z-index:2;animation:fadeIn .6s ease-out 1.4s both}}
.cover{{position:absolute;left:470px;top:-6px;bottom:-6px;width:476px;z-index:40;transform-origin:0 50%;transform-style:preserve-3d;animation:coverOpen 1.4s cubic-bezier(.55,.05,.3,1) .9s forwards,vOut .2s linear 2.25s forwards}}
@keyframes coverOpen{{0%{{transform:rotateY(0)}}100%{{transform:rotateY(-178deg)}}}}
.cover .front,.cover .back{{position:absolute;inset:0;backface-visibility:hidden;border-radius:0 20px 20px 0}}
.cover .front{{background:linear-gradient(135deg,#1C1813,#0C0B09);border:3px solid #8F7030;box-shadow:0 30px 60px rgba(0,0,0,.4);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;color:var(--hi)}}
.cover .front img{{width:150px;margin-bottom:30px}}
.cover .front b{{font:500 74px/1 "Cormorant Garamond",serif;color:var(--iv)}}
.cover .front b i{{color:var(--hi)}}
.cover .front small{{margin-top:34px;font:700 20px Montserrat;letter-spacing:.35em}}
.cover .back{{transform:rotateY(180deg);background:#F6F0E2;background-image:{NOISE};border-radius:20px 0 0 20px}}
.pop{{position:absolute;transform-origin:50% 100%;animation:popUp .8s cubic-bezier(.25,1.5,.4,1) both;z-index:10}}
@keyframes popUp{{0%{{opacity:0;transform:rotateX(-90deg)}}1%{{opacity:1}}100%{{opacity:1;transform:none}}}}
.cut{{filter:drop-shadow(0 6px 0 rgba(120,95,55,.25)) drop-shadow(0 14px 18px rgba(70,50,20,.25))}}
.ppr{{background-color:#FFFCF4;background-image:{NOISE}}}
.wall{{left:70px;top:90px;width:800px;height:470px;border-radius:12px;background-color:#EADCC2}}
.window{{position:absolute;left:470px;top:60px;width:240px;height:280px;border-radius:120px 120px 8px 8px;background:#1F1B14;overflow:hidden}}
.window i{{position:absolute;left:130px;top:60px;width:70px;height:70px;border-radius:50%;background:#FFF4D6;box-shadow:-18px 0 0 0 #1F1B14 inset}}
.window b{{position:absolute;width:6px;height:6px;border-radius:50%;background:#EBD7A0}}
.pclock{{position:absolute;left:110px;top:70px;width:200px;height:200px;border-radius:50%;background:#FFFCF4;border:6px solid #8F7030;display:flex;align-items:flex-end;justify-content:center;padding-bottom:30px;font:700 30px Montserrat;color:#1A1712}}
.pclock .h,.pclock .m{{position:absolute;left:97px;bottom:94px;width:6px;border-radius:3px;background:#1A1712;transform-origin:50% 100%}}
.pclock .h{{height:52px;transform:rotate(-8deg)}}
.pclock .m{{height:78px;animation:mtick 3s steps(3) 2.4s both}}
@keyframes mtick{{from{{transform:rotate(-30deg)}}to{{transform:rotate(-12deg)}}}}
.garl{{position:absolute;left:0;right:0;top:4px;height:60px}}
.garl i{{position:absolute;top:0;width:0;height:0;border-left:22px solid transparent;border-right:22px solid transparent;border-top:44px solid #C9AA5C;transform-origin:50% 0;animation:sway 1.6s ease-in-out infinite alternate}}
@keyframes sway{{from{{transform:rotate(-8deg)}}to{{transform:rotate(8deg)}}}}
.pbed{{left:150px;top:470px;width:640px;height:300px}}
.pbed .hb{{position:absolute;left:30px;top:0;width:580px;height:170px;border-radius:30px 30px 0 0;background:#8F7030}}
.pbed .mt{{position:absolute;left:0;top:150px;width:640px;height:110px;border-radius:14px;background-color:#FFFCF4;background-image:{NOISE}}}
.pbed .bl{{position:absolute;left:300px;top:130px;width:340px;height:90px;border-radius:14px 14px 40px 14px;background:#E3C77F}}
.pbed .lb{{position:absolute;left:60px;top:190px;width:80px;height:46px;border-radius:4px;background:#1A1712;border:3px solid #C9AA5C}}
.pbed .lg{{position:absolute;left:30px;top:255px;width:30px;height:45px;background:#6E5523}} .pbed .lg2{{left:580px}}
.fig{{position:absolute;bottom:0}}
.fig .hd{{position:absolute;border-radius:50%}}
.fig .bd{{position:absolute;border-radius:60px 60px 10px 10px}}
.star2{{position:absolute;width:44px;height:44px;transform-origin:50% -120px;animation:sway 2s ease-in-out infinite alternate}}
.star2:before{{content:"";position:absolute;left:21px;top:-120px;width:2px;height:120px;background:rgba(120,95,55,.5)}}
.crumple{{position:absolute;inset:0;z-index:60;pointer-events:none;background:radial-gradient(circle at 50% 54%,rgba(12,11,9,0) 0,rgba(12,11,9,.85) 60%);opacity:0;animation:fadeIn .5s ease-in 4.85s forwards}}
.crush{{animation:crush .75s cubic-bezier(.6,0,.4,1) 4.9s forwards}}
@keyframes crush{{0%{{transform:none;filter:none}}100%{{transform:scale(.05) rotate(420deg);filter:brightness(.6)}}}}
/* ---------- B: gold line ---------- */
.black{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 50%,#1C170F,#0A0907 72%)}}
.lart{{position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:20}}
.lart .s{{fill:none;stroke:#EBD7A0;stroke-width:5;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1600;stroke-dashoffset:1600;filter:drop-shadow(0 0 8px rgba(235,215,160,.55))}}
@keyframes draw{{to{{stroke-dashoffset:0}}}}
.lart .hand{{transform-box:view-box}}
.grape{{position:absolute;width:62px;height:62px;border-radius:50%;z-index:25;background:radial-gradient(circle at 35% 30%,#FFF6DA,#EBD7A0 35%,#B8964A 75%);box-shadow:0 0 18px rgba(235,215,160,.6)}}
.cnt{{position:absolute;left:0;right:0;top:1480px;text-align:center;z-index:30;font:600 150px/1 "Cormorant Garamond",serif;color:var(--hi);height:160px}}
.cnt span{{position:absolute;left:0;right:0;opacity:0}}
@keyframes blink1{{0%{{opacity:0;transform:scale(1.6)}}20%{{opacity:1;transform:none}}85%{{opacity:1}}100%{{opacity:0}}}}
@keyframes stay{{0%{{opacity:0;transform:scale(1.6)}}100%{{opacity:1;transform:none}}}}
.portal{{position:absolute;left:540px;top:960px;width:40px;height:40px;margin:-20px;border-radius:50%;border:6px solid #EBD7A0;box-shadow:0 0 40px #EBD7A0,inset 0 0 40px #EBD7A0;z-index:80;opacity:0;animation:portal 1s cubic-bezier(.6,0,.3,1) 10.0s forwards}}
@keyframes portal{{0%{{opacity:0;transform:scale(0)}}15%{{opacity:1}}85%{{opacity:1}}100%{{opacity:0;transform:scale(70)}}}}
/* ---------- C: polaroids ---------- */
.sceneC{{clip-path:circle(0px at 540px 960px);animation:openC 1s cubic-bezier(.6,0,.3,1) 10.0s forwards}}
@keyframes openC{{to{{clip-path:circle(1300px at 540px 960px)}}}}
.warm{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 40%,#2B2214,#0C0B09 75%)}}
.bok{{position:absolute;border-radius:50%;background:radial-gradient(circle,rgba(235,215,160,.35),rgba(235,215,160,0) 70%);animation:tw 3s ease-in-out infinite}}
.pola{{position:absolute;width:360px;padding:18px 18px 70px;background:#FFFDF8;box-shadow:0 24px 50px rgba(0,0,0,.55);z-index:30}}
.pola .im{{width:324px;height:380px;background-size:cover;background-position:50% 35%;animation:dev 1.6s ease-out both}}
@keyframes dev{{from{{filter:brightness(.12) saturate(0) contrast(.8)}}to{{filter:none}}}}
.pola b{{position:absolute;left:0;right:0;bottom:16px;text-align:center;font:italic 600 40px "Cormorant Garamond",serif;color:#1A1712}}
@keyframes flyIn{{from{{transform:translate(var(--fx),var(--fy)) rotate(var(--fr0)) scale(1.4);opacity:0}}to{{transform:rotate(var(--r));opacity:1}}}}
@keyframes gather{{to{{transform:translate(var(--gx),var(--gy)) rotate(0) scale(2.6);opacity:0}}}}
.flash{{position:absolute;inset:0;z-index:95;background:#FFF8E6;opacity:0}}
@keyframes flash{{0%{{opacity:0}}20%{{opacity:1}}100%{{opacity:0}}}}
/* ---------- D: real ---------- */
.cd{{position:absolute;left:0;right:0;top:640px;text-align:center;z-index:30;font:600 520px/1 "Cormorant Garamond",serif;color:var(--hi);opacity:0;text-shadow:0 0 60px rgba(235,215,160,.5)}}
@keyframes cdk{{0%{{opacity:0;transform:scale(1.8);filter:blur(10px)}}25%{{opacity:1;transform:none;filter:none}}75%{{opacity:1;transform:scale(.92)}}100%{{opacity:0;transform:scale(.6)}}}}
.ring{{position:absolute;left:540px;top:960px;width:600px;height:600px;margin:-300px;border-radius:50%;border:3px solid rgba(235,215,160,.7);z-index:20;opacity:0}}
@keyframes ring{{0%{{opacity:.9;transform:scale(.3)}}100%{{opacity:0;transform:scale(1.6)}}}}
.final{{position:absolute;inset:0;background-size:cover;background-position:50% 40%;animation:fadeIn .2s ease-out 17.6s both,kbF 6.4s ease-out 17.6s both}}
@keyframes kbF{{from{{transform:scale(1.18)}}to{{transform:scale(1.02)}}}}
.vigD{{position:absolute;inset:0;z-index:5;background:linear-gradient(180deg,rgba(12,11,9,.88) 0%,rgba(12,11,9,.45) 24%,rgba(12,11,9,0) 40%,rgba(12,11,9,0) 62%,rgba(12,11,9,.85) 86%,rgba(12,11,9,.95) 100%);animation:fadeIn .4s ease-out 17.6s both}}
.cf{{position:absolute;left:540px;top:1000px;z-index:40;border-radius:2px;opacity:0;animation:conf var(--d) cubic-bezier(.15,.7,.35,1) var(--t) forwards}}
@keyframes conf{{0%{{opacity:1;transform:translate(0,0) rotate(0)}}45%{{opacity:1;transform:translate(var(--x),var(--y)) rotate(var(--r))}}100%{{opacity:0;transform:translate(calc(var(--x)*1.2),calc(var(--y) + 900px)) rotate(calc(var(--r)*2.5))}}}}
.feliz{{position:absolute;left:0;right:0;top:250px;text-align:center;z-index:50;font:500 150px/1 "Cormorant Garamond",serif;color:var(--iv);text-shadow:0 6px 40px rgba(0,0,0,.6)}}
.feliz i{{color:var(--hi)}}
.endl{{position:absolute;left:80px;right:80px;top:1460px;text-align:center;z-index:50;font:500 58px/1.1 "Cormorant Garamond",serif;color:var(--iv);text-shadow:0 4px 26px rgba(0,0,0,.85)}}
.endl i{{color:var(--hi)}}
.pill2{{position:absolute;left:0;right:0;top:1700px;text-align:center;z-index:50;animation:wIn .8s ease-out 21.6s both}}
.pill2 span{{display:inline-flex;gap:12px;align-items:center;padding:14px 28px;border-radius:40px;border:1.5px solid rgba(201,170,92,.85);background:rgba(12,11,9,.6);font:600 22px Montserrat;color:var(--iv)}}
.pill2 b{{color:var(--hi)}}
'''

# ---------- A: paper ----------
garl = ''.join(f'<i style="left:{20+k*62}px;border-top-color:{["#C9AA5C","#FFFCF4","#1A1712"][k%3]};animation-delay:{-k*.2:.1f}s"></i>' for k in range(13))
stars_a = ''.join(f'<div class="star2" style="left:{x}px;top:{y}px;animation-delay:{d}s">{STAR.replace("#FFF3CF", "#C9AA5C")}</div>' for x, y, d in [(120, 260, -.3), (820, 230, -.9), (650, 300, -.5)])


def fig(x, w, h, head, body, hc, delay):
    return (f'<div class="pop cut fig" style="left:{x}px;top:{770-h}px;width:{w}px;height:{h}px;animation-delay:{delay}s">'
            f'<div class="hd ppr" style="left:{(w-head)/2:.0f}px;top:0;width:{head}px;height:{head}px;background-color:{hc}"></div>'
            f'<div class="bd ppr" style="left:0;top:{head-6}px;width:{w}px;height:{h-head+6}px;background-color:{body}"></div></div>')


sceneA = f'''<div class="scene" style="animation:vOut .3s ease-in 5.45s forwards">
<div class="kraft"></div>
<div class="crush" style="position:absolute;inset:0;transform-origin:540px 1040px">
<div class="stage"><div class="spread">
<div class="page l"></div><div class="page r"></div><div class="fold"></div>
<div class="pop cut ppr wall" style="animation-delay:1.9s">
<div class="garl">{garl}</div>
<div class="window"><i></i>{"".join(f'<b style="left:{random.randint(20,200)}px;top:{random.randint(20,230)}px"></b>' for _ in range(9))}</div>
<div class="pclock"><span class="h"></span><span class="m"></span>11:57</div>
</div>
<div class="pop cut pbed" style="animation-delay:2.2s"><div class="hb"></div><div class="mt"></div><div class="bl"></div><div class="lb"></div><div class="lg"></div><div class="lg lg2"></div></div>
{fig(230, 120, 300, 90, "#8F7030", "#E8C9A0", 2.55)}
{fig(560, 130, 320, 92, "#1A1712", "#D9B48C", 2.7)}
{fig(420, 92, 210, 74, "#C9AA5C", "#F0D3AE", 2.85)}
<div class="cover"><div class="front"><img src="{CROWN}" alt=""><b>Todos los <br><i>universos</i></b><small>31 · 12 · 2026</small></div><div class="back"></div></div>
</div></div>
{stars_a}
</div>
<div class="crumple"></div>
<div class="chip"><span style="background:#1A1712;color:#EBD7A0">Universo 01 · Papel</span></div>
<div class="nar" style="top:390px;color:#1A1712">{words("En el universo de papel…", .5, .1)}</div>
<div class="nar" style="top:1590px;color:#1A1712">{words("…todos <i>volvimos</i> <i>a</i> <i>casa.</i>", 3.0, .12)}</div>
</div>'''

# ---------- B: line art ----------
d = 5.6
paths = [
    ('M260 1240 V1060 Q260 1030 290 1030 H790 Q820 1030 820 1060 V1240', 0),            # headboard
    ('M190 1240 H890 V1350 H190 Z', .25),                                               # mattress
    ('M230 1350 V1410 M850 1350 V1410', .45),                                           # legs
    ('M560 1250 Q700 1225 890 1260 V1330 Q720 1300 560 1330 Z', .55),                    # blanket
    ('M240 1290 h80 v40 h-80 z', .7),                                                    # label
    ('M380 1240 C380 1150 470 1150 470 1240', .8), ('M425 1110 m-42 0 a42 42 0 1 0 84 0 a42 42 0 1 0 -84 0', .8),   # adult 1
    ('M600 1240 C600 1140 700 1140 700 1240', .95), ('M650 1095 m-46 0 a46 46 0 1 0 92 0 a46 46 0 1 0 -92 0', .95),  # adult 2
    ('M500 1240 C500 1185 560 1185 560 1240', 1.1), ('M530 1158 m-30 0 a30 30 0 1 0 60 0 a30 30 0 1 0 -60 0', 1.1),   # child
    ('M700 560 h220 v280 h-220 z M810 560 v280 M700 700 h220', 1.2),                     # window
    ('M300 700 m-120 0 a120 120 0 1 0 240 0 a120 120 0 1 0 -240 0', 1.3),               # clock
    ('M300 590 v14 M300 796 v14 M190 700 h14 M396 700 h14', 1.5),
    ('M290 1470 Q540 1560 790 1470', 1.6),                                               # plate
]
svgB = ''.join(f'<path class="s" d="{p}" style="animation:draw 1.1s ease-in-out {d+t:.2f}s forwards"/>' for p, t in paths)
svgB += (f'<circle cx="868" cy="610" r="26" fill="#FFF4D6" style="filter:drop-shadow(0 0 14px #EBD7A0);animation:fadeIn .6s ease-out {d+1.8:.1f}s both"/>'
         f'<g style="transform-origin:300px 700px;animation:spinH 4s cubic-bezier(.3,0,.2,1) {d+1.6:.1f}s both"><line x1="300" y1="700" x2="300" y2="640" stroke="#EBD7A0" stroke-width="7" stroke-linecap="round"/></g>'
         f'<g style="transform-origin:300px 700px;animation:spinM 4s cubic-bezier(.3,0,.2,1) {d+1.6:.1f}s both"><line x1="300" y1="700" x2="300" y2="608" stroke="#EBD7A0" stroke-width="4" stroke-linecap="round"/></g>'
         f'<text x="300" y="900" text-anchor="middle" fill="#EBD7A0" style="font:700 34px Montserrat;letter-spacing:.1em;animation:fadeIn .6s ease-out {d+2:.1f}s both">11:58</text>')
css += '@keyframes spinH{from{transform:rotate(-40deg)}to{transform:rotate(-6deg)}}@keyframes spinM{from{transform:rotate(-720deg)}to{transform:rotate(-12deg)}}'
grapes = ''
cnt = ''
g0 = 7.4
for k in range(12):
    row, col = divmod(k, 6)
    x = 330 + col * 76 + row * 38; y = 1395 - row * 58
    tt = g0 + k * .2
    grapes += f'<div class="grape" style="left:{x}px;top:{y}px;animation:popIn .35s cubic-bezier(.2,1.6,.4,1) {tt:.2f}s both"></div>'
    an = f'blink1 .2s linear {tt:.2f}s forwards' if k < 11 else f'stay .3s ease-out {tt:.2f}s forwards'
    cnt += f'<span style="animation:{an}">{k+1}</span>'
sceneB = f'''<div class="scene" style="{win(5.4, 11.0, .3)}">
<div class="black"></div>{dust(18)}
<svg class="lart" viewBox="0 0 1080 1920">{svgB}</svg>
{grapes}
<div class="cnt" style="top:1600px">{cnt}</div>
<div class="chip" style="animation:wIn .7s ease-out 5.7s both"><span style="border:1.5px solid #C9AA5C;color:#EBD7A0">Universo 02 · Trazo dorado</span></div>
<div class="nar" style="top:390px;color:var(--iv)">{words("…pedimos <i>doce</i> <i>deseos</i> <br> en la misma cama…", 6.2, .1)}</div>
<div class="portal"></div>
</div>'''

# ---------- C: polaroids ----------
fotos = [('fiestas/fixed/cam-s4.png', 'Risas'), ('navidad/fixed/m-s2.png', 'Pijamadas'), ('fiestas/fixed/vac-s3.png', 'Domingos'),
         ('navidad/fixed/v-s3.png', 'Calma'), ('fiestas/fixed/cam-s2.png', 'Sí, ese'), ('navidad/fixed/s-s4.png', 'Siestas'),
         ('fiestas/fixed/val-portada.png', 'Sueños'), ('fiestas/fixed/hue-s4.png', 'Visitas')]
pos = [(70, 520, -9), (650, 500, 7), (360, 620, 3), (80, 1040, 6), (640, 1000, -6), (370, 1150, -2), (110, 1480, -7), (620, 1450, 8)]
polas = ''
for k, ((f, cap), (x, y, r)) in enumerate(zip(fotos, pos)):
    t = 10.6 + k * .32
    fx = random.choice([-900, 900]); fy = random.randint(-600, 600)
    gx = 540 - (x + 198); gy = 960 - (y + 234)
    polas += (f'<div class="pola" style="left:{x}px;top:{y}px;--fx:{fx}px;--fy:{fy}px;--fr0:{random.randint(-60,60)}deg;--r:{r}deg;--gx:{gx}px;--gy:{gy}px;'
              f'transform:rotate({r}deg);animation:flyIn .7s cubic-bezier(.2,.9,.3,1) {t:.2f}s both,gather .6s cubic-bezier(.6,0,.4,1) {15.0 + (7-k)*.03:.2f}s forwards">'
              f'<div class="im" style="background-image:url(assets/{f});animation-delay:{t+.5:.2f}s"></div><b>{cap}</b></div>')
boks = ''.join(f'<i class="bok" style="left:{random.randint(0,1000)}px;top:{random.randint(300,1800)}px;width:{(s:=random.randint(60,180))}px;height:{s}px;animation-delay:{-random.random()*3:.1f}s"></i>' for _ in range(14))
sceneC = f'''<div class="scene sceneC" style="z-index:5">
<div class="warm"></div>{boks}
{polas}
<div class="chip" style="animation:wIn .7s ease-out 10.5s both"><span style="background:#C9AA5C;color:#1A1712">Universo 03 · Recuerdos</span></div>
<div class="nar" style="top:385px;font-size:54px;color:var(--iv);z-index:90">{words("…y guardamos lo mejor de <i>2026.</i>", 12.6, .1)}</div>
<div class="flash" style="animation:flash .6s ease-out 15.3s both"></div>
</div>'''

# ---------- D: real ----------
cds = ''.join(f'<div class="cd" style="animation:cdk .74s ease-out {15.6 + i*.72:.2f}s both">{n}</div><div class="ring" style="animation:ring .7s ease-out {15.6 + i*.72:.2f}s both"></div>' for i, n in enumerate([3, 2, 1]))
conf = ''
for k in range(130):
    a = random.uniform(0, 2 * math.pi); sp = random.uniform(250, 900)
    w = random.choice([10, 12, 14]); hgt = random.choice([20, 26, 10])
    col = random.choice(['#EBD7A0', '#C9AA5C', '#FFF8E6', '#FFFFFF', '#8F7030'])
    conf += (f'<i class="cf" style="width:{w}px;height:{hgt}px;background:{col};--x:{math.cos(a)*sp:.0f}px;--y:{math.sin(a)*sp - 250:.0f}px;'
             f'--r:{random.randint(-500,500)}deg;--d:{random.uniform(2.6,4.2):.1f}s;--t:{17.6 + random.uniform(0,.25):.2f}s"></i>')
sceneD = f'''<div class="scene" style="z-index:6;animation:fadeIn .01s linear 15.5s both">
<div class="black"></div>
{cds}
<div class="final" style="background-image:url({FINAL})"></div><div class="vigD"></div>
{conf}
<div class="feliz">{letters("¡Feliz", 17.8, .06)} <i>{letters("2027!", 18.2, .08)}</i></div>
<div class="endl">{words("En todos los universos, <br> el mejor año <i>empieza</i> <i>en</i> <i>casa.</i>", 19.4, .11)}</div>
<img src="assets/logo.png" alt="" style="position:absolute;left:50%;top:1610px;width:240px;margin-left:-120px;z-index:50;animation:wIn .8s ease-out 21.2s both">
<div class="pill2"><span><svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="#EBD7A0" stroke-width="1.7" stroke-linejoin="round"><path d="M3 9l1.5-5h15L21 9M3 9v11h18V9M3 9c0 1.7 1.3 3 3 3s3-1.3 3-3c0 1.7 1.3 3 3 3s3-1.3 3-3c0 1.7 1.3 3 3 3s3-1.3 3-3M9 20v-5h6v5"/></svg><span><b>¡Llegamos a donde estés!</b> En tiendas aliadas a nivel nacional.</span></span></div>
<div class="rif" style="top:1800px;animation:fadeIn .8s ease-out 21.8s both">{RIF}</div>
<div class="flash" style="animation:flash .5s ease-out 17.55s both"></div>
</div>'''

top_logo = f'<img src="assets/logo-dark.png" alt="" style="position:absolute;left:50%;top:150px;width:240px;margin-left:-120px;z-index:90;animation:vOut .3s ease-in 5.1s forwards">'
html = sceneA + sceneB + sceneC + sceneD + top_logo
open(OUT + 'reel-31-dic.html', 'w').write(H.format(title='Reel 31 dic · Todos los universos', css=css, html=html, T=T,
                                                   bgs=str([FINAL] + ['assets/' + f for f, _ in fotos])).replace('<div class="frame"></div>', ''))
print('ok')
