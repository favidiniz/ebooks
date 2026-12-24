import random, math
OUT = '/home/user/ebooks/carrusel-imperia/'
RIF = 'RIF J-50441309-6'
random.seed(24)

HEAD = '''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=1080">
<title>{title}</title>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500;1,600&family=Montserrat:wght@500;600;700;800&family=Caveat:wght@500;700&family=Pinyon+Script&display=swap" rel="stylesheet">
<style>
:root{{--gold:#C9AA5C;--hi:#EBD7A0;--dk:#8F7030;--iv:#FBF8F1;--ink:#1A1712}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{background:#0C0B09}}
#st{{position:relative;width:1080px;height:1350px;overflow:hidden;background:#0C0B09;font-family:Montserrat,sans-serif;color:var(--iv)}}
.abs{{position:absolute}}
.ph{{position:absolute;inset:0;background-size:cover;background-position:center}}
.vig{{position:absolute;inset:0;pointer-events:none;background:linear-gradient(180deg,rgba(12,11,9,.82) 0%,rgba(12,11,9,.35) 22%,rgba(12,11,9,0) 38%,rgba(12,11,9,0) 70%,rgba(12,11,9,.7) 100%)}}
.frame{{position:absolute;inset:26px;z-index:60;border:1.5px solid rgba(201,170,92,.5);border-radius:22px;pointer-events:none}}
.tx{{position:absolute;left:70px;right:70px;text-align:center;z-index:30;font:500 78px/1.06 "Cormorant Garamond",serif;color:var(--iv);text-shadow:0 4px 28px rgba(0,0,0,.75)}}
.tx i{{color:var(--hi)}}
.tx.sm{{font-size:62px}}
.caps{{position:absolute;left:0;right:0;text-align:center;z-index:30;font:700 22px Montserrat;letter-spacing:.4em;padding-left:.4em;text-transform:uppercase;color:var(--hi);text-shadow:0 2px 12px rgba(0,0,0,.8)}}
.w{{display:inline-block}}
.l{{display:inline-block}}
@keyframes wIn{{from{{opacity:0;transform:translateY(34px);filter:blur(8px)}}to{{opacity:1;transform:none;filter:blur(0)}}}}
@keyframes letIn{{from{{opacity:0;transform:translateY(70px) rotate(6deg);filter:blur(10px)}}to{{opacity:1;transform:none;filter:blur(0)}}}}
@keyframes fadeIn{{from{{opacity:0}}to{{opacity:1}}}}
@keyframes popIn{{0%{{opacity:0;transform:scale(0)}}70%{{opacity:1;transform:scale(1.15)}}100%{{opacity:1;transform:scale(1)}}}}
@keyframes kb{{from{{transform:scale(1.14) translate(var(--kx,0),var(--ky,0))}}to{{transform:scale(1.0) translate(0,0)}}}}
@keyframes kbIn{{from{{transform:scale(1.0)}}to{{transform:scale(1.12)}}}}
.dust{{position:absolute;top:-30px;border-radius:50%;z-index:25;background:radial-gradient(circle,#FFF3CF 0%,#EBD7A0 40%,rgba(201,170,92,0) 72%)}}
@keyframes fall{{from{{transform:translate(0,0)}}to{{transform:translate(var(--x),1420px)}}}}
@keyframes rise{{from{{transform:translate(0,0)}}to{{transform:translate(var(--x),-1450px)}}}}
@keyframes tw{{0%,100%{{opacity:.25}}50%{{opacity:1}}}}
.star{{position:absolute;z-index:31}}
@keyframes spk{{0%,100%{{transform:scale(0) rotate(0);opacity:0}}50%{{transform:scale(1) rotate(45deg);opacity:1}}}}
.logo{{position:absolute;left:50%;z-index:40}}
.rif{{position:absolute;left:0;right:0;text-align:center;z-index:40;font:600 17px Montserrat;letter-spacing:.3em;color:rgba(251,248,241,.65)}}
{css}
</style></head><body><div id="st">
{html}
<div class="frame"></div>
</div>
<script>
window.__ready=document.fonts.ready.then(()=>Promise.all([...document.images].map(i=>i.decode().catch(()=>0))).then(()=>Promise.all({bgs}.map(s=>new Promise(r=>{{const i=new Image();i.onload=r;i.onerror=r;i.src=s;}})))));
window.__seek=t=>{{document.getAnimations().forEach(a=>{{a.pause();a.currentTime=t*1000;}});}};
if(!/render/.test(location.search)){{const t0=performance.now();(function loop(){{__seek(((performance.now()-t0)/1000)%{T});requestAnimationFrame(loop)}})();}}
</script></body></html>'''

STAR = '<svg viewBox="0 0 60 60" width="100%" height="100%"><path d="M30 0 C32 22 38 28 60 30 C38 32 32 38 30 60 C28 38 22 32 0 30 C22 28 28 22 30 0Z" fill="#FFF3CF"/></svg>'
HEART = '<svg viewBox="0 0 100 90" width="100%" height="100%"><path d="M50 88 C20 66 0 48 0 26 C0 10 12 0 26 0 C37 0 45 6 50 15 C55 6 63 0 74 0 C88 0 100 10 100 26 C100 48 80 66 50 88Z" fill="{c}"/></svg>'


def words(txt, t0, step=.13, anim='wIn', dur=.75):
    out = []; i = 0
    for tok in txt.split(' '):
        if tok == '<br>':
            out.append('<br>'); continue
        out.append(f'<span class="w" style="animation:{anim} {dur}s cubic-bezier(.2,.8,.2,1) {t0+i*step:.2f}s both">{tok}</span>')
        i += 1
    return ' '.join(out)


