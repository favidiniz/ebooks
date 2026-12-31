import numpy as np, wave
from scipy.signal import butter, sosfilt, fftconvolve
SR = 44100; T = 28.0; N = int(SR * T)
rng = np.random.default_rng(31)
L = np.zeros(N); R = np.zeros(N)
def t_arr(d): return np.arange(int(d * SR)) / SR
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)
def hz(n): return 440 * 2 ** ((n - 69) / 12)
def add(sig, t0, gain=1.0, pan=0.0):
    i = int(t0 * SR)
    if i >= N: return
    s = sig[:N - i] * gain
    L[i:i + len(s)] += s * np.sqrt((1 - pan) / 2) * 1.414
    R[i:i + len(s)] += s * np.sqrt((1 + pan) / 2) * 1.414
def env_exp(d, a, k):
    t = t_arr(d); e = np.exp(-t * k); na = max(1, int(a * SR)); e[:na] *= np.linspace(0, 1, na); return e

def musicbox(n, d=1.6):
    t = t_arr(d); f = hz(n)
    s = np.sin(2*np.pi*f*t) + .45*np.sin(2*np.pi*f*3.01*t)*np.exp(-t*7) + .25*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*12)
    return s * env_exp(d, .002, 3.2)
def bell(n, d=2.5):
    t = t_arr(d); f = hz(n)
    s = sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*k) for a, m, k in [(1,1,1.6),(.6,2.76,3),(.4,5.4,5),(.25,8.9,8)])
    return s * env_exp(d, .002, .5)
def piano(n, d=2.2):
    t = t_arr(d); f = hz(n)
    s = sum(a*np.sin(2*np.pi*f*m*t + .3*np.sin(2*np.pi*f*t)) for a, m in [(1,1),(.5,2),(.25,3),(.12,4)])
    return lp(s * env_exp(d, .004, 2.2), 3500)
def pad(notes, d, a=1.0):
    t = t_arr(d); s = np.zeros(len(t))
    for n in notes:
        for det in (-.004, 0, .004):
            s += np.sin(2*np.pi*hz(n)*(1+det)*t)
    e = np.minimum(1, np.minimum(t/a, (d-t)/a)); return lp(s*e, 2200) / (3*len(notes))
def noise(d): return rng.standard_normal(int(d*SR))
def pop(f=180):
    t = t_arr(.18); return (np.sin(2*np.pi*f*t*np.exp(-t*12))*np.exp(-t*30) + .4*hp(noise(.18),2000)*np.exp(-t*60))
def crinkle(d):
    s = np.zeros(int(d*SR))
    for _ in range(int(d*90)):
        i = rng.integers(0, len(s)-800); s[i:i+800] += hp(noise(.0182), 2500)[:800]*np.exp(-np.arange(800)/120)*rng.uniform(.3,1)
    return s
def whoosh(d, up=True):
    t = t_arr(d); x = noise(d); e = np.sin(np.pi*t/d)**2
    out = np.zeros(len(t)); seg = 2048
    for i in range(0, len(t), seg):
        fc = 300 + (4000 if up else -0)*(i/len(t)) if up else 3500 - 3000*(i/len(t))
        out[i:i+seg] = bp(x[i:i+seg+512], max(200, fc*.6), min(15000, fc*1.6))[:len(out[i:i+seg])]
    return out * e
def click():
    t = t_arr(.12); return hp(noise(.12), 3000)*np.exp(-t*90) + .5*np.sin(2*np.pi*1800*t)*np.exp(-t*120)
def tick(f=900):
    t = t_arr(.25); return np.sin(2*np.pi*f*t)*np.exp(-t*40) + .8*np.sin(2*np.pi*60*t)*np.exp(-t*9)
def boom():
    t = t_arr(3.0); return np.sin(2*np.pi*(45 + 80*np.exp(-t*8))*t)*np.exp(-t*1.4)
def cymbal(d=3.5):
    t = t_arr(d); return hp(noise(d), 5000)*np.exp(-t*1.1)

