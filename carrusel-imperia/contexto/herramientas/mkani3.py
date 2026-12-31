import random, math, json
src = open('/tmp/claude-0/s/473072857870/scratchpad/mknb.py').read()
exec(src[:src.index('pages = {}')])
random.seed(1231)
OUT = '/home/user/ebooks/carrusel-imperia/'
T = 28
H = HEAD.replace('height:1350px', 'height:1920px')

# ---------- helpers ----------
def A(inner, anim, origin='50% 50%'):
    return f'<g style="transform-box:fill-box;transform-origin:{origin};animation:{anim}">{inner}</g>'
def P(x, y, inner, s=1, r=0):
    return f'<g transform="translate({x},{y}) rotate({r}) scale({s})">{inner}</g>'
def svg(inner, z=1, extra=''):
    return f'<svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;inset:0;z-index:{z}{extra}">{inner}</svg>'

SKIN = '#EDB98F'; HAIR = '#4A2A1A'; INK = '#2A1A14'; CREAM = '#FBF1DE'; PEACH = '#E9D9B8'; MAT = '#17141A'; GOLD = '#E2B65C'

DEFS = '''<svg width="0" height="0" style="position:absolute"><defs>
<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14110E"/><stop offset="1" stop-color="#221C16"/></linearGradient>
<linearGradient id="wallB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1A1511"/><stop offset="1" stop-color="#2B2219"/></linearGradient>
<linearGradient id="night" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#07070A"/><stop offset=".7" stop-color="#1B1712"/><stop offset="1" stop-color="#7A5E2A"/></linearGradient>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#060507"/><stop offset=".45" stop-color="#15110C"/><stop offset=".78" stop-color="#EFE3CB"/><stop offset="1" stop-color="#C9A35A"/></linearGradient>
<linearGradient id="alien" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#050505"/><stop offset=".5" stop-color="#120F0B"/><stop offset="1" stop-color="#3A2A7A"/></linearGradient>
<linearGradient id="floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3A2A1E"/><stop offset="1" stop-color="#1C140F"/></linearGradient>
<linearGradient id="head" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F1DDB2"/><stop offset="1" stop-color="#D9BE88"/></linearGradient>
<linearGradient id="blank" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F5EBD6"/><stop offset="1" stop-color="#DCC69C"/></linearGradient>
<linearGradient id="dune1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A2016"/><stop offset="1" stop-color="#17120C"/></linearGradient>
<linearGradient id="dune2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5A4628"/><stop offset="1" stop-color="#3A2C1A"/></linearGradient>
<linearGradient id="dune3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#D9C49A"/><stop offset="1" stop-color="#A88B58"/></linearGradient>
<radialGradient id="planetG" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#FFF4DC"/><stop offset=".6" stop-color="#D9B26A"/><stop offset="1" stop-color="#7A5A28"/></radialGradient>
<radialGradient id="moonG" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".5" stop-color="#FFF0C8"/><stop offset="1" stop-color="#E8B868"/></radialGradient>
<radialGradient id="grape" cx=".35" cy=".3" r=".75"><stop offset="0" stop-color="#FFF6D0"/><stop offset=".5" stop-color="#E2C06A"/><stop offset="1" stop-color="#9A7630"/></radialGradient>
<radialGradient id="glowW" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE3A3" stop-opacity=".85"/><stop offset="1" stop-color="#FFE3A3" stop-opacity="0"/></radialGradient>
<radialGradient id="glowT" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE7B0" stop-opacity=".9"/><stop offset="1" stop-color="#FFE7B0" stop-opacity="0"/></radialGradient>
<radialGradient id="glowP" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#F7EFDD" stop-opacity=".9"/><stop offset="1" stop-color="#F7EFDD" stop-opacity="0"/></radialGradient>
<pattern id="quilt" width="70" height="70" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="70" height="70" fill="none"/><path d="M0 0H70M0 0V70" stroke="#FFFFFF" stroke-opacity=".22" stroke-width="3" stroke-dasharray="8 6"/><circle cx="0" cy="0" r="5" fill="#FFE2A0" fill-opacity=".8"/></pattern>
<pattern id="quiltB" width="46" height="46" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0H46M0 0V46" stroke="#FFF2E0" stroke-opacity=".45" stroke-width="2.5" stroke-dasharray="6 5"/></pattern>
<pattern id="dots" width="28" height="28" patternUnits="userSpaceOnUse"><circle cx="7" cy="7" r="3.2" fill="#E2B65C" fill-opacity=".7"/><circle cx="21" cy="21" r="3.2" fill="#E2B65C" fill-opacity=".7"/></pattern>
<pattern id="tuft" width="80" height="70" patternUnits="userSpaceOnUse"><circle cx="40" cy="35" r="6" fill="#B8955A"/><circle cx="0" cy="0" r="6" fill="#B8955A"/><circle cx="80" cy="0" r="6" fill="#B8955A"/><circle cx="0" cy="70" r="6" fill="#B8955A"/><circle cx="80" cy="70" r="6" fill="#B8955A"/><path d="M0 0L80 70M80 0L0 70" stroke="#C9A86A" stroke-opacity=".5" stroke-width="2"/></pattern>
<filter id="paper" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="4" seed="3"/><feDiffuseLighting lighting-color="#fff" surfaceScale="1.6"><feDistantLight azimuth="45" elevation="60"/></feDiffuseLighting></filter>
<filter id="soft"><feGaussianBlur stdDeviation="14"/></filter>
<filter id="blur3"><feGaussianBlur stdDeviation="3"/></filter>
</defs></svg>'''

# ---------- characters ----------
def sofia_head(state='open', t_close=2.7, yawn=None):
    """head centered at 0,0 r=68. state: 'sleepy' (open->closed), 'closed', 'awake'"""
    back = f'<path d="M-84,-8 Q-90,-92 0,-92 Q90,-92 84,-8 L86,52 Q60,70 40,50 L-40,50 Q-60,70 -86,52Z" fill="{HAIR}"/>'
    face = f'<circle r="68" fill="{SKIN}"/><ellipse cx="-66" cy="12" rx="10" ry="14" fill="#E3A57C"/><ellipse cx="66" cy="12" rx="10" ry="14" fill="#E3A57C"/>'
    bang = f'<path d="M-72,-6 Q-76,-82 0,-82 Q76,-82 72,-6 Q66,-34 40,-36 Q22,-22 4,-38 Q-16,-24 -34,-38 Q-62,-36 -72,-6Z" fill="{HAIR}"/><path d="M-40,-66 Q0,-80 40,-66" stroke="#7A4A30" stroke-width="5" fill="none" stroke-linecap="round"/>'
    cheeks = '<circle cx="-40" cy="24" r="13" fill="#E8A88E" opacity=".18"/><circle cx="40" cy="24" r="13" fill="#E8A88E" opacity=".18"/>'
    eo = f'<g><path d="M-34,6 Q-25,-2 -16,6 Q-25,10 -34,6Z M16,6 Q25,-2 34,6 Q25,10 16,6Z" fill="{INK}"/></g>'
    ec = f'<path d="M-35,6 Q-25,14 -15,6 M15,6 Q25,14 35,6 M-33,9 l-4,5 M-25,12 l-1,6 M33,9 l4,5 M25,12 l1,6" stroke="{INK}" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
    big = f'<g><path d="M-35,6 Q-25,-6 -15,6 Q-25,11 -35,6Z M15,6 Q25,-6 35,6 Q25,11 15,6Z" fill="{INK}"/></g>'
    smile = '<path d="M-9,36 Q0,41 9,36" stroke="#9A5A48" stroke-width="3" fill="none" stroke-linecap="round"/>'
    if state == 'sleepy':
        eyes = (A(eo, f'blink 2.4s ease-in-out .2s both,vOut .05s linear {t_close}s forwards', '50% 50%')
                + A(ec, f'fadeIn .05s linear {t_close}s both'))
        mouth = smile
        if yawn:
            mouth = (A(smile, f'yawnHide 1.2s linear {yawn}s both')
                     + A('<ellipse cx="0" cy="38" rx="8" ry="11" fill="#9A5A48"/>', f'yawn 1.2s ease-in-out {yawn}s both', '50% 30%'))
    elif state == 'closed':
        eyes = ec; mouth = smile
    else:
        eyes = big; mouth = '<path d="M-14,34 Q0,48 14,34Z" fill="#9A5A48"/>'
    return back + face + cheeks + eyes + mouth + bang