def letters(txt, t0, step=.06, anim='letIn', dur=.85):
    s = []
    for i, c in enumerate(txt):
        if c == ' ':
            s.append(' '); continue
        s.append(f'<span class="l" style="animation:{anim} {dur}s cubic-bezier(.15,.9,.25,1) {t0+i*step:.2f}s both">{c}</span>')
    return ''.join(s)


def dust(n, mode='fall', z=25):
    s = []
    for _ in range(n):
        x = random.uniform(30, 1050); sz = random.uniform(5, 14); dur = random.uniform(7, 13)
        dl = -random.uniform(0, dur); dx = random.uniform(-90, 90)
        top = '-30px' if mode == 'fall' else '1380px'
        s.append(f'<i class="dust" style="left:{x:.0f}px;top:{top};width:{sz:.0f}px;height:{sz:.0f}px;--x:{dx:.0f}px;z-index:{z};'
                 f'animation:{mode} {dur:.1f}s linear {dl:.1f}s infinite,tw {random.uniform(1.2,2.6):.1f}s ease-in-out {-random.uniform(0,2):.1f}s infinite"></i>')
    return ''.join(s)


def stars(pts):
    return ''.join(f'<div class="star" style="left:{x-s//2}px;top:{y-s//2}px;width:{s}px;height:{s}px;animation:spk {d}s ease-in-out {t}s infinite">{STAR}</div>'
                   for x, y, s, t, d in pts)


def logo(top, w=300, t=0.2, src='assets/logo.png'):
    return f'<img class="logo" src="{src}" style="top:{top}px;width:{w}px;margin-left:-{w//2}px;animation:wIn .9s ease-out {t}s both">'


pages = {}

# =============== 1. PORTADA ===============
houses = []
random.seed(3)
x = -20
k = 0
while x < 1100:
    w = random.randint(150, 230); h = random.randint(260, 420)
    roof = random.choice([True, True, False])
    wins = []
    for r in range(3 if h > 360 else 2):
        for c in range(2):
            wx = x + 30 + c * (w - 90) // 1 if False else x + 28 + c * (w - 84)
            wy = 1350 - h + 50 + r * 90
            delay = 1.6 + k * .18 + random.uniform(0, .5)
            wins.append(f'<rect x="{wx}" y="{wy}" width="32" height="44" rx="3" class="win" style="animation:winOn .5s steps(2) {delay:.2f}s both,winFlick {random.uniform(2.5,4):.1f}s ease-in-out {delay+.6:.2f}s infinite alternate"/>')
            k += 1
    rp = f'<path d="M{x-8},{1350-h} L{x+w/2},{1350-h-80} L{x+w+8},{1350-h}Z" fill="#14120D"/>' if roof else ''
    houses.append(f'{rp}<rect x="{x}" y="{1350-h}" width="{w}" height="{h}" fill="#14120D"/>' + ''.join(wins))
    x += w + random.randint(6, 30)
random.seed(24)
bulbs = []
for i in range(17):
    bx = 30 + i * 64
    by = 92 + 34 * math.sin(i / 16 * math.pi) if False else 70 + 40 * (1 - ((i - 8) / 8) ** 2)
    bulbs.append(f'<circle cx="{bx}" cy="{by:.0f}" r="9" fill="#FFE9B0" style="filter:drop-shadow(0 0 10px #EBD7A0);animation:bulb 1.6s ease-in-out {-(i%4)*.4:.1f}s infinite alternate"/>')
