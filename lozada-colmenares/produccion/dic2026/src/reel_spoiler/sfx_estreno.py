# Diseño de sonido original (sintetizado, sin samples ni derechos de terceros) para el reel del estreno.
# Uso: python3 sfx_estreno.py  → Reel_Estreno_Sin_Spoilers.wav (19.8 s)
import numpy as np, wave
from scipy.signal import lfilter
SR=44100; DUR=19.8; N=int(SR*DUR)
rng=np.random.default_rng(7)
mix=np.zeros((N,2))
def env(a,d,length):
    n=int(length*SR); x=np.arange(n)/SR
    return np.minimum(1,x/max(a,1e-4))*np.exp(-x/max(d,1e-4))
def lowpass(x,cut):
    a=np.exp(-2*np.pi*cut/SR); return lfilter([1-a],[1,-a],x)
def add(sig,start,gain=1.0,pan=0.0):
    i=int(start*SR); j=min(N,i+len(sig)); s=sig[:j-i]*gain
    mix[i:j,0]+=s*(1-max(0,pan)); mix[i:j,1]+=s*(1+min(0,pan))
def saw(f,n): ph=np.cumsum(np.full(n,f)/SR); return 2*(ph%1)-1
def crackle(length,dens=.02,gain=1):
    m=int(length*SR); s=np.zeros(m); k=rng.random(m)<dens; s[k]=rng.uniform(-1,1,k.sum())
    s=s-lowpass(s,1500); s*=np.minimum(1,np.arange(m)/(.01*SR))*np.minimum(1,(m-np.arange(m))/(.05*SR)); return s*gain
def braam(length=2.2,f0=55):
    m=int(length*SR); x=np.arange(m)/SR
    s=sum(saw(f0*r,m)*a for r,a in [(1,1),(1.005,.8),(2,.5),(1.5,.45),(.5,.7)])
    return lowpass(s,420)*np.minimum(1,x/.03)*np.exp(-x/.9)
def boom(length=1.4):
    m=int(length*SR); x=np.arange(m)/SR; f=70*np.exp(-x*6)+38
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x/.35)
# 1) drone de tensión 0–8.95 (collage y recepción)
n=int(8.95*SR); x=np.arange(n)/SR; f=41*(1+.18*(x/8.95)**2)
dr=(np.sin(2*np.pi*np.cumsum(f)/SR)+.6*np.sin(2*np.pi*np.cumsum(f*1.5)/SR)+.4*np.sin(2*np.pi*np.cumsum(f*2.01)/SR))
dr*=np.minimum(1,x/1.2)*(.35+.65*(x/8.95)**1.5)
add(dr*.5+lowpass(rng.standard_normal(n),300)*.3*np.minimum(1,x/2),0)
# 2) truenos: un rayo por lugar + golpe final del collage
for tt,g in [(.4,.6),(.95,.6),(1.5,.6),(2.05,.6),(2.6,.6),(3.15,.6),(4.3,1.0)]:
    m=int(2.2*SR); add(lowpass(rng.standard_normal(m),120)*env(.02,.6,2.2)*3,tt,.9*g)
# 3) chispazos
for tt,L,g in [(.4,.3,1),(.95,.3,1),(1.5,.3,1),(2.05,.3,1),(2.6,.3,1),(3.15,.3,1),(4.3,.4,1),(5.0,.2,.8),(6.75,.3,1),(9.0,.2,.7),(9.6,.4,.8),(10.8,.4,.8),(12.0,.4,.8),(13.45,1.5,.7),(16.3,.5,.9)]:
    add(crackle(L,.05,g),tt,.6,pan=rng.uniform(-.5,.5))
m=int(3.7*SR); x=np.arange(m)/SR; add(crackle(3.7,.012,1)*(.2+.8*np.minimum(1,x/1.5)),5.3,.4)   # logo electrificado
# 4) graves: braam del villano y del cierre
add(braam(2.6,46),13.45,.6); add(braam(2.4,52),16.3,.45)
for tt in (4.3,5.0,9.0,13.4,16.3): add(boom(),tt,.9)
for tt in (9.6,10.8,12.0): add(boom(.8),tt,.6)
# 5) whooshes antes de cada corte
for tt in (5.0,9.0,13.4):
    m=int(.45*SR); x=np.arange(m)/SR; w=rng.standard_normal(m); w=w-lowpass(w,1200); add(w*(x/.45)**2*.25,tt-.45)
# 6) pulso suave en los imprevistos
for k in np.arange(9.4,13.4,.8): add(boom(.4)*.5,k,.35)
# 7) transformación: barrido ascendente + campanitas
m=int(.6*SR); x=np.arange(m)/SR; add(np.sin(2*np.pi*np.cumsum(400+2600*(x/.6)**2)/SR)*np.exp(-((x-.45)/.2)**2)*.25,14.6)
for fq,d in [(1318,0),(1760,.08),(2637,.16)]:
    m=int(1.6*SR); x=np.arange(m)/SR; s=np.sin(2*np.pi*fq*x)*np.exp(-x/.5)
    add(s*.22,15.15+d); add(s*.15,17.4+d)
# master
mix=np.tanh(mix*1.1); mix/=np.max(np.abs(mix))*1.12
fade=np.ones(N); fn=int(.8*SR); fade[-fn:]=np.linspace(1,0,fn); mix*=fade[:,None]
with wave.open('Reel_Estreno_Sin_Spoilers.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype('<i2').tobytes())
print('wav ok')