def bowl(x=0, y=0, grapes=True, gid=''):
    g = ''
    if grapes:
        pts = [(-36, -10), (-18, -14), (0, -16), (18, -14), (36, -10), (-27, -26), (-9, -30), (9, -30), (27, -26), (-18, -42), (0, -46), (18, -42)]
        g = ''.join(f'<circle cx="{px}" cy="{py}" r="11" fill="url(#grape)"/>' for px, py in pts)
    return P(x, y, g + '<path d="M-58,-6 Q0,64 58,-6Z" fill="#CFEAF5" fill-opacity=".85" stroke="#FFFFFF" stroke-opacity=".8" stroke-width="3"/><path d="M-40,8 Q-30,24 -14,30" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" opacity=".8"/>')

def pajama_torso(w=1):
    return (f'<path d="M-92,40 Q-104,130 -108,240 L108,240 Q104,130 92,40 Q0,74 -92,40Z" fill="{CREAM}"/>'
            f'<path d="M-92,40 Q-104,130 -108,240 L108,240 Q104,130 92,40 Q0,74 -92,40Z" fill="url(#dots)"/>'
            f'<path d="M-30,52 L0,90 L30,52" stroke="{GOLD}" stroke-width="6" fill="none" stroke-linejoin="round"/>')

def adult_head(kind):
    if kind == 'mama':
        back = f'<path d="M-90,-10 Q-96,-100 0,-98 Q96,-100 90,-10 Q104,80 120,150 Q60,170 40,90 L-40,90 Q-60,170 -120,150 Q-104,80 -90,-10Z" fill="#5B341F"/>'
        top = f'<path d="M-74,-4 Q-80,-88 6,-86 Q78,-84 76,-10 Q40,-60 -10,-56 Q-50,-50 -74,-4Z" fill="#5B341F"/>'
        skin = '#E8B48C'
    elif kind == 'papa':
        back = ''
        top = f'<path d="M-72,-10 Q-80,-96 4,-92 Q82,-90 74,-14 Q60,-56 10,-58 Q-40,-62 -72,-10Z" fill="#231713"/><path d="M-60,30 Q-58,84 0,90 Q58,84 60,30 Q50,62 0,64 Q-50,62 -60,30Z" fill="#231713" opacity=".85"/>'
        skin = '#DDA67E'
    else:
        back = ''
        top = f'<path d="M-20,-62 Q0,-90 16,-70 Q4,-74 0,-60" stroke="#5B341F" stroke-width="8" fill="none" stroke-linecap="round"/>'
        skin = '#F2C29C'
    face = f'<circle r="70" fill="{skin}"/>'
    eyes = f'<path d="M-36,0 Q-25,-9 -14,0 M14,0 Q25,-9 36,0" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/>'
    mouth = '<path d="M-16,32 Q0,46 16,32" stroke="#9A5A48" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
    cheeks = '<circle cx="-42" cy="22" r="12" fill="#E8A88E" opacity=".15"/><circle cx="42" cy="22" r="12" fill="#E8A88E" opacity=".15"/>'
    return back + face + cheeks + eyes + mouth + top

# ---------- bed front view (room) ----------
def bed_front():
    head = (f'<rect x="210" y="1040" width="660" height="330" rx="70" fill="url(#head)"/>'
            f'<rect x="210" y="1040" width="660" height="330" rx="70" fill="url(#tuft)" opacity=".9"/>'
            f'<rect x="210" y="1040" width="660" height="330" rx="70" fill="none" stroke="#B8955A" stroke-width="6"/>')
    pillows = '<ellipse cx="380" cy="1300" rx="130" ry="60" fill="#FFF8EC"/><ellipse cx="700" cy="1300" rx="130" ry="60" fill="#FFF8EC"/><path d="M270,1300 Q380,1330 490,1300" stroke="#E9DCC4" stroke-width="5" fill="none"/><path d="M590,1300 Q700,1330 810,1300" stroke="#E9DCC4" stroke-width="5" fill="none"/>'
    return head, pillows

def bed_front_lower():
    blanket = (f'<path d="M170,1440 Q200,1400 300,1405 Q420,1385 540,1400 Q660,1385 780,1405 Q880,1400 910,1440 L920,1560 L160,1560Z" fill="url(#blank)"/>'
               f'<path d="M170,1440 Q200,1400 300,1405 Q420,1385 540,1400 Q660,1385 780,1405 Q880,1400 910,1440 L920,1560 L160,1560Z" fill="url(#quiltB)"/>')
    mattress = (f'<rect x="160" y="1540" width="760" height="120" rx="18" fill="{MAT}"/>'
                f'<path d="M175,1556 H905" stroke="{GOLD}" stroke-width="3" stroke-dasharray="10 7"/>'
                f'<g class="lbl"><rect x="455" y="1572" width="170" height="62" rx="8" fill="#EAD8AE"/>'
                f'<text x="540" y="1612" text-anchor="middle" font-family="Cormorant Garamond" font-weight="600" font-size="30" letter-spacing="4" fill="#1A1712">IMPERIA</text></g>'
                f'<rect x="180" y="1660" width="720" height="34" rx="8" fill="#1A1712"/>'
                f'<rect x="210" y="1694" width="22" height="34" rx="4" fill="{GOLD}"/><rect x="848" y="1694" width="22" height="34" rx="4" fill="{GOLD}"/>')
    return blanket + mattress