cover_css = '''
.sky{position:absolute;inset:0;background:radial-gradient(ellipse 120% 70% at 50% 100%,#2A2112 0%,#14110B 45%,#0C0B09 80%)}
.moon{position:absolute;left:760px;top:250px;width:120px;height:120px;border-radius:50%;background:radial-gradient(circle at 40% 40%,#FFF8E2,#EBD7A0 60%,#C9AA5C);box-shadow:0 0 80px rgba(235,215,160,.55);animation:fadeIn 2s ease-out .2s both,moonUp 7s ease-out 0s both}
@keyframes moonUp{from{transform:translateY(60px)}to{transform:none}}
.town{position:absolute;left:0;top:0;width:1080px;height:1350px;z-index:5}
.win{fill:#FFD98A;filter:drop-shadow(0 0 12px rgba(255,200,100,.9))}
@keyframes winOn{from{opacity:0}to{opacity:1}}
@keyframes winFlick{from{opacity:1}to{opacity:.8}}
.lights{position:absolute;left:0;top:0;width:1080px;height:200px;z-index:35}
@keyframes bulb{from{opacity:.45}to{opacity:1}}
.rib{position:absolute;z-index:45;background:linear-gradient(90deg,#8F7030,#EBD7A0 30%,#C9AA5C 55%,#FFF3CF 70%,#8F7030);box-shadow:0 6px 24px rgba(0,0,0,.5)}
.ribH{left:-20px;right:-20px;top:640px;height:70px;animation:ribL 1s cubic-bezier(.6,0,.3,1) 1.0s forwards}
.ribV{top:-20px;bottom:-20px;left:505px;width:70px;background:linear-gradient(180deg,#8F7030,#EBD7A0 30%,#C9AA5C 55%,#FFF3CF 70%,#8F7030);animation:ribD 1s cubic-bezier(.6,0,.3,1) 1.1s forwards}
@keyframes ribL{to{transform:translateX(-1200px)}}
@keyframes ribD{to{transform:translateY(1500px)}}
.bow{position:absolute;left:390px;top:555px;width:300px;height:240px;z-index:46;animation:bowOff 1s cubic-bezier(.5,-.4,.5,1) .85s forwards}
@keyframes bowOff{0%{transform:none}30%{transform:scale(1.15) rotate(-8deg)}100%{transform:translateY(-900px) rotate(40deg) scale(.6);opacity:0}}
.wrapbg{position:absolute;inset:0;z-index:44;background:#14120D;animation:wrapOff .6s ease-in 1.5s forwards}
@keyframes wrapOff{to{opacity:0}}
'''
bow = '''<svg class="bow" viewBox="0 0 300 240"><defs><linearGradient id="gb" x1="0" x2="1"><stop offset="0" stop-color="#8F7030"/><stop offset=".4" stop-color="#EBD7A0"/><stop offset=".7" stop-color="#C9AA5C"/><stop offset="1" stop-color="#8F7030"/></linearGradient></defs>
<path d="M150 120 C90 20 10 30 30 110 C40 150 110 140 150 120Z" fill="url(#gb)" stroke="#6E5524" stroke-width="3"/>
<path d="M150 120 C210 20 290 30 270 110 C260 150 190 140 150 120Z" fill="url(#gb)" stroke="#6E5524" stroke-width="3"/>
<path d="M140 125 L95 235 L125 215 L140 240Z" fill="url(#gb)"/><path d="M160 125 L205 235 L175 215 L160 240Z" fill="url(#gb)"/>
<ellipse cx="150" cy="122" rx="28" ry="32" fill="url(#gb)" stroke="#6E5524" stroke-width="3"/></svg>'''
pages['nb-01-portada'] = dict(T=7, bgs=[], css=cover_css, html=f'''
<div class="sky"></div><div class="moon"></div>
{dust(40)}
<svg class="town" viewBox="0 0 1080 1350">{''.join(houses)}</svg>
<svg class="lights" viewBox="0 0 1080 200"><path d="M0 60 Q540 150 1080 60" stroke="#6E5524" stroke-width="2" fill="none"/>{''.join(bulbs)}</svg>
{logo(150, 300, 1.6)}
<div class="caps" style="top:360px;animation:wIn .8s ease-out 1.9s both">Nochebuena</div>
<div class="tx" style="top:420px;font-size:128px;line-height:1.02">{words('Esta noche,', 2.1, .14)}<br><span style="font-style:italic;color:var(--hi)">{letters('todos vuelven', 2.5, .045)}<br>{letters('a casa.', 3.1, .06)}</span></div>
{stars([(160,520,50,3.2,2.4),(930,470,40,3.8,2.8),(880,760,34,4.3,2.2),(200,780,30,4.8,3)])}
<div class="rif" style="top:1290px;animation:fadeIn 1s ease-out 3.5s both">{RIF}</div>
<div class="wrapbg"></div><div class="rib ribH"></div><div class="rib ribV"></div>{bow}
''')

# =============== 2. LLEGADA (abrazo) ===============
plane = '<svg viewBox="0 0 64 64" width="100%" height="100%"><path d="M60 30 L36 26 L22 4 L16 4 L24 26 L10 28 L4 20 L0 20 L4 32 L0 44 L4 44 L10 36 L24 38 L16 60 L22 60 L36 38 L60 34 C63 33 63 31 60 30Z" fill="#EBD7A0"/></svg>'
s2_css = '''
.path{position:absolute;left:0;top:0;width:1080px;height:1350px;z-index:28}
.path path{fill:none;stroke:#EBD7A0;stroke-width:4;stroke-dasharray:2 16;stroke-linecap:round}
.mask{stroke-dasharray:1400;stroke-dashoffset:1400;animation:draw 2.2s ease-in-out .9s forwards}
@keyframes draw{to{stroke-dashoffset:0}}
.plane{position:absolute;left:0;top:0;width:58px;height:58px;margin:-29px;z-index:29;offset-path:path("M90 420 C 300 250, 700 250, 960 420");offset-rotate:auto;animation:fly 2.2s ease-in-out .9s both}
@keyframes fly{from{offset-distance:0%;opacity:0}8%{opacity:1}92%{opacity:1}to{offset-distance:100%;opacity:0}}
.heartEnd{position:absolute;left:928px;top:386px;width:64px;height:58px;z-index:29;animation:popIn .6s cubic-bezier(.2,1.5,.4,1) 3.0s both,beat 1s ease-in-out 3.6s infinite}
@keyframes beat{0%,100%{transform:scale(1)}15%{transform:scale(1.2)}30%{transform:scale(1)}45%{transform:scale(1.12)}}
.stamp{position:absolute;left:70px;top:1035px;width:250px;height:250px;z-index:32;border-radius:50%;border:5px solid #EBD7A0;color:#EBD7A0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;
 font:800 20px Montserrat;letter-spacing:.2em;background:rgba(12,11,9,.35);box-shadow:inset 0 0 0 10px rgba(12,11,9,.0),inset 0 0 0 13px #EBD7A0;animation:stampIn .5s cubic-bezier(.3,1.6,.5,1) 3.5s both}
.stamp b{font:italic 600 54px/1 "Cormorant Garamond",serif;letter-spacing:0;margin:6px 0}
@keyframes stampIn{0%{opacity:0;transform:scale(2.6) rotate(-30deg)}100%{opacity:1;transform:rotate(-14deg)}}
.shk{position:absolute;inset:0;animation:shk .35s linear 3.75s both}
@keyframes shk{0%,100%{transform:none}25%{transform:translate(6px,-4px)}50%{transform:translate(-5px,4px)}75%{transform:translate(3px,2px)}}
'''
pages['nb-02-llegada'] = dict(T=7, bgs=['assets/nochebuena/abrazo.jpg'], css=s2_css, html=f'''
<div class="shk"><div class="ph" style="background-image:url(assets/nochebuena/abrazo.jpg);--ky:30px;animation:kb 7s ease-out 0s both"></div></div>
<div class="vig"></div>
{dust(24)}
<svg class="path" viewBox="0 0 1080 1350"><path class="mask" d="M90 420 C 300 250, 700 250, 960 420"/></svg>
<div class="plane">{plane}</div>
<div class="heartEnd">{HEART.format(c="#EBD7A0")}</div>
<div class="tx" style="top:110px">{words('Algunos llegan <br> <i>de</i> <i>lejos…</i>', .3, .15)}</div>
<div class="stamp">CASA<b>Llegada</b>24 · DIC</div>
''')

