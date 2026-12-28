# Pista procedural (sin samples): pulso suave + barridos + campanita de diciembre. 20 s.
import numpy as np; import wave
SR=44100; D=20.0; t=np.arange(int(SR*D))/SR; y=np.zeros_like(t)
def env(n,a=.005,r=.3): x=np.arange(n)/SR; return np.minimum(1,x/a)*np.exp(-x/r)
def tone(f,st,dur,amp,r=.35):
    n=int(dur*SR); i=int(st*SR); x=np.arange(n)/SR; s=(np.sin(2*np.pi*f*x)+.3*np.sin(4*np.pi*f*x))*env(n,.004,r)*amp; y[i:i+n]+=s[:len(y)-i]
bpm=100; beat=60/bpm
chords=[[261.6,329.6,392.0],[220.0,261.6,329.6],[174.6,220.0,261.6],[196.0,246.9,293.7]]
k=0; b=0.0
while b<17.2:
    c=chords[(k//4)%4]; tone(c[k%3]*2,b,.5,.10,.25)
    if k%2==0: tone(c[0]/2,b,.8,.12,.5)
    b+=beat/2; k+=1
for T in [3.4,6.8,10.2,13.6,17.2]:   # barrido en cada cambio de escena
    n=int(.5*SR); i=int((T-.3)*SR); nz=np.random.randn(n); f=np.linspace(0,1,n)
    sw=np.convolve(nz,np.ones(30)/30,'same')*np.sin(np.pi*f)**2*.25; y[i:i+n]+=sw
for j,f in enumerate([1046.5,1318.5,1568.0,2093.0]): tone(f,13.7+j*.12,1.6,.12,.8)   # campanitas al llegar a diciembre
for j,f in enumerate([523.3,659.3,784.0]): tone(f,17.4,2.5,.12,1.0)               # acorde final
y=y/np.max(np.abs(y))*.8; fade=int(.8*SR); y[-fade:]*=np.linspace(1,0,fade)
w=wave.open("reel_yo_de_enero.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y*32767).astype(np.int16).tobytes()); w.close(); print("ok")