# ---------- room ----------
def city(y0, lit=True, w=480, x0=0, seed=5):
    rnd = random.Random(seed); s = ''; x = x0
    cols = ['#16130F', '#1E1A15', '#26201A']
    while x < x0 + w:
        bw = rnd.randint(40, 90); bh = rnd.randint(80, 260)
        s += f'<rect x="{x}" y="{y0-bh}" width="{bw}" height="{bh+400}" fill="{rnd.choice(cols)}"/>'
        if lit:
            for wy in range(y0 - bh + 14, y0 + 40, 26):
                for wx in range(x + 8, x + bw - 10, 18):
                    if rnd.random() < .45:
                        s += f'<rect x="{wx}" y="{wy}" width="8" height="12" fill="#FFD27A" opacity="{rnd.uniform(.6,1):.2f}"/>'
        x += bw + rnd.randint(2, 10)
    return s

def firework(cx, cy, col, t, rep=1.6, r=90, n=14):
    rays = ''.join(f'<line x1="{math.cos(a)*r*.35:.1f}" y1="{math.sin(a)*r*.35:.1f}" x2="{math.cos(a)*r:.1f}" y2="{math.sin(a)*r:.1f}" stroke="{col}" stroke-width="6" stroke-linecap="round"/>'
                   + f'<circle cx="{math.cos(a)*r*1.12:.1f}" cy="{math.sin(a)*r*1.12:.1f}" r="5" fill="{col}"/>'
                   for a in [2 * math.pi * k / n for k in range(n)])
    return P(cx, cy, A(f'<g>{rays}</g>', f'fw {rep}s ease-out {t}s infinite both'))

def room(final=False):
    s = f'<rect width="1080" height="1920" fill="url({"#wallB" if final else "#wall"})"/>'
    # wall texture stripes
    s += ''.join(f'<rect x="{x}" y="0" width="2" height="1640" fill="#C9AA5C" opacity=".14"/>' for x in range(0, 1080, 90))
    # window
    s += '<g><clipPath id="win%s"><path d="M300,1010 V760 Q300,640 540,640 Q780,640 780,760 V1010Z"/></clipPath>' % ('F' if final else '')
    s += f'<g clip-path="url(#win{"F" if final else ""})"><rect x="290" y="620" width="500" height="400" fill="url(#night)"/>'
    s += ''.join(f'<circle cx="{random.uniform(310,770):.0f}" cy="{random.uniform(650,860):.0f}" r="{random.uniform(1.5,3.5):.1f}" fill="#fff" style="animation:tw {random.uniform(1,2.5):.1f}s ease-in-out {-random.uniform(0,2):.1f}s infinite"/>' for _ in range(28))
    if final:
        for (cx, cy, c, t) in [(400, 740, '#FFD27A', 16.5), (660, 720, '#F7EFDD', 16.8), (540, 800, '#FFE7B0', 17.2), (430, 820, '#FFFFFF', 17.6), (690, 830, '#E9D3A6', 18.0)]:
            s += firework(cx, cy, c, t, 1.4, 80)
    else:
        s += firework(680, 730, '#FFD27A', 0.4, 2.2, 55) + firework(420, 760, '#F7EFDD', 1.3, 2.4, 45)
    s += f'<circle cx="680" cy="720" r="40" fill="#FFF3D0"/><circle cx="696" cy="710" r="38" fill="url(#night)"/>' if not final else ''
    s += city(1010, True, 520, 290, 7) + '</g>'
    s += '<path d="M300,1010 V760 Q300,640 540,640 Q780,640 780,760 V1010Z" fill="none" stroke="#E9D3A6" stroke-width="18"/><path d="M540,640 V1010 M300,830 H780" stroke="#E9D3A6" stroke-width="10"/>'
    s += '<rect x="270" y="1004" width="540" height="22" rx="6" fill="#E9D3A6"/></g>'
    # curtains
    s += f'<path d="M230,610 Q260,820 220,1060 L300,1060 Q330,820 300,610Z" fill="#EFE3CB"/><path d="M850,610 Q820,820 860,1060 L780,1060 Q750,820 780,610Z" fill="#EFE3CB"/>'
    s += '<path d="M230,610 Q260,820 220,1060" stroke="#CBB78F" stroke-width="6" fill="none"/><path d="M850,610 Q820,820 860,1060" stroke="#CBB78F" stroke-width="6" fill="none"/>'
    s += '<rect x="200" y="596" width="680" height="16" rx="8" fill="#E2B65C"/>'
    # garland
    s += '<path d="M40,560 Q540,700 1040,560" stroke="#1A1440" stroke-width="3" fill="none"/>'
    cols = ['#FFD27A', '#F7EFDD', '#FFE7B0', '#E9D3A6']
    for k in range(13):
        x = 80 + k * 77; tt = (x - 540) / 500; y = 560 + 140 * (1 - tt * tt) * .5 + 4
        c = cols[k % 4]
        s += f'<g style="animation:tw {random.uniform(.8,1.6):.1f}s ease-in-out {-random.uniform(0,1.5):.1f}s infinite"><circle cx="{x}" cy="{y+14}" r="26" fill="{c}" opacity=".25"/><ellipse cx="{x}" cy="{y+14}" rx="9" ry="13" fill="{c}"/></g>'
    # clock
    s += P(905, 820, '<circle r="78" fill="#F3E6C8" stroke="#E2B65C" stroke-width="10"/>' + ''.join(f'<rect x="-3" y="-66" width="6" height="14" fill="#2A1A14" transform="rotate({k*30})"/>' for k in range(12))
          + '<rect x="-5" y="-44" width="10" height="46" rx="5" fill="#2A1A14" transform="rotate(-6)"/><rect x="-4" y="-60" width="8" height="62" rx="4" fill="#2A1A14" transform="rotate(-6)"/>'
          + A('<rect x="-1.5" y="-62" width="3" height="70" fill="#C9AA5C"/>', 'spin 6s steps(60) 0s infinite', '50% 88.5%') + '<circle r="8" fill="#E2B65C"/>', 1)
    # floor + rug
    s += '<rect x="0" y="1640" width="1080" height="280" fill="url(#floor)"/>' + ''.join(f'<path d="M0,{y} H1080" stroke="#3A241E" stroke-width="3" opacity=".5"/>' for y in range(1680, 1920, 46))
    s += '<ellipse cx="540" cy="1790" rx="470" ry="90" fill="#E2B65C" opacity=".85"/><ellipse cx="540" cy="1790" rx="420" ry="70" fill="none" stroke="#FFF3D0" stroke-width="5" stroke-dasharray="14 10"/>'
    # nightstand + lamp
    s += '<rect x="20" y="1440" width="150" height="230" rx="14" fill="#2E2219"/><rect x="34" y="1500" width="122" height="60" rx="8" fill="#3A2B20"/><circle cx="95" cy="1530" r="7" fill="#E2B65C"/>'
    s += '<rect x="86" y="1330" width="16" height="110" fill="#E2B65C"/><path d="M40,1340 L150,1340 L126,1250 L64,1250Z" fill="#FFCF8A"/>'
    s += A('<circle cx="95" cy="1320" r="230" fill="url(#glowW)"/>', 'flick 3s ease-in-out infinite alternate')
    return s