# =============== 3. MESA (animada) ===============
plates = []
seats = []
k = 0
for side, py in (('t', 600), ('b', 900)):
    for i in range(6):
        px = 250 + i * 116
        d = 1.0 + k * .12
        cy = py - 110 if side == 't' else py + 110
        seats.append(f'<rect x="{px-44}" y="{cy-34}" width="88" height="68" rx="18" class="seat" style="animation:pop .45s cubic-bezier(.2,1.6,.4,1) {d:.2f}s both"/>')
        plates.append(f'<g style="transform-origin:{px}px {py}px;animation:pop .45s cubic-bezier(.2,1.6,.4,1) {d+.08:.2f}s both"><circle cx="{px}" cy="{py}" r="44" class="pl"/><circle cx="{px}" cy="{py}" r="28" class="pl2"/></g>')
        k += 1
extra = [(120, 750, 2.9), (960, 750, 3.15), (300, 440, 3.4), (780, 1060, 3.6), (540, 420, 3.8), (420, 1080, 4.0)]
for x, y, d in extra:
    seats.append(f'<rect x="{x-44}" y="{y-34}" width="88" height="68" rx="18" class="seat seat2" style="animation:pop .45s cubic-bezier(.2,1.6,.4,1) {d:.2f}s both"/>')
candles = ''.join(f'<g><rect x="{x-8}" y="730" width="16" height="44" rx="3" fill="#FBF8F1"/><ellipse cx="{x}" cy="718" rx="8" ry="16" class="fl" style="animation:fadeIn .4s ease-out {1.8+j*.2:.1f}s both,flk 1s ease-in-out {2.2+j*.2:.1f}s infinite alternate"/></g>' for j, x in enumerate([400, 540, 680]))
s3_css = """
.bg3{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 55%,#2A2112,#0C0B09 72%)}
.tbl{position:absolute;left:0;top:0;width:1080px;height:1350px;z-index:10;animation:squeeze .6s ease-in-out 4.3s both}
@keyframes squeeze{0%,100%{transform:none}30%{transform:scaleX(.96)}60%{transform:scaleX(1.03)}}
.tb{fill:rgba(251,248,241,.06);stroke:#C9AA5C;stroke-width:4;stroke-dasharray:2400;stroke-dashoffset:2400;animation:drawT 1s ease-out .3s forwards}
@keyframes drawT{to{stroke-dashoffset:0}}
.seat{fill:rgba(201,170,92,.15);stroke:#8F7030;stroke-width:3;transform-box:fill-box;transform-origin:center}
.seat2{stroke:#EBD7A0;fill:rgba(235,215,160,.18)}
.pl{fill:#FBF8F1;stroke:#C9AA5C;stroke-width:3}
.pl2{fill:none;stroke:#C9AA5C;stroke-width:2;opacity:.7}
.fl{fill:#FFD98A;filter:drop-shadow(0 0 10px #FFC966);transform-box:fill-box;transform-origin:50% 100%}
@keyframes flk{from{transform:scale(1)}to{transform:scale(1.1,.9)}}
@keyframes pop{0%{opacity:0;transform:scale(0)}70%{opacity:1;transform:scale(1.15)}100%{opacity:1;transform:none}}
.plus{position:absolute;z-index:32;padding:10px 22px;border-radius:40px;background:#C9AA5C;font:800 28px Montserrat;color:#1A1712;box-shadow:0 6px 20px rgba(0,0,0,.4)}
@keyframes plusPop{0%{opacity:0;transform:scale(0) rotate(-20deg)}60%{opacity:1;transform:scale(1.2) rotate(6deg)}100%{opacity:1;transform:none}}
@keyframes bob{from{transform:translateY(0)}to{transform:translateY(-10px)}}
.foot3{position:absolute;left:0;right:0;top:1170px;text-align:center;z-index:30;font:italic 500 44px "Cormorant Garamond",serif;color:var(--hi)}
"""
pages['nb-03-mesa'] = dict(T=7, bgs=[], css=s3_css, html=f"""
<div class="bg3"></div>{dust(22)}
<svg class="tbl" viewBox="0 0 1080 1350">
<rect x="180" y="530" width="720" height="440" rx="60" class="tb"/>
{''.join(seats)}{''.join(plates)}{candles}
</svg>
{''.join(f'<div class="plus" style="left:{x-34}px;top:{y-80}px;animation:plusPop .55s cubic-bezier(.2,1.4,.4,1) {d+.1:.2f}s both"><span style="display:inline-block;animation:bob 1.3s ease-in-out {d+.7:.2f}s infinite alternate">+1</span></div>' for x, y, d in extra)}
<div class="tx" style="top:110px">{words('…y la mesa <br> se queda <i>pequeña.</i>', .3, .15)}</div>
<div class="foot3" style="animation:wIn .8s ease-out 4.6s both">(Siempre cabe uno más.)</div>
""")

# =============== 4. RECETA ===============
ingr = ['2 tazas de abrazos', '1 pizca de los chismes de la tía', 'Risas al gusto', 'Un brindis a las 12', 'Un sitio para dormir para todos']
rows = ''
for i, t in enumerate(ingr):
    t0 = 1.6 + i * .85
    rows += (f'<div class="row" style="top:{290+i*132}px"><svg class="chk" viewBox="0 0 40 40"><rect x="3" y="3" width="34" height="34" rx="6" fill="none" stroke="#8F7030" stroke-width="2.5"/>'
             f'<path d="M10 21 L17 28 L31 12" fill="none" stroke="#B08F45" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" style="stroke-dasharray:40;stroke-dashoffset:40;animation:chk .35s ease-out {t0+.55:.2f}s forwards"/></svg>'
             f'<span class="hw" style="animation:write .6s steps(18) {t0:.2f}s both">{t}</span></div>')
