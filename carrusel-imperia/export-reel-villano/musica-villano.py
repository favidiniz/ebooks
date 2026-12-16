import numpy as np, wave
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100
T = 25.0
N = int(SR * T)
rng = np.random.default_rng(7)
L = np.zeros(N); R = np.zeros(N)


def t_arr(d): return np.arange(int(d * SR)) / SR
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)
def hz(n): return 440 * 2 ** ((n - 69) / 12)   # midi -> Hz


def add(sig, t0, gain=1.0, pan=0.0):
    i = int(t0 * SR)
    if i >= N: return
    s = sig[:N - i] * gain
    L[i:i + len(s)] += s * np.sqrt((1 - pan) / 2) * 1.414
    R[i:i + len(s)] += s * np.sqrt((1 + pan) / 2) * 1.414


def saw(f, d, det=0.0):
    t = t_arr(d)
    return 2 * ((t * f * (1 + det)) % 1) - 1


def env(d, a, r, sus=1.0):
    n = int(d * SR); e = np.ones(n) * sus
    na = max(1, int(a * SR)); nr = max(1, int(r * SR))
    e[:na] = np.linspace(0, sus, na)
    e[-nr:] *= np.linspace(1, 0, nr)
    return e


# ---------- reverb IR ----------
ir_t = t_arr(2.8)
IR = rng.standard_normal(len(ir_t)) * np.exp(-ir_t / 0.75)
IR = lp(IR, 5000); IR /= np.abs(IR).sum() / 6


# ---------- 1. dark drone 0 - 14.6 ----------
def drone(d, notes, cut):
    x = sum(saw(hz(n), d, dt) for n in notes for dt in (-.004, 0, .005))
    return lp(x, cut, 4) * env(d, 1.5, 1.0) / (len(notes) * 3)

add(drone(14.7, [26, 38, 45], 260), 0, .55, -.2)
add(drone(14.7, [26, 38, 45], 300), 0, .55, .2)

# ---------- 2. pulsing ostinato (low strings) 3.6 - 14.4, 132 bpm 8ths ----------
bpm = 132; e8 = 60 / bpm / 2
seq = [38, 38, 50, 38, 38, 49, 38, 46]   # D D D' D D C#' D Bb
t = 3.6; k = 0
while t < 14.35:
    n = seq[k % len(seq)]
    d = e8 * .9
    x = (saw(hz(n), d) + saw(hz(n), d, .006)) * env(d, .005, .06)
    x = lp(x, 900 + 600 * min(1, (t - 3.6) / 10), 2)
    acc = 1.0 if k % 4 == 0 else .7
    add(x, t, .22 * acc, (-.3 if k % 2 else .3))
    t += e8; k += 1

# ---------- 3. ticking hi-hat clock 7 - 14.4 ----------
t = 7.0; k = 0
while t < 14.35:
    d = .05
    x = hp(rng.standard_normal(int(d * SR)), 7000) * np.exp(-t_arr(d) / .012)
    add(x, t, .12 if k % 2 == 0 else .06, .4)
    t += e8; k += 1


# ---------- thunder ----------
def thunder(d=3.0, big=1.0):
    n = int(d * SR); tt = t_arr(d)
    crack = hp(rng.standard_normal(n), 1500) * np.exp(-tt / .05)
    rumble = lp(rng.standard_normal(n), 140, 2) * (np.exp(-tt / (.9 * big)) * (1 - np.exp(-tt / .04)))
    rumble *= 1 + .6 * np.sin(2 * np.pi * 3.1 * tt) * np.exp(-tt)
    return crack * .5 + rumble * 4.5 * big

for tb, g in [(0.35, .7), (1.25, .55), (2.3, .65), (3.75, 1.2), (5.0, .6), (5.9, .5)]:
    add(thunder(3.2, 1.3 if g > 1 else 1.0), tb, g, rng.uniform(-.5, .5))


# ---------- electric zaps / crackle ----------
def zap(d=.5):
    n = int(d * SR); tt = t_arr(d)
    x = rng.standard_normal(n) * (rng.random(n) < .25)
    x = bp(x, 1800, 9000) * np.exp(-tt / (d / 3))
    buzz = np.sign(np.sin(2 * np.pi * 120 * tt)) * np.exp(-tt / (d / 2.5)) * .25
    return x * 1.4 + lp(buzz, 3000)

for tb in [0.35, 1.25, 2.3, 3.75, 5.0, 5.9]:
    add(zap(.6), tb, .45, rng.uniform(-.6, .6))
# crawling crackle 7.2-10
t = 7.2
while t < 10.0:
    d = rng.uniform(.05, .18)
    add(zap(d), t, rng.uniform(.15, .35), rng.uniform(-.8, .8))
    t += rng.uniform(.06, .2)


# ---------- braams on the three words ----------
def braam(d, root, cut=900, g=1.0):
    notes = [root, root + 7, root + 12, root + 15]  # minor-ish power
    x = sum(saw(hz(n), d, dt) for n in notes for dt in (-.006, 0, .007))
    tt = t_arr(d)
    x = lp(x, cut, 3) * np.exp(-tt / (d / 2.2)) * (1 - np.exp(-tt / .02))
    sub = np.sin(2 * np.pi * hz(root - 12) * tt) * np.exp(-tt / (d / 2))
    return (x / 10 + sub * .6) * g