# ---------- side bed (flying) ----------
def bed_side(sleep=True, flap=True, grapes=True):
    s = ''
    s += f'<rect x="-280" y="140" width="20" height="40" rx="5" fill="{GOLD}"/><rect x="250" y="140" width="20" height="40" rx="5" fill="{GOLD}"/>'
    s += f'<rect x="-300" y="40" width="600" height="110" rx="22" fill="{MAT}"/><path d="M-285,56 H285" stroke="{GOLD}" stroke-width="3" stroke-dasharray="10 7"/>'
    s += f'<rect x="90" y="72" width="150" height="54" rx="8" fill="#EAD8AE"/><text x="165" y="107" text-anchor="middle" font-family="Cormorant Garamond" font-weight="600" font-size="26" letter-spacing="3" fill="#1A1712">IMPERIA</text>'
    s += f'<rect x="-340" y="-170" width="70" height="320" rx="34" fill="url(#head)" stroke="#B8955A" stroke-width="5"/>' + ''.join(f'<circle cx="-305" cy="{y}" r="6" fill="#B8955A"/>' for y in (-120, -60, 0, 60))
    s += '<ellipse cx="-190" cy="16" rx="86" ry="40" fill="#FFF8EC"/>'
    # head on pillow
    s += P(-190, -38, sofia_head('closed'), .72, -18)
    # blanket body
    bl = 'M-140,46 Q-150,-30 -60,-44 Q60,-70 190,-40 Q290,-20 316,40 L330,120 Q300,150 270,120 Q220,160 160,128 Q100,150 40,124 Q-30,140 -90,120 Q-140,110 -140,46Z'
    hang = f'<path d="{bl}" fill="url(#blank)"/><path d="{bl}" fill="url(#quiltB)"/>'
    s += A(hang, 'flap .5s ease-in-out infinite alternate', '0% 30%') if flap else hang
    if grapes:
        s += bowl(-40, -70, True)
    return s

def zzz(x, y, t0, n=3, col='#FFF3D0'):
    out = ''
    for k in range(n):
        out += P(x, y, A(f'<text font-family="Cormorant Garamond" font-style="italic" font-weight="600" font-size="{46+k*14}" fill="{col}">Z</text>',
                         f'zz 2.4s ease-out {t0 + k*.7:.2f}s infinite both'))
    return out

# ---------- planet ----------
def pompom(x, y, h, col, glow, t):
    stem = f'<path d="M0,0 Q{random.uniform(-20,20):.0f},{-h/2} 0,{-h}" stroke="#8F7030" stroke-width="10" fill="none" stroke-linecap="round"/>'
    head = f'<circle cx="0" cy="{-h}" r="70" fill="url(#{glow})"/><circle cx="0" cy="{-h}" r="30" fill="{col}"/><circle cx="-9" cy="{-h-10}" r="9" fill="#fff" opacity=".7"/>'
    return P(x, y, A(stem + head, f'sway {random.uniform(2.2,3.4):.1f}s ease-in-out {-random.uniform(0,2):.1f}s infinite alternate', '50% 100%'))

def sheep(t, x0=900, y0=1270):
    wool = ''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFFDF6"/>' for cx, cy, r in [(-30, 0, 26), (0, -12, 30), (30, 0, 26), (-14, 16, 24), (16, 16, 24)])
    body = (f'<rect x="-26" y="22" width="9" height="30" rx="4" fill="#2A1A14"/><rect x="18" y="22" width="9" height="30" rx="4" fill="#2A1A14"/>'
            + wool + f'<ellipse cx="50" cy="-6" rx="20" ry="24" fill="#2A1A14"/><circle cx="56" cy="-10" r="4" fill="#fff"/><ellipse cx="40" cy="-26" rx="10" ry="6" fill="#2A1A14"/>')
    return P(x0, y0, A(body, f'hop 1.6s cubic-bezier(.4,0,.6,1) {t:.2f}s infinite both', '50% 100%'))

def pillow_moon(x, y, w, t):
    return P(x, y, A(f'<rect x="{-w/2}" y="{-w*.38}" width="{w}" height="{w*.76}" rx="{w*.3}" fill="url(#moonG)"/><rect x="{-w/2+8}" y="{-w*.38+8}" width="{w-16}" height="{w*.76-16}" rx="{w*.26}" fill="none" stroke="#C99A55" stroke-width="3" stroke-dasharray="7 6"/>',
                     f'bob {random.uniform(2.5,3.5):.1f}s ease-in-out {-t:.1f}s infinite alternate'))

def planet_scene():
    s = '<rect width="1080" height="1920" fill="url(#alien)"/>'
    s += ''.join(f'<circle cx="{random.uniform(0,1080):.0f}" cy="{random.uniform(0,1200):.0f}" r="{random.uniform(1.5,4):.1f}" fill="#fff" style="animation:tw {random.uniform(1,2.6):.1f}s ease-in-out {-random.uniform(0,2):.1f}s infinite"/>' for _ in range(90))
    # aurora
    for k, (c1, y) in enumerate([('#FFE7B0', 420), ('#F7EFDD', 520), ('#C9AA5C', 620)]):
        s += A(f'<path d="M-200,{y} Q200,{y-160} 540,{y} T1300,{y}" stroke="{c1}" stroke-width="90" fill="none" opacity=".35" filter="url(#soft)"/>', f'aur2 {4+k}s ease-in-out {-k}s infinite alternate')
    # ringed planet
    s += P(790, 760, A('<ellipse rx="230" ry="46" fill="none" stroke="#FFD79A" stroke-width="14" opacity=".55" transform="rotate(-18)"/><circle r="140" fill="url(#planetG)"/>'
                       '<path d="M-130,-30 Q0,-60 136,-10" stroke="#FFFFFF" stroke-opacity=".25" stroke-width="16" fill="none"/><path d="M-120,50 Q0,20 130,60" stroke="#5A4020" stroke-opacity=".3" stroke-width="18" fill="none"/>'
                       '<path d="M-226,30 A230,46 0 0 0 226,-30" fill="none" stroke="#FFD79A" stroke-width="14" transform="rotate(-18)"/>', 'bob 4s ease-in-out infinite alternate'))
    s += pillow_moon(170, 640, 110, .5) + pillow_moon(330, 540, 60, 1.4) + pillow_moon(960, 1010, 54, 2.1)
    # dunes
    s += '<path d="M0,1180 Q180,1080 380,1150 T760,1120 T1080,1140 V1920 H0Z" fill="url(#dune1)"/><path d="M0,1180 Q180,1080 380,1150 T760,1120 T1080,1140 V1920 H0Z" fill="url(#quilt)" opacity=".5"/>'
    for (x, y, h, c, g) in [(110, 1200, 230, '#FFE7B0', 'glowT'), (980, 1180, 280, '#F7EFDD', 'glowP'), (880, 1210, 170, '#FFE7B0', 'glowT'), (210, 1230, 150, '#F7EFDD', 'glowP')]:
        s += pompom(x, y, h, c, g, 0)
    s += '<path d="M0,1360 Q260,1250 560,1330 T1080,1300 V1920 H0Z" fill="url(#dune2)"/><path d="M0,1360 Q260,1250 560,1330 T1080,1300 V1920 H0Z" fill="url(#quilt)" opacity=".6"/>'
    # fence + sheep
    s += f'<g><rect x="870" y="1250" width="10" height="70" rx="4" fill="{GOLD}"/><rect x="940" y="1245" width="10" height="70" rx="4" fill="{GOLD}"/><rect x="860" y="1262" width="100" height="9" rx="4" fill="{GOLD}"/><rect x="860" y="1290" width="100" height="9" rx="4" fill="{GOLD}"/></g>'
    for k in range(3):
        s += sheep(9.9 + k * .53)
    s += '<path d="M0,1560 Q300,1460 620,1540 T1080,1500 V1920 H0Z" fill="url(#dune3)"/><path d="M0,1560 Q300,1460 620,1540 T1080,1500 V1920 H0Z" fill="url(#quilt)" opacity=".7"/>'
    for (x, y, h, c, g) in [(70, 1640, 300, '#FFD27A', 'glowW'), (1010, 1620, 240, '#FFE7B0', 'glowT')]:
        s += pompom(x, y, h, c, g, 0)
    return s