s4_css = '''
.linen{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 40%,#2A2112 0%,#0C0B09 75%)}
.card{position:absolute;left:90px;top:140px;width:900px;height:1080px;background:#FBF8F1;border-radius:18px;z-index:10;
 box-shadow:0 40px 80px rgba(0,0,0,.6);background-image:repeating-linear-gradient(180deg,transparent 0 130px,rgba(143,112,48,.18) 130px 132px);background-position:0 -18px;
 animation:cardIn 1s cubic-bezier(.2,1.1,.3,1) .1s both,cardSway 4s ease-in-out 1.2s infinite alternate}
@keyframes cardIn{from{opacity:0;transform:translateY(200px) rotate(8deg)}to{opacity:1;transform:rotate(-1.5deg)}}
@keyframes cardSway{from{transform:rotate(-1.5deg)}to{transform:rotate(-.5deg) translateY(-6px)}}
.card:before{content:"";position:absolute;inset:18px;border:2px solid rgba(201,170,92,.6);border-radius:10px}
.ttl{position:absolute;left:0;right:0;top:70px;text-align:center;font:600 30px Montserrat;letter-spacing:.32em;color:#8F7030;text-transform:uppercase}
.ttl2{position:absolute;left:0;right:0;top:115px;text-align:center;font:italic 600 78px/1.05 "Cormorant Garamond",serif;color:#1A1712}
.row{position:absolute;left:80px;right:60px;height:90px;display:flex;align-items:center;gap:26px}
.chk{width:50px;height:50px;flex:none}
@keyframes chk{to{stroke-dashoffset:0}}
.hw{font:600 62px/1 Caveat,cursive;color:#3A342B;white-space:nowrap;overflow:hidden;display:inline-block}
@keyframes write{from{max-width:0}to{max-width:800px}}
.rinde{position:absolute;left:0;right:0;bottom:70px;text-align:center;font:700 22px Montserrat;letter-spacing:.3em;color:#8F7030;text-transform:uppercase}
.steam{position:absolute;z-index:12}
.steam path{fill:none;stroke:#C9AA5C;stroke-width:3;stroke-linecap:round;opacity:0;animation:steam 2.4s ease-in-out infinite}
@keyframes steam{0%{opacity:0;transform:translateY(20px)}40%{opacity:.8}100%{opacity:0;transform:translateY(-40px)}}
'''
pages['nb-04-receta'] = dict(T=8, bgs=[], css=s4_css, html=f'''
<div class="linen"></div>{dust(20)}
<div class="card">
 <div class="ttl" style="animation:wIn .7s ease-out .7s both">Receta de una</div>
 <div class="ttl2">{words('Nochebuena perfecta', .9, .16)}</div>
 {rows}
 <div class="rinde" style="animation:wIn .7s ease-out 6.2s both">Rinde: toda la familia ♡</div>
</div>
{stars([(130,170,46,1.0,2.6),(960,1180,40,2.2,2.8),(980,260,30,3.4,2.2)])}
''')

# =============== 5. LINTERNA ===============
s5_css = '''
.dark{position:absolute;inset:0;z-index:20;background:radial-gradient(circle 260px at var(--x) var(--y),rgba(12,11,9,0) 0%,rgba(12,11,9,.15) 45%,rgba(8,7,5,.93) 100%);animation:sweep 3.4s ease-in-out .2s both,open 1.2s ease-out 3.6s forwards}
@property --x{syntax:'<length>';inherits:false;initial-value:540px}
@property --y{syntax:'<length>';inherits:false;initial-value:800px}
@property --o{syntax:'<number>';inherits:false;initial-value:1}
@keyframes sweep{0%{--x:150px;--y:500px}30%{--x:900px;--y:620px}60%{--x:300px;--y:900px}100%{--x:540px;--y:840px}}
@keyframes open{to{opacity:0}}
'''
pages['nb-05-linterna'] = dict(T=7, bgs=['assets/nochebuena/linterna.jpg'], css=s5_css, html=f'''
<div class="ph" style="background-image:url(assets/nochebuena/linterna.jpg);animation:kbIn 7s linear 0s both"></div>
<div class="dark"></div><div class="vig" style="z-index:21"></div>
{dust(18)}
{stars([(150,560,46,3.8,2.2),(940,520,40,4.1,2.6),(860,700,30,4.5,2.4),(220,740,34,4.9,2.8)])}
<div class="tx" style="top:100px;z-index:30">{words('Los que juran que <br> esta vez <i>no</i> <i>se</i> <i>duermen…</i>', .5, .14)}</div>
''')

# =============== 6. DORMIDOS ===============
digits = ['11:59', '12:00', '12:01', '12:02', '12:03', '12:04', '12:05']
clock = ''.join(f'<span class="dg" style="animation:dg {len(digits)*.0+.42:.2f}s linear {1.2+i*.42:.2f}s forwards{",keep 1s "+str(round(1.2+i*.42+.42,2))+"s forwards" if i==len(digits)-1 else ""}">{d}</span>' for i, d in enumerate(digits))
zz = ''.join(f'<span class="z" style="left:{x}px;top:{y}px;font-size:{s}px;animation:zz 3s ease-out {t}s infinite">Z</span>' for x, y, s, t in
             [(700, 760, 70, 3.6), (760, 700, 54, 4.1), (810, 650, 40, 4.6), (300, 800, 60, 4.0), (250, 740, 44, 4.5)])