# --- room 0-4.15: lullaby + clock ticks
mel = [74, 78, 81, 78, 76, 74, 76, 78, 69, 74, 78, 81]
for k, n in enumerate(mel): add(musicbox(n), .15 + k*.33, .2, .3*np.sin(k))
for k, n in enumerate([50, 57, 55]): add(piano(n, 2.0), .15 + k*1.33, .16)
for k in range(4): add(tick(1400), .5 + k*1.0, .07)
for k in range(10): add(bell(93 + (k % 3)*2, .8), 4.0 + k*.04, .05)
rt = t_arr(1.6); add(lp(noise(1.6), 200)*(rt/1.6), 4.15, .5)
add(whoosh(1.6), 4.3, .35)
# --- flight 5.7-9.8
add(pad([62, 66, 69, 74], 4.4, 1.0), 5.6, .55)
for k in range(20): add(bell([86, 90, 93, 98][k % 4], 1.2), 5.8 + k*.2, .06, (k % 2)*.6 - .3)
for k, n in enumerate([74, 78, 81, 86, 83, 81, 78, 81]): add(piano(n, 1.6), 5.8 + k*.5, .16)
for t0 in (6.6, 7.6, 8.6): add(bell(102, 1.5), t0, .1, .5); add(whoosh(.8), t0 - .1, .12)
add(whoosh(1.0), 9.3, .3)
# --- planet 9.8-14.6
add(pad([59, 62, 66, 71], 4.9, .8), 9.8, .5)
add(boom()[:int(.6*SR)]*np.linspace(1, 0, int(.6*SR)), 10.45, .5)
for k, n in enumerate([71, 74, 78, 76, 74, 71, 69, 71]): add(musicbox(n + 12), 10.0 + k*.3, .14)
def boing(f0=300):
    t = t_arr(.35); return np.sin(2*np.pi*(f0 + 250*np.sin(t*18))*t)*np.exp(-t*9)
for k in range(3):
    t0 = 9.9 + k*.53 + .88
    while t0 < 14.4: add(boing(260 + k*40), t0, .14, .5); t0 += 1.6
scale = [74, 76, 78, 79, 81, 83, 85, 86, 88, 90, 91, 93]
add(bell(98, 1.4), 11.9, .16)
for k in range(8): add(tick(1500 if k % 2 else 1200), 12.0 + k*.3, .18)
for k, n in enumerate([81, 77, 79, 72, 72, 79, 81, 77]): add(bell(n, 1.0), 13.2 + k*.07, .1)
for k in range(6): add(boing(320 + k*30), 13.3 + k*.1, .1, .5)
# --- rush 14.6-16.4
add(whoosh(1.8), 14.6, .45)
for i, t0 in enumerate([14.62, 15.22, 15.82]):
    add(tick(900 + i*200), t0, .55); add(bell(81 + i*5, 1.0), t0, .14)
rt = t_arr(1.8); add(hp(noise(1.8), 1500)*(rt/1.8)**2, 14.6, .22)
# --- 12! 16.4-22
add(boom(), 16.4, .9); add(cymbal(), 16.4, .3)
for t0 in (16.5, 16.8, 17.2, 17.6, 18.0, 19.4, 19.8):
    add(hp(noise(.5), 3000)*np.exp(-t_arr(.5)*8)*(rng.random(int(.5*SR)) > .7), t0 + .2, .25, rng.uniform(-.6, .6))
prog = [[62, 66, 69, 74], [67, 71, 74, 79], [64, 67, 71, 76], [69, 73, 76, 81], [62, 66, 69, 74]]
for k, ch in enumerate(prog):
    t0 = 16.4 + k*1.12
    add(pad(ch, 1.5, .15), t0, .45)
    for j, n in enumerate(ch): add(bell(n + 12, 1.6), t0 + j*.09, .1, (j - 1.5)*.3)
    add(piano(ch[0] - 24, 1.8), t0, .25)
for k in range(24): add(musicbox([86, 90, 93, 98, 93, 90][k % 6], .8), 16.6 + k*.2, .08, np.sin(k)*.5)
for k in range(7):
    add(pop(220 + k*30), 20.5 + k*.34, .5, (k % 2)*.6 - .3); add(bell(86 + [0,2,4,5,7,9,11][k], 1.2), 20.5 + k*.34, .12)
for k, ch in enumerate([[62, 66, 69, 74], [67, 71, 74, 79], [69, 73, 76, 81], [62, 66, 69, 74]]):
    add(pad(ch, 2.2, .3), 22.0 + k*1.5, .4); add(piano(ch[0] - 12, 2.2), 22.0 + k*1.5, .2)
    for j, n in enumerate(ch): add(musicbox(n + 12, 1.2), 22.0 + k*1.5 + j*.18, .07)
add(bell(98, 3.0), 23.4, .15)
# ---- mix
ir = rng.standard_normal(int(2.2*SR))*np.exp(-t_arr(2.2)*2.8)*.03
Lw = fftconvolve(L, ir)[:N]; Rw = fftconvolve(R, ir[::-1])[:N]
mixL = L + Lw*.6; mixR = R + Rw*.6
fade = np.ones(N); nf = int(1.6*SR); fade[-nf:] = np.linspace(1, 0, nf)
m = max(np.abs(mixL).max(), np.abs(mixR).max())
st = (np.stack([mixL, mixR], 1) * fade[:, None] / m * .89)
with wave.open('/home/user/ebooks/carrusel-imperia/export-reel-31-dic/musica-31-dic.wav', 'w') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype(np.int16).tobytes())
print('ok')