# ---------- CSS ----------
css = '''
@keyframes vOut{to{opacity:0;visibility:hidden}}
.sc{position:absolute;inset:0;overflow:hidden}
@keyframes blink{0%,30%,36%,62%,70%,100%{transform:scaleY(1)}33%,66%{transform:scaleY(.1)}}
@keyframes yawn{0%{transform:scale(0)}30%,70%{transform:scale(1.4)}100%{transform:scale(0)}}
@keyframes yawnHide{0%,5%{opacity:1}6%,94%{opacity:0}95%,100%{opacity:1}}
@keyframes nod{0%{transform:rotate(0)}25%{transform:rotate(9deg) translateY(6px)}35%{transform:rotate(1deg)}65%{transform:rotate(15deg) translateY(10px)}75%{transform:rotate(5deg)}100%{transform:rotate(20deg) translateY(16px)}}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes tw{0%,100%{opacity:.25}50%{opacity:1}}
@keyframes flick{from{opacity:.75}to{opacity:1}}
@keyframes fw{0%{transform:scale(0);opacity:0}10%{opacity:1}60%{opacity:1}100%{transform:scale(1.25);opacity:0}}
@keyframes zz{0%{transform:translate(0,0) scale(.4);opacity:0}20%{opacity:1}100%{transform:translate(70px,-200px) scale(1.2);opacity:0}}
@keyframes flap{from{transform:skewX(0) scaleY(1)}to{transform:skewX(-6deg) scaleY(1.03)}}
@keyframes bob{from{transform:translateY(0)}to{transform:translateY(-18px)}}
@keyframes sway{from{transform:rotate(-6deg)}to{transform:rotate(6deg)}}
@keyframes aur2{from{transform:translateX(-60px) scaleY(1)}to{transform:translateX(60px) scaleY(1.4)}}
@keyframes hop{0%{transform:translate(-260px,0)}35%{transform:translate(-120px,0)}55%{transform:translate(-20px,-120px) rotate(-8deg)}75%{transform:translate(90px,0)}100%{transform:translate(240px,0);opacity:0}}
@keyframes lift{0%{transform:translateY(0)}12%{transform:translate(-8px,-6px) rotate(-1deg)}24%{transform:translate(8px,-4px) rotate(1deg)}36%{transform:translate(-6px,-10px)}100%{transform:translateY(-1500px) scale(.55)}}
@keyframes camIn{from{transform:scale(1)}to{transform:scale(1.9) translateY(260px)}}
@keyframes glowLbl{0%,100%{filter:none}50%{filter:drop-shadow(0 0 18px #FFD27A) drop-shadow(0 0 40px #FFD27A)}}
@keyframes rise2{from{transform:translateY(0)}to{transform:translateY(1400px)}}
@keyframes cloudF{from{transform:translate(0,-700px)}to{transform:translate(var(--x),2300px)}}
@keyframes flyIn{0%{transform:translate(0,700px) rotate(-10deg) scale(.7)}100%{transform:translate(0,0) rotate(-4deg) scale(1)}}
@keyframes drift{from{transform:rotate(-4deg)}to{transform:rotate(3deg) translateY(-26px)}}
@keyframes land{0%{transform:translate(0,-900px) scale(.6) rotate(-8deg)}70%{transform:translate(0,20px) scale(1.02,.96) rotate(0)}85%{transform:translate(0,-12px)}100%{transform:none}}
@keyframes puff{0%{transform:scale(.2);opacity:0}30%{opacity:.9}100%{transform:scale(1.6);opacity:0}}
@keyframes grapeUp{0%{transform:translate(0,0) scale(1);opacity:1}100%{transform:translate(var(--gx),var(--gy)) scale(var(--gs));opacity:1}}
@keyframes moonGlow{0%,100%{opacity:.5}50%{opacity:1}}
@keyframes star2{0%{transform:translate(0,0);opacity:0}10%{opacity:1}100%{transform:translate(-700px,420px);opacity:0}}
@keyframes warpS{from{transform:rotate(0) scale(1)}to{transform:rotate(40deg) scale(1.6)}}
@keyframes zoomBed{0%{transform:scale(.15) rotate(-20deg);opacity:0}20%{opacity:1}100%{transform:scale(2.6) rotate(10deg);opacity:1}}
@keyframes bigN{0%{opacity:0;transform:scale(2.2)}25%{opacity:1;transform:scale(1)}80%{opacity:1}100%{opacity:0;transform:scale(.8)}}
@keyframes popUpF{0%{transform:translateY(420px)}70%{transform:translateY(-30px)}100%{transform:none}}
@keyframes armsUp{0%,100%{transform:rotate(0)}50%{transform:rotate(-12deg)}}
@keyframes jump{0%,100%{transform:translateY(0)}50%{transform:translateY(-40px)}}
@keyframes flash{0%{opacity:0}15%{opacity:1}100%{opacity:0}}
.cf{position:absolute;left:540px;top:1000px;z-index:60;border-radius:2px;opacity:0;animation:conf var(--d) cubic-bezier(.15,.7,.35,1) var(--t) forwards}
@keyframes conf{0%{opacity:1;transform:translate(0,0) rotate(0)}45%{opacity:1;transform:translate(var(--x),var(--y)) rotate(var(--r))}100%{opacity:0;transform:translate(calc(var(--x)*1.2),calc(var(--y) + 1100px)) rotate(calc(var(--r)*2.5))}}
.badge{position:absolute;right:56px;top:270px;z-index:70;width:150px;height:150px;border-radius:50%;background:rgba(12,11,9,.55);border:1.5px solid #C9AA5C;box-shadow:0 0 24px rgba(201,170,92,.35)}
.num{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:500 96px/1 "Cormorant Garamond",serif;color:#F7EBCB;opacity:0}
@keyframes numk{0%{opacity:0;transform:scale(1.6)}15%{opacity:1;transform:none}85%{opacity:1}100%{opacity:0;transform:scale(.7)}}
.say{position:absolute;left:70px;right:240px;z-index:75;text-align:left;font:500 74px/1.04 "Cormorant Garamond",serif;color:#FBF4E4;text-shadow:0 4px 26px rgba(0,0,0,.8)}
.say i{font-style:italic;color:#E8C77A}
.say.c{left:60px;right:60px;text-align:center}
.paper{position:absolute;inset:0;z-index:92;pointer-events:none;mix-blend-mode:multiply;opacity:.32}
.grain{position:absolute;inset:-50%;z-index:93;pointer-events:none;opacity:.12;mix-blend-mode:overlay;
 background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>");animation:grain .5s steps(5) infinite}
@keyframes grain{0%{transform:translate(0,0)}20%{transform:translate(-3%,2%)}40%{transform:translate(2%,-3%)}60%{transform:translate(-2%,-1%)}80%{transform:translate(3%,3%)}}
.flash{position:absolute;inset:0;z-index:95;background:#FFF6E2;opacity:0}
.pill2{position:absolute;left:0;right:0;top:1712px;text-align:center;z-index:76}
.pill2 span{display:inline-flex;gap:12px;align-items:center;padding:14px 28px;border-radius:40px;border:1.5px solid #C9AA5C;background:rgba(12,11,9,.7);font:600 22px Montserrat;color:#FFF8EA}
.pill2 b{color:#FFD27A}
'''