s6_css = '''
.dim{position:absolute;inset:0;z-index:5;background:#05040300;animation:dim 2.5s ease-in-out 3.6s forwards}
@keyframes dim{to{background:rgba(5,4,3,.38)}}
.clock{position:absolute;right:80px;top:330px;width:290px;height:120px;z-index:32;border-radius:18px;background:rgba(12,11,9,.75);border:2px solid #C9AA5C;
 font:700 72px/120px Montserrat;color:#EBD7A0;text-align:center;letter-spacing:.04em;animation:popIn .6s ease-out .8s both;box-shadow:0 0 40px rgba(201,170,92,.35)}
.dg{position:absolute;inset:0;opacity:0}
@keyframes dg{0%,99%{opacity:1}100%{opacity:0}}
@keyframes keep{from{opacity:1}to{opacity:1}}
.z{position:absolute;z-index:31;font-family:"Cormorant Garamond",serif;font-style:italic;font-weight:600;color:#EBD7A0;text-shadow:0 0 20px rgba(235,215,160,.7);opacity:0}
@keyframes zz{0%{opacity:0;transform:translate(0,0) scale(.6)}30%{opacity:1}100%{opacity:0;transform:translate(60px,-160px) scale(1.2) rotate(-12deg)}}
.moon2{position:absolute;left:100px;top:330px;width:110px;height:110px;z-index:31;border-radius:50%;box-shadow:-26px 10px 0 0 #EBD7A0;filter:drop-shadow(0 0 20px rgba(235,215,160,.6));animation:moonIn 1.6s ease-out 3.4s both}
@keyframes moonIn{from{opacity:0;transform:translateY(40px) rotate(-20deg)}to{opacity:1;transform:none}}
'''
pages['nb-06-dormidos'] = dict(T=7, bgs=['assets/nochebuena/dormidos.jpg'], css=s6_css, html=f'''
<div class="ph" style="background-image:url(assets/nochebuena/dormidos.jpg);--ky:-20px;animation:kb 7s ease-out 0s both"></div>
<div class="dim"></div><div class="vig"></div>
<div class="clock">{clock}</div>
<div class="moon2"></div>
{zz}
{dust(14)}
<div class="tx" style="top:100px">{words('…y caen rendidos <br> <i>a</i> <i>las</i> <i>12:05.</i>', 3.9, .15)}</div>
''')

# =============== 7. DISTANCIA ===============
s7_css = '''
.bg7{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 55%,#1E1A10 0%,#0C0B09 70%)}
.dot{position:absolute;width:34px;height:34px;margin:-17px;border-radius:50%;z-index:20;background:radial-gradient(circle,#FFF8E2,#EBD7A0 50%,#C9AA5C);box-shadow:0 0 30px 10px rgba(235,215,160,.5);animation:popIn .6s ease-out var(--d) both,pulse 1.6s ease-in-out calc(var(--d) + .6s) infinite}
@keyframes pulse{0%,100%{box-shadow:0 0 30px 10px rgba(235,215,160,.45)}50%{box-shadow:0 0 50px 22px rgba(235,215,160,.75)}}
.lbl{position:absolute;z-index:20;font:700 20px Montserrat;letter-spacing:.3em;color:#C9AA5C}
.thread{position:absolute;left:0;top:0;width:1080px;height:1350px;z-index:15}
.thread path{fill:none;stroke:#EBD7A0;stroke-width:5;stroke-linecap:round;filter:drop-shadow(0 0 10px rgba(235,215,160,.8));stroke-dasharray:3000;stroke-dashoffset:3000;animation:draw 3s ease-in-out 1.3s forwards}
@keyframes draw{to{stroke-dashoffset:0}}
.bigheart{position:absolute;left:340px;top:520px;width:400px;height:360px;z-index:16;opacity:0;animation:hIn 1s ease-out 4.1s forwards,beat 1.1s ease-in-out 5.1s infinite}
@keyframes hIn{from{opacity:0;transform:scale(.6)}to{opacity:1;transform:scale(1)}}
@keyframes beat{0%,100%{transform:scale(1)}15%{transform:scale(1.08)}30%{transform:scale(1)}45%{transform:scale(1.05)}}
'''
# thread: from dot A (150,1100) up, loops into heart shape centered ~ (540,700), to dot B (930,300)
thread = "M150 1100 C 220 950, 380 980, 540 880 C 360 760, 300 600, 420 560 C 490 535, 530 590, 540 620 C 550 590, 590 535, 660 560 C 780 600, 720 760, 540 880 C 700 780, 860 520, 930 300"
pages['nb-07-distancia'] = dict(T=8, bgs=[], css=s7_css, html=f'''
<div class="bg7"></div>{dust(30)}
<svg class="thread" viewBox="0 0 1080 1350"><path d="{thread}"/></svg>
<div class="dot" style="left:150px;top:1100px;--d:.4s"></div><div class="dot" style="left:930px;top:300px;--d:.8s"></div>
<div class="lbl" style="left:110px;top:1140px;animation:fadeIn .8s ease-out .7s both">AQUÍ</div>
<div class="lbl" style="left:870px;top:240px;animation:fadeIn .8s ease-out 1.1s both">ALLÁ</div>
<div class="bigheart" style="filter:drop-shadow(0 0 40px rgba(201,170,92,.6))">{HEART.format(c="rgba(201,170,92,.16)")}</div>
<div class="tx" style="top:1000px;left:330px;right:60px;text-align:left;font-size:70px">{words('Hay abrazos <br> que <i>cruzan</i> <br> <i>distancias.</i>', 2.4, .16)}</div>
''')