for tb, rt in [(10.25, 26), (11.35, 25), (12.45, 22)]:
    add(braam(1.4, rt), tb, .9)
    add(zap(.5), tb, .5)

# ---------- riser 13.0 - 14.6 ----------
d = 1.65; tt = t_arr(d)
noise = rng.standard_normal(len(tt))
riser = np.zeros(len(tt))
for i, (a, b) in enumerate(zip(np.linspace(400, 6000, 12)[:-1], np.linspace(400, 6000, 12)[1:])):
    seg = slice(int(i / 11 * len(tt)), int((i + 1) / 11 * len(tt)))
    riser[seg] = bp(noise, a, b * 1.3)[seg]
f = np.linspace(110, 880, len(tt))
tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * .25
rise = (riser * .6 + tone) * (tt / d) ** 2
add(rise, 12.95, .55)

# ---------- BIG impact 14.7 ----------
d = 4.0; tt = t_arr(d)
fdrop = 30 + 70 * np.exp(-tt / .12)
boom = np.sin(2 * np.pi * np.cumsum(fdrop) / SR) * np.exp(-tt / .9)
crash = hp(rng.standard_normal(len(tt)), 3000) * np.exp(-tt / .35) * .15
hit = lp(rng.standard_normal(len(tt)), 400) * np.exp(-tt / .08) * 2
add(boom * 1.2 + crash + hit, 14.7, .9)


# ---------- heroic section 14.7 - 25 : D major ----------
def pad(d, notes, cut=2500, a=.6, r=1.5):
    x = sum(saw(hz(n), d, dt) for n in notes for dt in (-.005, 0, .005))
    return lp(x, cut, 3) * env(d, a, r) / (len(notes) * 3)

chords = [(14.7, 3.0, [38, 50, 54, 57, 62]),   # D
          (17.7, 2.3, [35, 47, 50, 54, 59]),   # Bm
          (20.0, 2.4, [31, 43, 50, 55, 59]),   # G
          (22.4, 2.6, [33, 45, 52, 57, 61])]   # A -> end
for t0, d, nt in chords:
    add(pad(d + .4, nt, 2200), t0, .85, -.25)
    add(pad(d + .4, [n + 12 for n in nt[2:]], 3200, .9), t0, .25, .3)
    # timpani on each chord
    tt = t_arr(1.2)
    timp = np.sin(2 * np.pi * hz(nt[0]) * tt * (1 + .03 * np.exp(-tt / .05))) * np.exp(-tt / .35)
    add(timp, t0, .7)
# final sustained D
add(pad(2.6, [38, 50, 54, 57, 62, 66], 2400, .3, 2.0), 22.4 + 0.0, .35)

# heroic horn-ish melody
mel = [(15.0, .55, 62), (15.55, .55, 66), (16.1, 1.2, 69), (17.7, .55, 66), (18.25, .55, 71), (18.8, 1.1, 69),
       (20.0, .55, 67), (20.55, .55, 71), (21.1, 1.1, 74), (22.4, 2.4, 73)]
for t0, d, n in mel:
    x = (saw(hz(n), d) + saw(hz(n), d, .004)) * env(d, .06, .25, .9)
    x = lp(x, 1600, 2) * .5
    add(x, t0, .36, .1)


# chimes / sparkle
def bell(n, d=2.0):
    tt = t_arr(d)
    f = hz(n)
    return (np.sin(2 * np.pi * f * tt) + .5 * np.sin(2 * np.pi * f * 2.76 * tt) * np.exp(-tt / .3)) * np.exp(-tt / .7)

arp = [74, 78, 81, 86, 81, 78]
t = 14.75; k = 0
while t < 24.0:
    add(bell(arp[k % len(arp)]), t, .07, (-.5 if k % 2 else .5))
    t += 60 / 132 / 2; k += 1
for t0 in [14.75, 22.5]:
    for j, n in enumerate([86, 90, 93, 98]):
        add(bell(n, 2.5), t0 + j * .06, .1, -.6 + j * .4)

# heroic drums 15.4 - 22.3 (low toms on beats)
beat = 60 / 132
t = 15.4; k = 0
while t < 22.3:
    tt = t_arr(.5)
    tom = np.sin(2 * np.pi * (70 + 60 * np.exp(-tt / .03)) * tt) * np.exp(-tt / .18)
    add(tom, t, .45 if k % 4 == 0 else .25)
    t += beat; k += 1

# ---------- mix: reverb, master ----------
wetL = fftconvolve(L, IR)[:N]; wetR = fftconvolve(R, IR[::-1].copy() * 0 + np.roll(IR, 113))[:N]
mixL = L + wetL * .35; mixR = R + wetR * .35
# fades
fade = np.ones(N); fi = int(.25 * SR); fo = int(1.6 * SR)
fade[:fi] = np.linspace(0, 1, fi); fade[-fo:] = np.linspace(1, 0, fo) ** 1.5
mixL *= fade; mixR *= fade
st = np.stack([mixL, mixR], 1)
st = np.tanh(st / (np.abs(st).max() * .55)) * .89
pcm = (st * 32767).astype(np.int16)
with wave.open('/tmp/claude-0/-home-user-ebooks/578aafb8-e622-52a6-8fca-47556ff481b3/scratchpad/villano.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('ok')