def say(txt, t0, top, out, cls='', size=None):
    st = f'font-size:{size}px;' if size else ''
    return f'<div class="say {cls}" style="top:{top}px;{st}animation:vOut .35s ease-in {out}s forwards">{words(txt, t0, .1)}</div>'

html = DEFS

# ===== SCENE 1: room 0 - 5.8 =====
s1 = room()
head_b, pillows = bed_front()
s1_bed = head_b + pillows
sof = (P(540, 1290, pajama_torso())
       + P(540, 1225, A(sofia_head('sleepy', 2.75, .7), 'nod 2.2s ease-in-out .9s both', '50% 100%'))
       + P(470, 1405, '<circle r="24" fill="%s"/>' % SKIN) + P(610, 1405, '<circle r="24" fill="%s"/>' % SKIN)
       + bowl(540, 1400))
s1_bed += sof + bed_front_lower().replace('<g class="lbl">', '<g style="animation:glowLbl .6s ease-in-out 4.0s 3">')
s1_bed += zzz(640, 1130, 3.0)
s1 += A(s1_bed, 'lift 1.7s cubic-bezier(.55,0,.4,1) 4.15s both', '50% 100%')
html += f'<div class="sc" style="animation:camIn 1.5s cubic-bezier(.6,0,.4,1) 4.4s both,vOut .3s ease-in 5.75s forwards;transform-origin:540px 820px">{svg(s1)}'
html += say('Sofía juró que este año <i>no</i> <i>se</i> <i>dormía</i> antes de las 12…', .3, 300, 3.9)
html += say('…pero su cama tenía <i>otros</i> <i>planes.</i>', 4.1, 300, 5.6)
html += '</div>'

# ===== SCENE 2: sky 5.7 - 9.8 =====
s2 = '<rect width="1080" height="1920" fill="url(#sky)"/>'
s2 += ''.join(f'<circle cx="{random.uniform(0,1080):.0f}" cy="{random.uniform(0,1100):.0f}" r="{random.uniform(1.5,3.8):.1f}" fill="#fff" style="animation:tw {random.uniform(1,2.6):.1f}s ease-in-out {-random.uniform(0,2):.1f}s infinite"/>' for _ in range(80))
s2 += A('<circle cx="840" cy="380" r="110" fill="url(#moonG)"/><circle cx="800" cy="350" r="18" fill="#E8C98A" opacity=".5"/><circle cx="880" cy="420" r="12" fill="#E8C98A" opacity=".5"/><circle cx="840" cy="380" r="220" fill="url(#glowW)" opacity=".5"/>', 'rise2 6s linear 5.7s both')
s2 += A('<g>' + city(1920, True, 1080, 0, 11) + '</g>', 'rise2 1.8s cubic-bezier(.4,0,.6,1) 5.7s both')
for k in range(3):
    s2 += P(random.uniform(200, 900), 200, A('<line x1="0" y1="0" x2="90" y2="-50" stroke="#fff" stroke-width="4" stroke-linecap="round"/><circle r="5" fill="#fff"/>', f'star2 1.1s ease-out {6.6 + k*1.0:.1f}s both'))
cloud_cols = ['#EFE3CB', '#D9C49A', '#BFA06A', '#F7EFDD']
def cloud(w, c):
    return (f'<g><ellipse cx="0" cy="0" rx="{w*.5}" ry="{w*.16}" fill="{c}"/><circle cx="{-w*.18}" cy="{-w*.1}" r="{w*.17}" fill="{c}"/><circle cx="{w*.08}" cy="{-w*.16}" r="{w*.22}" fill="{c}"/><circle cx="{w*.28}" cy="{-w*.06}" r="{w*.14}" fill="{c}"/>'
            f'<ellipse cx="0" cy="{w*.08}" rx="{w*.46}" ry="{w*.06}" fill="#000" opacity=".08"/></g>')
for k in range(9):
    w = random.uniform(260, 520)
    s2 += P(random.uniform(80, 1000), 0, A(cloud(w, random.choice(cloud_cols)), f'cloudF {random.uniform(2.2,3.6):.1f}s linear {5.7 + k*.45:.2f}s both'.replace('cloudF', 'cloudF'), '50% 50%').replace('animation:', f'--x:{random.uniform(-60,60):.0f}px;animation:'))
bed2 = bed_side() + zzz(-160, -160, 6.4, 3)
sparks = ''.join(f'<circle cx="{random.uniform(-280,280):.0f}" cy="{random.uniform(170,260):.0f}" r="{random.uniform(3,7):.1f}" fill="#FFD27A" style="animation:tw {random.uniform(.4,.9):.1f}s ease-in-out {-random.uniform(0,1):.1f}s infinite"/>' for _ in range(26))
s2 += P(540, 1080, A(A(bed2 + sparks, 'drift 1.4s ease-in-out 6.8s infinite alternate'), 'flyIn 1.2s cubic-bezier(.2,.8,.3,1) 5.7s both'), 1.25)
for k in range(5):
    w = random.uniform(300, 560)
    s2 += P(random.uniform(80, 1000), 0, A(cloud(w, random.choice(cloud_cols)), f'cloudF {random.uniform(1.6,2.4):.1f}s linear {6.0 + k*.7:.2f}s both').replace('animation:', f'--x:{random.uniform(-60,60):.0f}px;animation:'))
html += f'<div class="sc" style="opacity:0;animation:fadeIn .25s ease-out 5.65s forwards,vOut .3s ease-in 9.85s forwards">{svg(s2)}'
html += say('Volaron más allá de las nubes…', 6.0, 300, 7.7)
html += say('…hasta un planeta que <i>nadie</i> <i>ha</i> <i>visto</i> despierto.', 7.9, 300, 9.6)
html += '</div>'