# =============== 8. VIDEOLLAMADA ===============
hearts = ''.join(f'<div class="hh" style="left:{x}px;width:{s}px;height:{s*.9:.0f}px;animation:hrise {d:.1f}s ease-out {t:.2f}s infinite">{HEART.format(c=c)}</div>'
                 for x, s, t, d, c in [(80, 50, 1.0, 3.0, '#EBD7A0'), (110, 36, 1.4, 3.4, '#C9AA5C'), (60, 30, 1.8, 2.8, '#FFF3CF'), (120, 44, 2.2, 3.2, '#EBD7A0'),
                                       (70, 32, 2.6, 3.0, '#C9AA5C'), (100, 56, 3.0, 3.6, '#EBD7A0'), (60, 38, 3.4, 3.1, '#FFF3CF'), (110, 30, 3.8, 2.9, '#C9AA5C'), (80, 46, 4.2, 3.3, '#EBD7A0')])
s8_css = '''
.hh{position:absolute;top:500px;--hx:-30px;z-index:31;opacity:0;filter:drop-shadow(0 0 10px rgba(235,215,160,.7))}
@keyframes hrise{0%{opacity:0;transform:translate(0,0) scale(.4)}15%{opacity:1}100%{opacity:0;transform:translate(var(--hx,40px),-520px) scale(1.1) rotate(12deg)}}
.glow{position:absolute;left:-10px;top:400px;width:260px;height:260px;border-radius:50%;z-index:29;background:radial-gradient(circle,rgba(255,243,207,.5),rgba(255,243,207,0) 70%);animation:gl 1.6s ease-in-out .8s infinite alternate both}
@keyframes gl{from{opacity:.3}to{opacity:1}}
'''
pages['nb-08-videollamada'] = dict(T=7, bgs=['assets/nochebuena/llamada.jpg'], css=s8_css, html=f'''
<div class="ph" style="background-image:url(assets/nochebuena/llamada.jpg);--kx:-20px;animation:kb 7s ease-out 0s both"></div>
<div class="vig"></div>
<div class="glow"></div>{hearts}
{dust(18)}
<div class="tx" style="top:100px">{words('…y aun así, <br> se sienten <i>aquí.</i>', .4, .15)}</div>
''')

# =============== 9. COLCHÓN ===============
s9_css = '''
.bg9{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 62%,#3A2E16 0%,#1A150C 45%,#0C0B09 80%)}
.matw{position:absolute;left:90px;top:640px;width:900px;z-index:10;animation:matDrop 1s cubic-bezier(.3,1.4,.5,1) .3s both}
.matw img{width:100%;display:block;filter:drop-shadow(0 40px 50px rgba(0,0,0,.65))}
@keyframes matDrop{from{opacity:0;transform:translateY(-500px) rotate(-4deg)}to{opacity:1;transform:none}}
.floor{position:absolute;left:90px;top:960px;width:900px;height:80px;border-radius:50%;background:radial-gradient(ellipse,rgba(0,0,0,.6),rgba(0,0,0,0) 70%);z-index:9;animation:fadeIn .6s ease-out .9s both}
.b9{position:absolute;z-index:12;background:linear-gradient(90deg,#8F7030,#EBD7A0 30%,#C9AA5C 55%,#FFF3CF 70%,#8F7030);box-shadow:0 4px 14px rgba(0,0,0,.45)}
.b9h{left:80px;width:920px;top:770px;height:46px;transform:skewY(-3deg);animation:wrap .5s ease-out .9s both,offL .8s cubic-bezier(.6,0,.3,1) 3.5s forwards}
.b9v{left:520px;width:46px;top:620px;height:340px;transform:skewX(-14deg);animation:wrapV .5s ease-out 1.1s both,offD .8s cubic-bezier(.6,0,.3,1) 3.6s forwards}
@keyframes wrap{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}
@keyframes wrapV{from{clip-path:inset(0 0 100% 0)}to{clip-path:inset(0 0 0 0)}}
@keyframes offL{to{transform:skewY(-3deg) translateX(-1300px)}}
@keyframes offD{to{transform:skewX(-14deg) translateY(900px)}}
.bow9{position:absolute;left:420px;top:540px;width:240px;height:190px;z-index:13;animation:popIn .5s cubic-bezier(.2,1.6,.4,1) 1.4s both,bowOff 1s cubic-bezier(.5,-.4,.5,1) 3.3s forwards}
@keyframes bowOff{0%{transform:none}30%{transform:scale(1.2) rotate(-8deg)}100%{transform:translateY(-800px) rotate(40deg) scale(.6);opacity:0}}
.conf{position:absolute;width:12px;height:22px;z-index:20;opacity:0}
@keyframes conf{0%{opacity:1;transform:translate(0,0) rotate(0)}100%{opacity:0;transform:translate(var(--x),var(--y)) rotate(540deg)}}
.tag{position:absolute;left:0;right:0;top:1100px;text-align:center;z-index:30;animation:wIn .7s ease-out 4.6s both}
.tag span{display:inline-block;padding:14px 34px;border:1.5px solid rgba(201,170,92,.8);border-radius:40px;font:700 24px Montserrat;letter-spacing:.28em;color:#EBD7A0;text-transform:uppercase;background:rgba(12,11,9,.5)}
'''
conf = ''.join(f'<i class="conf" style="left:540px;top:700px;background:{random.choice(["#C9AA5C","#EBD7A0","#FFF3CF","#8F7030"])};--x:{random.uniform(-520,520):.0f}px;--y:{random.uniform(-600,300):.0f}px;animation:conf {random.uniform(1.1,1.8):.2f}s cubic-bezier(.1,.7,.3,1) {3.45+random.uniform(0,.2):.2f}s both"></i>' for _ in range(60))
bow9 = bow.replace('class="bow"', 'class="bow9"').replace('id="gb"', 'id="gb9"').replace('url(#gb)', 'url(#gb9)')
pages['nb-09-colchon'] = dict(T=8, bgs=[], css=s9_css, html=f'''
<div class="bg9"></div>{dust(26)}
<div class="floor"></div>
<div class="matw"><img src="assets/nochebuena/sanremo-pt.png" alt="San Remo Pillow top"></div>
<div class="b9 b9h"></div><div class="b9 b9v"></div>{bow9}
{conf}
<div class="tx sm" style="top:110px">{words('Y cuando todos <br> se quedan a dormir…', .6, .13)}</div>
<div class="tx" style="top:300px;font-size:70px">{words('…que nadie se lleve <br> <i>la</i> <i>peor</i> <i>cama.</i>', 3.9, .14)}</div>
<div class="tag"><span>San Remo Pillow top</span></div>
{stars([(180,700,46,4.0,2.4),(900,660,40,4.4,2.8),(860,1000,30,4.8,2.2)])}
''')

