# Diseño de sonido original (sintetizado, sin samples ni derechos de terceros) para «No seas sapo».
# Uso: python3 sfx_estreno.py  → Reel_Estreno_Sin_Spoilers.wav (31.2 s)
import numpy as np, wave
SR=44100; DUR=31.2; N=int(SR*DUR); t=np.arange(N)/SR
rng=np.random.default_rng(7)
mix=np.zeros((N,2))
def env(a,d,length):
    n=int(length*SR); x=np.arange(n)/SR
    return np.minimum(1,x/max(a,1e-4))*np.exp(-x/max(d,1e-4))
def lowpass(x,cut):
    if np.ndim(cut)==0:
        from scipy.signal import lfilter
        a=np.exp(-2*np.pi*cut/SR); return lfilter([1-a],[1,-a],x)
    a=np.exp(-2*np.pi*np.asarray(cut)/SR); y=np.zeros_like(x); acc=0.0
    for i in range(len(x)): acc=(1-a[i])*x[i]+a[i]*acc; y[i]=acc
    return y
def add(sig,start,gain=1.0,pan=0.0):
    i=int(start*SR); j=min(N,i+len(sig)); s=sig[:j-i]*gain
    mix[i:j,0]+=s*(1-max(0,pan)); mix[i:j,1]+=s*(1+min(0,pan))
def saw(f,n): ph=np.cumsum(np.full(n,f)/SR); return 2*(ph%1)-1
# 1) drone de tensión 0–11.45 con subida
n=int(14.45*SR); x=np.arange(n)/SR; f=41*(1+.18*(x/14.45)**2)
dr=(np.sin(2*np.pi*np.cumsum(f)/SR)+.6*np.sin(2*np.pi*np.cumsum(f*1.5)/SR)+.4*np.sin(2*np.pi*np.cumsum(f*2.01)/SR))
dr*=np.minimum(1,x/1.5)*(.35+.65*(x/14.45)**1.5)
wind=lowpass(rng.standard_normal(n),300)*1.2*np.minimum(1,x/2)
add(dr*.5+wind*.25,0)
# 2) truenos
for tt,g in [(.55,.6),(1.25,.6),(1.95,.6),(2.65,.6),(3.35,.6),(4.05,.6),(5.2,1.0)]:
    m=int(2.5*SR); rum=lowpass(rng.standard_normal(m),120)*env(.02,.7,2.5)*3
    add(rum,tt,.9*g)
# 3) chispazos eléctricos
def crackle(length,dens=.02,gain=1):
    m=int(length*SR); s=np.zeros(m); k=rng.random(m)<dens; s[k]=rng.uniform(-1,1,k.sum())
    s=s-lowpass(s,1500); s*=np.minimum(1,np.arange(m)/(.01*SR))*np.minimum(1,(m-np.arange(m))/(.05*SR)); return s*gain
for tt,L,g in [(.55,.3,1),(1.25,.3,1),(1.95,.3,1),(2.65,.3,1),(3.35,.3,1),(4.05,.3,1),(5.2,.4,1),(6.0,.2,.8),(7.75,.3,1),(10.6,.2,.8),(13.05,.55,1),(14.6,.2,.9),(15.6,.4,.9),(17.4,.2,.7),(18.1,.4,.8),(19.7,.4,.8),(21.3,.4,.8),(23.0,.2,.7),(23.4,1.2,.7),(25.9,.5,.9)]:
    add(crackle(L,.05,g),tt,.6,pan=rng.uniform(-.5,.5))
m=int(4.3*SR); x=np.arange(m)/SR; add(crackle(4.3,.012,1)*(.2+.8*np.minimum(1,x/1.5)),6.3,.4)   # logo electrificado

# 4) notificación
for k,(fq,d) in enumerate([(1568,.0),(2093,.11)]):
    m=int(.35*SR); x=np.arange(m)/SR; add(np.sin(2*np.pi*fq*x)*np.exp(-x/.09)*.5,11.1+d)
# 5) glitch
m=int(.6*SR); x=np.arange(m)/SR; sq=np.sign(np.sin(2*np.pi*(300+2500*rng.random())*x*(1+3*np.floor(x*30)%3)))
add(np.round(sq*rng.random(m)*4)/4*.25,12.5)
# 6) BRAAM
def braam(length=2.2,f0=55):
    m=int(length*SR); x=np.arange(m)/SR
    s=sum(saw(f0*r,m)*a for r,a in [(1,1),(1.005,.8),(2,.5),(1.5,.45),(.5,.7)])
    s=lowpass(s,420)*np.minimum(1,x/.03)*np.exp(-x/.9); return s
add(braam(2.4,49),15.6,.55)
add(braam(2.6,46),23.05,.6)
add(braam(2.6,52),25.9,.45)
# 7) golpes (impactos graves)
def boom(length=1.4):
    m=int(length*SR); x=np.arange(m)/SR; f=70*np.exp(-x*6)+38
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x/.35)
for tt in (5.2,6.0,10.6,14.6,17.4,23.0,25.9): add(boom(),tt,.9)
for tt in (18.1,19.7,21.3): add(boom(.8),tt,.6)
# 8) whooshes antes de cada corte
for tt in (6.0,10.6,14.6,17.4,23.0):
    m=int(.45*SR); x=np.arange(m)/SR; w=rng.standard_normal(m); w=w-lowpass(w,400+3000*(x/.45)); add(w*(x/.45)**2*.25,tt-.45)
# 9) pulso rítmico 12.1–18.8
for k in np.arange(16.2,23.0,.8): add(boom(.4)*.5,k,.35)
# 10) campanita final en el logo
for fq,d in [(1318,0),(1760,.08),(2637,.16)]:
    m=int(1.6*SR); x=np.arange(m)/SR; add(np.sin(2*np.pi*fq*x)*np.exp(-x/.5)*.22,24.75+d)
    add(np.sin(2*np.pi*fq*x)*np.exp(-x/.5)*.15,27.2+d)
# 11) transformación: barrido ascendente brillante
m=int(.6*SR); x=np.arange(m)/SR; add(np.sin(2*np.pi*np.cumsum(400+2600*(x/.6)**2)/SR)*np.exp(-((x-.45)/.2)**2)*.25,24.2)
# master
mix=np.tanh(mix*1.1); mix/=np.max(np.abs(mix))*1.12
fade=np.ones(N); fn=int(.8*SR); fade[-fn:]=np.linspace(1,0,fn); mix*=fade[:,None]
with wave.open('Reel_Estreno_Sin_Spoilers.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype('<i2').tobytes())
print('wav ok')