# ===== SCENE 3: planet 9.8 - 14.6 =====
s3 = planet_scene()
bed3 = bed_side(flap=False, grapes=False)
s3 += P(500, 1420, '<ellipse cx="0" cy="190" rx="360" ry="40" fill="#000000" opacity=".35"/>')
s3 += P(500, 1420, A(A(bed3, 'land 1.0s cubic-bezier(.3,.7,.4,1) 9.8s both'), 'liftOff .8s cubic-bezier(.6,0,.9,.5) 13.8s forwards'), 1.0)
for k in range(6):
    s3 += P(500 + (k - 2.5) * 120, 1600, A('<circle r="56" fill="#F3E7CF" opacity=".7" filter="url(#blur3)"/>', f'puff .9s ease-out {10.5 + k*.02:.2f}s both'))
# the sheep's clock: almost midnight -> push the bed home
pass  # s3 = s3.replace("A(bed3, 'land 1.0s cubic-bezier(.3,.7,.4,1) 9.8s both')", "A(A(bed3, 'land 1.0s cubic-bezier(.3,.7,.4,1) 9.8s both'), 'liftOff .8s cubic-bezier(.6,0,.9,.5) 13.8s forwards')")
s3 += P(460, 1350, A(A(bowl(0, 0, True), 'land 1.0s cubic-bezier(.3,.7,.4,1) 9.8s both'), 'liftOff .8s cubic-bezier(.6,0,.9,.5) 13.8s forwards'))
ticks = ''.join(f'<rect x="-4" y="-180" width="8" height="{30 if k%3==0 else 16}" fill="#8F7030" transform="rotate({k*30})"/>' for k in range(12))
clock = ('<circle r="300" fill="url(#glowW)"/><circle r="205" fill="#F5EBD6" stroke="#E2B65C" stroke-width="16"/><circle r="182" fill="none" stroke="#C9AA5C" stroke-width="2"/>' + ticks
         + '<text y="-120" text-anchor="middle" font-family="Cormorant Garamond" font-weight="600" font-size="54" fill="#1A1712">XII</text>'
         + '<rect x="-7" y="-95" width="14" height="100" rx="7" fill="#1A1712" transform="rotate(-3)"/><rect x="-5" y="-150" width="10" height="155" rx="5" fill="#1A1712" transform="rotate(-6)"/>'
         + A('<rect x="-2" y="-165" width="4" height="190" fill="#B8955A"/>', 'secT 2.6s linear 12.0s both', '50% 86.8%') + '<circle r="14" fill="#E2B65C"/>')
s3 += P(450, 830, A(clock, 'pop .7s cubic-bezier(.3,1.5,.5,1) 11.9s both,shake .12s linear 13.2s 5'))
for k in range(3):
    sh = sheep(0, 0, 0).replace('animation:hop 1.6s cubic-bezier(.4,0,.6,1) 0.00s infinite both', f'animation:rushL .9s cubic-bezier(.3,.7,.4,1) {12.5 + k*.15:.2f}s both,hop2 .35s ease-in-out {13.4 + k*.1:.2f}s infinite')
    s3 += f'<g transform="translate({850 + k*80},{1500 + (k%2)*28}) scale(-1.15,1.15)">{sh}</g>'
css += """
@keyframes secT{from{transform:rotate(-60deg)}to{transform:rotate(-2deg)}}
@keyframes shake{0%,100%{transform:rotate(0)}25%{transform:rotate(-4deg)}75%{transform:rotate(4deg)}}
@keyframes liftOff{0%{transform:none}25%{transform:translate(0,12px)}100%{transform:translate(260px,-1300px) scale(.5) rotate(-12deg)}}
@keyframes rushL{from{transform:translate(-700px,0)}to{transform:translate(0,0)}}
@keyframes hop2{0%,100%{margin:0;translate:0 0}50%{translate:0 -40px}}
"""
s3 += zzz(330, 1270, 10.9, 3, '#FFFFFF')
html += f'<div class="sc" style="opacity:0;animation:fadeIn .3s ease-out 9.75s forwards,vOut .25s ease-in 14.6s forwards">{svg(s3)}'
html += say('Llegó al planeta donde viven las ovejas que <i>contamos</i> <i>para</i> <i>dormir…</i>', 10.1, 300, 11.95)
html += say('…pero hasta ellas saben que esta noche <i>¡no</i> <i>se</i> <i>duerme!</i>', 12.1, 300, 14.4)
html += '</div>'

# ===== SCENE 4: rush 14.6 - 16.45 =====
rays = ''.join(f'<path d="M540,960 L{540+1500*math.cos(math.radians(a)):.0f},{960+1500*math.sin(math.radians(a)):.0f} L{540+1500*math.cos(math.radians(a+4)):.0f},{960+1500*math.sin(math.radians(a+4)):.0f}Z" fill="{["#FFD27A","#F7EFDD","#FFE7B0","#C9AA5C","#E9D3A6"][i%5]}" opacity=".75"/>'
               for i, a in enumerate(range(0, 360, 12)))
s4 = '<rect width="1080" height="1920" fill="#0A0908"/>' + A(f'<g>{rays}</g>', 'warpS 1.9s linear 14.6s both', '50% 50%')
s4 += '<circle cx="540" cy="960" r="260" fill="#0A0908"/><circle cx="540" cy="960" r="300" fill="url(#glowW)"/>'
s4 += P(540, 960, A(P(0, 0, bed_side(flap=True, grapes=False), .6), 'zoomBed 1.85s cubic-bezier(.6,0,.9,.6) 14.6s both'))
nums = ''.join(f'<text x="540" y="1060" text-anchor="middle" font-family="Cormorant Garamond" font-weight="500" font-size="420" fill="#FFF3D0" stroke="#0A0908" stroke-width="10" paint-order="stroke" style="transform-box:fill-box;transform-origin:50% 50%;opacity:0;animation:bigN .6s ease-out {t}s both">{n}</text>'
               for n, t in [(3, 14.62), (2, 15.22), (1, 15.82)])
s4 += nums
html += f'<div class="sc" style="opacity:0;animation:fadeIn .1s linear 14.55s forwards,vOut .1s linear 16.45s forwards">{svg(s4)}</div>'