# =============== 10. CIERRE ===============
s10_css = '''
.bg10{position:absolute;inset:0;background:#0C0B09}
.halo{position:absolute;left:50%;top:1010px;width:1400px;height:1400px;margin:-700px 0 0 -700px;border-radius:50%;background:radial-gradient(circle,rgba(235,190,110,.42),rgba(201,150,80,.12) 35%,rgba(12,11,9,0) 62%);z-index:1;animation:halo 2.2s ease-out .9s both,haloF 2.4s ease-in-out 3.1s infinite alternate}
@keyframes halo{from{opacity:0;transform:scale(.2)}to{opacity:1;transform:scale(1)}}
@keyframes haloF{from{opacity:1}to{opacity:.8}}
.candle{position:absolute;left:510px;top:1040px;width:60px;height:170px;z-index:5;border-radius:6px 6px 4px 4px;background:linear-gradient(90deg,#D9D2C2,#FBF8F1 40%,#E6DFCF);box-shadow:0 0 40px rgba(235,190,110,.3)}
.wick{position:absolute;left:538px;top:1024px;width:4px;height:18px;background:#3A342B;z-index:6}
.flame{position:absolute;left:520px;top:950px;width:40px;height:84px;z-index:7;border-radius:50% 50% 45% 45% / 65% 65% 35% 35%;
 background:radial-gradient(ellipse at 50% 75%,#FFFFFF 0%,#FFF3CF 25%,#FFC966 55%,rgba(255,150,40,.0) 75%);filter:blur(1px) drop-shadow(0 0 20px #FFC966);transform-origin:50% 90%;
 animation:ignite .6s ease-out .7s both,flick 1.2s ease-in-out 1.3s infinite alternate}
@keyframes ignite{from{opacity:0;transform:scale(.1)}to{opacity:1;transform:scale(1)}}
@keyframes flick{0%{transform:scale(1) rotate(-2deg)}30%{transform:scale(1.06,.95) rotate(2deg)}60%{transform:scale(.96,1.05) rotate(-1deg)}100%{transform:scale(1.03) rotate(1.5deg)}}
.sig{position:absolute;left:0;right:0;top:700px;text-align:center;z-index:30;font:400 92px/1.1 "Pinyon Script",cursive;color:#EBD7A0;text-shadow:0 0 24px rgba(235,215,160,.35);
 clip-path:inset(0 100% 0 0);animation:sign 2s ease-in-out 4.2s forwards}
@keyframes sign{to{clip-path:inset(0 0 0 0)}}
.pill{position:absolute;left:0;right:0;margin:0 auto;top:1240px;z-index:40;display:flex;align-items:center;justify-content:center;gap:16px;width:max-content;padding:12px 28px;border:1.5px solid rgba(201,170,92,.6);border-radius:40px;background:rgba(12,11,9,.6);font:500 20px/1.3 Montserrat;color:var(--iv)}
.pill b{color:var(--hi);font-weight:700}
'''
pages['nb-10-cierre'] = dict(T=8, bgs=[], css=s10_css, html=f'''
<div class="bg10"></div><div class="halo"></div>
{dust(34, 'rise', 3)}
<div class="candle"></div><div class="wick"></div><div class="flame"></div>
{logo(110, 280, 1.4)}
<div class="caps" style="top:290px;animation:wIn .8s ease-out 1.7s both">De nuestra familia a la tuya</div>
<div class="tx" style="top:360px;font:italic 600 150px/1 'Cormorant Garamond',serif;color:var(--hi)">{letters('Feliz', 2.1, .07)}<br>{letters('Navidad', 2.5, .07)}</div>
<div class="sig">Familia Imperia</div>
{stars([(170,420,50,3.0,2.4),(920,380,40,3.5,2.8),(880,640,30,4.0,2.2),(200,640,34,4.5,3)])}
<div class="pill" style="animation:wIn .7s ease-out 5.6s both"><svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="#C9AA5C" stroke-width="1.6"><path d="M3 9l1.5-5h15L21 9M3 9v11h18V9M3 9h18M9 20v-6h6v6"/></svg><span>¡Llegamos a donde estés! <b>En tiendas aliadas a nivel nacional.</b></span></div>
<div class="rif" style="top:1300px;animation:fadeIn .8s ease-out 5.8s both">{RIF}</div>
''')

titles = {k: 'Nochebuena Imperia · ' + k[6:] for k in pages}
for k, p in pages.items():
    open(OUT + k + '.html', 'w').write(HEAD.format(title=titles[k], css=p['css'], html=p['html'], T=p['T'], bgs=str(p['bgs'])))
open('/tmp/claude-0/s/473072857870/scratchpad/nb_list.txt', 'w').write('\n'.join(f'{k} {p["T"]}' for k, p in pages.items()))
print('ok', len(pages))