# ===== SCENE 5: celebration 16.4 - 22 =====
s5 = room(final=True)
hb, pl = bed_front()
fam = ''
fam += P(300, 1250, A(P(0, 0, adult_head('mama'), .95) + P(0, 140, '<path d="M-95,-50 Q-110,40 -110,120 L110,120 Q110,40 95,-50 Q0,-20 -95,-50Z" fill="#F6E6CF"/>'), 'popUpF .7s cubic-bezier(.3,1.4,.5,1) 16.7s both'))
fam += P(785, 1235, A(P(0, 0, adult_head('papa'), 1.0) + P(0, 145, '<path d="M-100,-50 Q-115,40 -115,120 L115,120 Q115,40 100,-50 Q0,-20 -100,-50Z" fill="#EADBC2"/>'), 'popUpF .7s cubic-bezier(.3,1.4,.5,1) 16.9s both'))
fam += P(395, 1350, A(P(0, 0, adult_head('bebe'), .6), 'popUpF .7s cubic-bezier(.3,1.4,.5,1) 17.1s both'))
arm = f'<rect x="-20" y="-190" width="40" height="200" rx="20" fill="{CREAM}" stroke="#E2C99A" stroke-width="3"/><circle cx="0" cy="-196" r="27" fill="{SKIN}"/>'
sofia5 = (P(0, 65, pajama_torso()) + P(0, 0, sofia_head('awake')) + P(-86, 110, A(arm, 'armsUp .5s ease-in-out 16.5s infinite', '50% 100%'), 1, -38) + P(86, 110, A(arm, 'armsUp .5s ease-in-out 16.75s infinite', '50% 100%'), 1, 38))
s5 += hb + pl + fam + P(540, 1225, A(sofia5, 'jump .5s ease-in-out 16.5s infinite', '50% 100%')) + bed_front_lower()
s5 += '<rect y="1560" width="1080" height="360" fill="#0A0908" opacity=".45"/>' + '<rect y="1520" width="1080" height="400" fill="#0A0908" style="opacity:0;animation:fadeIn .6s ease-out 19.3s forwards" fill-opacity=".9"/>'
conf = ''
for k in range(170):
    a = random.uniform(0, 2 * math.pi); sp = random.uniform(250, 1000)
    col = random.choice(['#FFD27A', '#F7EFDD', '#FFE7B0', '#FFFFFF', '#E9D3A6', '#C9AA5C'])
    conf += (f'<i class="cf" style="width:{random.choice([10,12,16])}px;height:{random.choice([10,20,28])}px;background:{col};--x:{math.cos(a)*sp:.0f}px;--y:{math.sin(a)*sp-300:.0f}px;'
             f'--r:{random.randint(-500,500)}deg;--d:{random.uniform(2.8,4.6):.1f}s;--t:{16.45 + random.uniform(0,.4):.2f}s"></i>')
html += f'<div class="sc" style="opacity:0;animation:fadeIn .05s linear 16.42s forwards">{svg(s5)}{conf}'
html += f'<div class="say c" style="top:290px;font-size:150px;line-height:1">{letters("¡Feliz", 16.7, .05)} <i>{letters("2027!", 17.0, .07)}</i></div>'
html += f'<div class="say c" style="top:460px;font-size:56px">{words("Hay camas que te llevan lejos… <br> <i>y</i> <i>siempre</i> <i>te</i> <i>traen</i> <i>a</i> <i>casa.</i>", 18.0, .1)}</div>'
html += '</div>'
html += '<div class="flash" style="animation:flash .5s ease-out 16.4s both"></div>'


# ===== SCENE 6: mini catálogo 19.9 - 28 =====
items=[('m7234','San Remo'),('m7201','San Remo Pillow top'),('m7213','San Remo Doble Pillow top'),('m7266','San Remo Pillow top Negro'),
       ('m7257','Therapy'),('m7163','Premium Pillow top'),('m7166','Premium Doble Pillow top')]
pos=[(285,640),(795,640),(285,880),(795,880),(285,1120),(795,1120),(540,1360)]
cg=''
for k,((f,n),(x,y)) in enumerate(zip(items,pos)):
    t=20.5+k*.34
    cg+=(f'<div class="ci" style="left:{x-230}px;top:{y-110}px;animation:pop .55s cubic-bezier(.3,1.6,.5,1) {t:.2f}s both">'
         f'<div class="glow"></div><img src="assets/ene27/{f}.png" alt=""><div class="cn">{n}</div></div>')
html += f"""<div class="sc cat" style="z-index:80;opacity:0;animation:fadeIn .45s ease-out 19.9s forwards">
<div class="catbg"></div>{dust(40,'rise',2)}
<div class="say c" style="top:290px;font-size:84px;line-height:1">{words("¡Feliz <i>2027!</i>", 20.1, .12)}</div>
<div class="say c" style="top:395px;font-size:46px;color:#E8D9B5">{words("Que cada noche del año <br> se sienta <i>Imperia.</i>", 20.4, .08)}</div>
{cg}
<img src="assets/logo.png" alt="" style="position:absolute;left:50%;top:1560px;width:250px;margin-left:-125px;z-index:5;animation:wIn .8s ease-out 23.4s both">
<div class="pill2" style="top:1700px;animation:wIn .8s ease-out 23.8s both"><span><svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="#E8C77A" stroke-width="1.7" stroke-linejoin="round"><path d="M3 9l1.5-5h15L21 9M3 9v11h18V9M3 9c0 1.7 1.3 3 3 3s3-1.3 3-3c0 1.7 1.3 3 3 3s3-1.3 3-3c0 1.7 1.3 3 3 3s3-1.3 3-3M9 20v-5h6v5"/></svg><span><b>¡Llegamos a donde estés!</b> En tiendas aliadas a nivel nacional.</span></span></div>
<div class="rif" style="top:1795px;z-index:5;animation:fadeIn .8s ease-out 24s both">{RIF}</div>
</div>"""
css += """
.catbg{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,#2A2117 0%,#120F0B 55%,#070605 100%)}
.catbg:after{content:"";position:absolute;inset:40px;border:1.5px solid rgba(201,170,92,.45);border-radius:26px}
.ci{position:absolute;width:460px;height:230px;z-index:4;display:flex;flex-direction:column;align-items:center;justify-content:flex-end}
.ci img{max-width:400px;max-height:150px;object-fit:contain;filter:drop-shadow(0 18px 18px rgba(0,0,0,.6));position:relative;z-index:2}
.ci .glow{position:absolute;left:50%;top:50%;width:420px;height:200px;margin:-120px 0 0 -210px;background:radial-gradient(ellipse,rgba(232,199,122,.28),rgba(232,199,122,0) 70%)}
.cn{margin-top:12px;font:600 21px Montserrat;letter-spacing:.18em;text-transform:uppercase;color:#E8C77A;position:relative;z-index:2}
@keyframes pop{0%{opacity:0;transform:scale(.2) translateY(60px)}60%{opacity:1}100%{opacity:1;transform:none}}
"""

# countdown badge 10..4
badge = '<div class="badge" style="animation:vOut .2s linear 14.5s forwards">'
for n, t, d in [(10, 0, 2.1), (9, 2.1, 2.05), (8, 4.15, 1.75), (7, 5.9, 1.95), (6, 7.85, 1.95), (5, 9.8, 2.35), (4, 12.15, 2.4)]:
    badge += f'<div class="num" style="animation:numk {d}s ease-out {t}s both">{n}</div>'
html += badge + '</div>'
html += ('<svg class="paper" viewBox="0 0 1080 1920" width="1080" height="1920"><rect width="1080" height="1920" filter="url(#paper)"/></svg><div class="grain"></div>')

open(OUT + 'reel-31-dic.html', 'w').write(H.format(title='Reel 31 dic · Imperia (elegante + catálogo)', css=css, html=html, T=T, bgs='[]').replace('<div class="frame"></div>', ''))
print('ok', len(html))
