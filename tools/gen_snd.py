#!/usr/bin/env python3
"""Synthesises every sound effect and boss track of the mod (original material, numpy only) -> assets/sounds/*.ogg + sounds.json.
Usage: gen_snd.py [name ...]   needs ffmpeg with libvorbis. Mono = positional effect, stereo = music."""
import json, math, os, subprocess, sys
import numpy as np
SR = 44100; OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../src/main/resources/assets/nierautomata'); rng = np.random.default_rng(42)
T = lambda d: np.arange(int(d * SR)) / SR
def noise(d): return rng.standard_normal(int(d * SR))
def filt(x, lo=0, hi=20000, s=1.0):
    """Smooth zero-phase band filter; lo/hi in Hz, s = slope softness in octaves."""
    F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR) + 1e-3; g = np.ones_like(f)
    if lo: g *= 1 / (1 + (lo / f) ** (4 / s))
    if hi < 20000: g *= 1 / (1 + (f / hi) ** (4 / s))
    return np.fft.irfft(F * g, len(x))
def sweepf(x, f0, f1, q=.35, n=24):
    """Noise through a moving band: overlap-add of filtered blocks (for whooshes)."""
    L = len(x); w = L // n * 2; o = np.zeros(L + w); h = np.hanning(w)
    for i in range(n): c = f0 * (f1 / f0) ** (i / (n - 1)); a = i * (w // 2); b = x[a:a + w]; b = np.pad(b, (0, w - len(b))); o[a:a + w] += filt(b * h, c * 2 ** -q, c * 2 ** q)
    return o[:L]
def ph(f): return 2 * np.pi * np.cumsum(f) / SR                        # phase of a frequency curve
def ex(t, k): return np.exp(-t * k)
def ad(t, a, k): return np.minimum(t / a, 1) * np.exp(-np.maximum(t - a, 0) * k)
def pad(x, d): return np.pad(x, (0, max(0, int(d * SR) - len(x))))[:max(len(x), int(d * SR))]
def mix(*xs): L = max(len(x) for x in xs); return sum(np.pad(x, (0, L - len(x))) for x in xs)
def at(x, s): return np.concatenate([np.zeros(int(s * SR)), x])
def sat(x, k=2): return np.tanh(x * k) / math.tanh(k)
def crush(x, bits=5, hold=6): y = np.repeat(x[::hold], hold)[:len(x)]; return np.round(y * 2 ** bits) / 2 ** bits
def verb(x, d=1.2, w=.25, lo=200, hi=5000, seed=1):
    r = np.random.default_rng(seed); n = int(d * SR); ir = r.standard_normal(n) * np.exp(-np.arange(n) / SR * 6.9 / d); ir = filt(ir, lo, hi); ir /= np.sqrt((ir ** 2).sum()); L = len(x) + n; N = 1 << (L - 1).bit_length(); y = np.fft.irfft(np.fft.rfft(x, N) * np.fft.rfft(ir, N), N)[:L]; return np.pad(x, (0, n)) + y * w
def bells(d, fs, k, a=None): t = T(d); return sum((a[i] if a else 1 / (i + 1)) * np.sin(2 * np.pi * f * t + i) * ex(t, k * (1 + i * .35)) for i, f in enumerate(fs))
METAL = (1, 1.51, 2.27, 2.94, 3.76, 4.83, 6.12, 7.4)

# ---------------------------------------------------------------- effects
def slash(v=0, heavy=False):
    d = .46 if heavy else .30; n = noise(d); t = T(d); f = [1, 1.18, .87][v % 3]
    w = sweepf(n, (900 if heavy else 1700) * f, (5200 if heavy else 8800) * f) * np.sin(np.pi * np.clip(t / (d * .72), 0, 1)) ** 1.6; ring = bells(d, [f * 2300 * m for m in METAL[:6]], 11 if not heavy else 8) * np.clip((t - .05) * 60, 0, 1) * .09
    b = np.sin(ph(150 * ex(t, 7) + 50)) * ad(t, .02, 14) * (.55 if heavy else .12); return verb(w * 1.1 + ring + b, .5, .12)
def thrust(): d = .32; t = T(d); return verb(sweepf(noise(d), 1200, 7600, .5) * ad(t, .035, 16) + bells(d, [3100 * m for m in METAL[:5]], 14) * .10, .4, .1)
def hitm(v=0): d = .42; t = T(d); f = [1, .84][v]; return verb(filt(noise(d), 300, 5000) * ex(t, 42) * .8 + bells(d, [410 * f * m for m in METAL], 12) * .5 + np.sin(ph(120 * ex(t, 9) + 45)) * ex(t, 14) * .9, .5, .15)
def boom(v=0, big=False):
    d = 2.6 if big else 1.25; t = T(d); f = [1, .88, 1.13][v % 3]; b = np.sin(ph((95 * f) * ex(t, 5) + (26 if big else 34))) * ex(t, 2.1 if big else 4.6); n = filt(noise(d), 40, 900 * f) * ex(t, 3 if big else 6.2) * 1.6 + filt(noise(d), 300, 2600 * f) * ex(t, 4 if big else 8) * 1.5; c = filt(noise(d), 1500, 9000) * ex(t, 26) * 1.3
    deb = filt(noise(d) * (rng.random(int(d * SR)) > .9985).astype(float) * 14, 900, 5200) * ex(t, 2.2) * .8; return verb(sat(b * .9 + n + c + deb, 1.9), 1.6 if big else .8, .22, 60, 3000)
def shot(v=0): d = .34; t = T(d); f = [1, 1.12, .9][v]; return verb(np.sin(ph(f * (320 + 900 * ex(t, 16)))) * ad(t, .008, 13) + .4 * np.sin(ph(f * (640 + 1700 * ex(t, 20)))) * ad(t, .005, 19) + filt(noise(d), 900, 4500) * ex(t, 48) * .35, .6, .22)
def gun(v=0): d = .17; t = T(d); f = [1, 1.09, .93][v]; return sat(filt(noise(d), 500 * f, 6500) * ex(t, 46) * 1.4 + np.sin(ph(f * (240 * ex(t, 34) + 70))) * ex(t, 30) + bells(d, [1900 * f, 3100 * f], 50) * .3, 2.2)
def cannon(): d = 1.2; t = T(d); return verb(sat(np.sin(ph(170 * ex(t, 11) + 36)) * ex(t, 5) * 1.4 + filt(noise(d), 200, 5200) * ex(t, 13) * 3.2 + bells(d, [230 * m for m in METAL[:5]], 9) * .2, 2.4), 1.1, .25, 80, 3000)
def missile(): d = 1.1; t = T(d); return verb(sweepf(noise(d), 350, 2600, .8) * ad(t, .05, 3.0) * 1.2 + filt(noise(d), 60, 260) * ad(t, .03, 4) * .8 + np.sin(ph(300 + 900 * t)) * ad(t, .04, 6) * .10, .7, .15)
def charge(): d = 1.3; t = T(d); u = t / d; f = 180 * 2 ** (3.1 * u); return verb((np.sin(ph(f)) * .5 + np.sin(ph(f * 1.503)) * .3 + np.sin(ph(f * 2.01 + 14 * np.sin(2 * np.pi * 21 * t))) * .22 + sweepf(noise(d), 500, 7000, .4) * .5 * u) * np.clip(u * 1.5, 0, 1) ** 1.6 * np.clip((1 - u) * 30, 0, 1), .8, .25)
def beam():
    d = 1.5; t = T(d); e = ad(t, .02, 2.0) * np.clip((d - t) * 6, 0, 1); c = sum(np.sign(np.sin(2 * np.pi * f * t)) * .16 for f in (110, 110.9, 165.3, 220.7, 329)); return verb(sat(filt(c, 60, 4200) * (1 + .3 * np.sin(2 * np.pi * 31 * t)) + filt(noise(d), 1200, 9000) * .30 + np.sin(ph(70 + 40 * ex(t, 6))) * .6, 1.7) * e, 1.0, .25)
def hum(): d = .9; t = T(d); return (np.sin(2 * np.pi * 88 * t) * .5 + np.sin(2 * np.pi * 132.5 * t) * .32 + np.sin(2 * np.pi * 264.5 * t + 2 * np.sin(2 * np.pi * 5 * t)) * .22 + filt(noise(d), 900, 3000) * .06) * np.clip(t * 6, 0, 1) * np.clip((d - t) * 2.2, 0, 1)
def spell(v=0):
    d = 1.3; t = T(d); r = [220, 247][v]; x = sum(np.sin(ph(r * m * (1 + .006 * np.sin(2 * np.pi * (4 + i) * t)))) * ad(t, .12 + .04 * i, 3.2) / (i + 1.4) for i, m in enumerate((1, 1.4983, 2, 2.3784, 2.9966, 4))); return verb(x * .7 + sweepf(noise(d), 700, 5200, .4) * ad(t, .25, 4) * .5, 1.6, .35)
def chime(): d = 1.6; return verb(bells(d, [659 * m for m in (1, 2.756, 5.404)], 3.4, [1, .4, .2]) * .6 + at(bells(d, [988 * m for m in (1, 2.756, 5.404)], 3.4, [1, .4, .2]) * .5, .09)[:int(d * SR)], 1.4, .3)
def quake(v=0): d = 1.3; t = T(d); f = [1, .86][v]; return verb(sat(np.sin(ph(f * (110 * ex(t, 9) + 32))) * ex(t, 4.2) * 1.5 + filt(noise(d), 100, 1500) * ex(t, 7) * 2.4 + bells(d, [150 * f * m for m in METAL[:6]], 8) * .35 + filt(noise(d) * (rng.random(int(d * SR)) > .997), 700, 4200) * 5 * ex(t, 3.6), 1.8), 1.0, .2, 60, 2600)
def clang(v=0): d = 1.0; t = T(d); f = [523, 440, 610][v]; return verb(bells(d, [f * m for m in METAL], 6.5) * .7 + filt(noise(d), 1500, 9000) * ex(t, 60) * .8, .7, .18)
def mstep(v=0): d = .30; t = T(d); f = [1, .9, 1.12][v]; return bells(d, [300 * f * m for m in METAL[:6]], 24) * .5 + np.sin(ph(110 * f * ex(t, 16) + 50)) * ex(t, 20) * .9 + filt(noise(d), 700, 4500) * ex(t, 65) * .5 + pad(at(filt(noise(.12), 2200, 7000) * ex(T(.12), 60) * .18, .09), d)
def gstep(v=0): d = .9; t = T(d); f = [1, .87][v]; return verb(sat(np.sin(ph(f * (75 * ex(t, 9) + 30))) * ex(t, 6) * 1.5 + filt(noise(d), 50, 500) * ex(t, 10) + bells(d, [120 * f * m for m in METAL[:6]], 11) * .4 + pad(at(filt(noise(.3), 800, 3200) * ex(T(.3), 14) * .3, .12), d), 1.5), .8, .2, 60, 2400)
def voice(notes, wob=6, form=(620, 1500), g=.6):
    """Machine babble: buzzy source through two formants, ring-modulated, slightly crushed."""
    o = []
    for f0, f1, d in notes: t = T(d); f = f0 + (f1 - f0) * (t / d) + 7 * np.sin(2 * np.pi * wob * t); s = sum(np.sin(ph(f * k)) * (math.exp(-((f0 * k - form[0]) / 260) ** 2) + .7 * math.exp(-((f0 * k - form[1]) / 420) ** 2) + .05) for k in range(1, 16)); o.append(s * np.sin(np.pi * np.clip(t / d, 0, 1)) ** .5 * (1 + .35 * np.sin(2 * np.pi * 57 * t))); o.append(np.zeros(int(.02 * SR)))
    x = np.concatenate(o); return verb(crush(x / (abs(x).max() + 1e-9) * g, 6, 4), .35, .12)
def babble(v): r = np.random.default_rng(100 + v); b = [210, 240, 180, 225][v % 4]; return voice([(b * r.uniform(.85, 1.35), b * r.uniform(.8, 1.4), r.uniform(.07, .17)) for _ in range(int(r.integers(3, 6)))], form=(r.uniform(520, 760), r.uniform(1200, 1900)))
def mhurt(v=0): d = .38; t = T(d); return mix(voice([(330 - 40 * v, 190, .16)], 11, (800, 2100), .7), bells(d, [620 * m * (1 - .1 * v) for m in METAL[:6]], 16) * .5, filt(noise(d), 2500, 9000) * ex(t, 30) * .3)
def mdeath():
    d = 1.7; t = T(d); w = voice([(300, 260, .16), (250, 200, .2), (210, 60, .8)], 9, (700, 1500), .8); z = np.sin(ph(900 * ex(t, 3.2) + 30 + 50 * np.sin(2 * np.pi * 17 * t))) * ex(t, 2.4) * .35; sp = filt(noise(d) * (rng.random(int(d * SR)) > .994), 2000, 9000) * 5 * ex(t, 2.0); return verb(mix(w, crush(z, 5, 5), sp * .5, at(boom(1)[:int(.9 * SR)] * .8, .75)), .8, .15)
def mroar():
    d = 1.9; t = T(d); u = t / d; f = 74 + 40 * np.sin(np.pi * u) + 5 * np.sin(2 * np.pi * 13 * t); s = sum(np.sin(ph(f * k)) / k ** .7 for k in range(1, 22)); s = sat(filt(s, 90, 2600), 1.6); hrn = sum(np.sin(ph((146 + 22 * np.sin(np.pi * u)) * k)) / k for k in range(1, 9)) * .4; return verb((s * .5 + hrn * .5 + filt(noise(d), 200, 1800) * .25) * np.sin(np.pi * u) ** .5, 1.8, .35, 80, 3500)
def sroar():
    d = 1.6; t = T(d); u = t / d; f = 150 * (1 + .5 * np.sin(np.pi * u ** .6)) * (1 + .05 * rng.standard_normal(len(t)).cumsum() / 200) + 12 * np.sin(2 * np.pi * 27 * t); s = sum(np.sin(ph(f * k + i * 3)) * (math.exp(-((150 * k - 900) / 700) ** 2) + .1) for i, k in enumerate(range(1, 24))); r = s[::-1]; return verb(sat((s * .5 + r * .28 + filt(noise(d), 500, 5200) * .55) * np.sin(np.pi * u) ** .6 * .5, 1.8), 1.6, .4)
def shurt(v=0): d = .4; t = T(d); f = (260 - 40 * v) * (1 + .5 * ex(t, 9)) + 20 * np.sin(2 * np.pi * 33 * t); return verb(sat((sum(np.sin(ph(f * k)) / k ** .5 for k in range(1, 12)) * .3 + filt(noise(d), 800, 6000) * .6) * ad(t, .02, 8), 1.5), .8, .3)
def sdeath(): d = 1.8; t = T(d); u = t / d; f = 240 * ex(t, 1.1) + 60 + 16 * np.sin(2 * np.pi * 19 * t); return verb((sum(np.sin(ph(f * k)) / k ** .6 for k in range(1, 14)) * .28 + sweepf(noise(d), 5200, 500, .6) * .9) * ad(t, .04, 1.9), 1.8, .4)
def sidle(v=0): d = 1.4; t = T(d); u = t / d; r = np.random.default_rng(40 + v); m = np.interp(t, np.linspace(0, d, 12), r.uniform(.1, 1, 12)); return verb((filt(noise(d), 700, 3400) * m + sum(np.sin(ph((95 + 12 * v) * k * (1 + .08 * m))) / k for k in range(1, 9)) * .16 * m)[::-1] * np.sin(np.pi * u) ** .7, 1.2, .5)
def evade(): d = .42; t = T(d); return verb(sweepf(noise(d), 6500, 900, .5) * ad(t, .03, 9) + crush(np.sin(ph(1500 * ex(t, 9) + 200)), 4, 8) * ad(t, .01, 12) * .25 + np.sin(ph(2400 + 1200 * t)) * ad(t, .02, 14) * .08, .8, .28)
def guard(): d = .7; t = T(d); return verb(bells(d, [880 * m for m in METAL[:6]], 9) * .45 + np.sin(ph(420 * ex(t, 12) + 160)) * ex(t, 12) * .7 + filt(noise(d), 2000, 9000) * ex(t, 45) * .6, .7, .22)
def drill(): d = 1.3; t = T(d); f = 150 + 60 * np.clip(t * 4, 0, 1) + 9 * np.sin(2 * np.pi * 11 * t); return sat((sum(np.sin(ph(f * k)) / k for k in (1, 2, 3, 5, 7, 9)) * .5 + filt(noise(d), 1800, 7000) * (.35 + .25 * np.sin(ph(f)))) * np.clip(t * 14, 0, 1) * np.clip((d - t) * 6, 0, 1), 1.6)
def prime(): return mix(*[at(np.sin(2 * np.pi * (1250 + 60 * i) * T(.055)) * np.hanning(int(.055 * SR)) * .8, s) for i, s in enumerate((0, .26, .48, .66, .80, .91, 1.0, 1.08, 1.15, 1.21, 1.27, 1.33))])
def glitch(v=0): r = np.random.default_rng(7 + v); return crush(np.concatenate([(np.sign(np.sin(2 * np.pi * r.uniform(120, 3600) * T(q))) * .5 if r.random() < .6 else r.standard_normal(int(q * SR)) * .35) * r.uniform(.3, 1) for q in r.uniform(.012, .06, 16)]), 4, 5) * .7
def servo(v=0): d = .36; t = T(d); f = [240, 300][v]; return (np.sin(ph(f + 260 * np.sin(np.pi * t / d) ** 2)) * .5 + np.sin(ph(2 * f + 520 * np.sin(np.pi * t / d) ** 2)) * .25 + filt(noise(d), 2000, 6000) * .12) * np.sin(np.pi * t / d) ** .5
def alert(): return verb(mix(np.sin(2 * np.pi * 988 * T(.09)) * np.hanning(int(.09 * SR)), at(np.sin(2 * np.pi * 1480 * T(.16)) * ad(T(.16), .01, 16), .1)) * .6, .5, .2)
def revive(): d = 2.2; t = T(d); u = t / d; return verb(sum(np.sin(ph(220 * m * (1 + .5 * u ** 2))) / (i + 1.3) for i, m in enumerate((1, 1.5, 2, 3, 4))) * np.sin(np.pi * u) ** .8 * .6 + sweepf(noise(d), 300, 6000, .5) * u * .6, 2, .4)
SFX = {'slash': ([lambda v=v: slash(v) for v in range(3)], .75), 'slash_heavy': ([lambda v=v: slash(v, True) for v in range(2)], .9), 'thrust': ([thrust], .7), 'hit': ([lambda v=v: hitm(v) for v in range(2)], .8), 'explode': ([lambda v=v: boom(v) for v in range(3)], .95), 'explode_big': ([lambda: boom(0, True)], 1), 'shot': ([lambda v=v: shot(v) for v in range(3)], .6), 'gun': ([lambda v=v: gun(v) for v in range(3)], .6), 'cannon': ([cannon], .95), 'missile': ([missile], .7), 'charge': ([charge], .7), 'beam': ([beam], .85), 'hum': ([hum], .5), 'spell': ([lambda v=v: spell(v) for v in range(2)], .7), 'chime': ([chime], .6), 'quake': ([lambda v=v: quake(v) for v in range(2)], .95), 'clang': ([lambda v=v: clang(v) for v in range(3)], .7), 'machine_step': ([lambda v=v: mstep(v) for v in range(3)], .6), 'giant_step': ([lambda v=v: gstep(v) for v in range(2)], .9), 'machine_idle': ([lambda v=v: babble(v) for v in range(4)], .5), 'machine_hurt': ([lambda v=v: mhurt(v) for v in range(2)], .7), 'machine_death': ([mdeath], .9), 'machine_roar': ([mroar], .95), 'machine_alert': ([alert], .5), 'shade_idle': ([lambda v=v: sidle(v) for v in range(2)], .4), 'shade_roar': ([sroar], .85), 'shade_hurt': ([lambda v=v: shurt(v) for v in range(2)], .7), 'shade_death': ([sdeath], .8), 'evade': ([evade], .7), 'guard': ([guard], .75), 'drill': ([drill], .65), 'prime': ([prime], .6), 'glitch': ([lambda v=v: glitch(v) for v in range(2)], .5), 'servo': ([lambda v=v: servo(v) for v in range(2)], .5), 'revive': ([revive], .8)}

# ---------------------------------------------------------------- music
NOTE = {n: i for i, n in enumerate('C C# D D# E F F# G G# A A# B'.split())}
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def nn(s): return NOTE[s[:-1]] + 12 * (int(s[-1]) + 1)
class Song:
    def __init__(s, sec): s.n = int((sec + 4) * SR); s.L = np.zeros(s.n); s.R = np.zeros(s.n); s.W = np.zeros((2, s.n)); s.sec = sec
    def put(s, t0, x, g=1.0, p=0.0, w=.3):
        a = int(t0 * SR); x = x[:max(0, s.n - a)]; l, r = math.cos((p + 1) * math.pi / 4) * g, math.sin((p + 1) * math.pi / 4) * g; s.L[a:a + len(x)] += x * l; s.R[a:a + len(x)] += x * r; s.W[0, a:a + len(x)] += x * l * w; s.W[1, a:a + len(x)] += x * r * w
    def out(s, d=3.0):
        o = []
        for ch, w, sd in ((s.L, s.W[0], 5), (s.R, s.W[1], 6)): y = verb(w, d, 1.0, 180, 5200, sd)[:s.n] - w; o.append(ch + y * 1.5)
        x = np.stack(o); e = int(s.sec * SR); x[:, :s.n - e] += x[:, e:] * 1.0; x = x[:, :e]        # tail wraps to the start = seamless loop
        x = np.stack([filt(c, 32, 15000) for c in x]); x = x / np.percentile(np.abs(x), 99.7) * .74; return np.tanh(x * 1.15) * .97
def strings(f, d, br=5.0, a=.12, r=.25):
    t = T(d + r); o = np.zeros_like(t)
    for i, dt in enumerate((-.0042, -.0016, 0, .0021, .0046)):
        fr = f * (1 + dt) * (1 + .0035 * np.sin(2 * np.pi * (5.1 + .2 * i) * t + i) * np.clip(t * 2, 0, 1)); p = ph(fr) + i * 1.7; K = min(18, int(9000 / f))
        for k in range(1, K + 1): o += np.sin(p * k) / k * math.exp(-(f * k) / (br * 700))
    return o * .3 * np.minimum(t / a, 1) * np.clip((d + r - t) / r, 0, 1)
FORM = {'a': ((730, 1), (1090, .55), (2550, .28)), 'o': ((500, 1), (880, .45), (2450, .12)), 'u': ((330, 1), (760, .25), (2300, .06)), 'i': ((300, .9), (2150, .4), (2950, .25)), 'e': ((480, 1), (1820, .4), (2550, .22))}
def choir(f, d, v='a', a=.16, r=.4, n=5, solo=False):
    t = T(d + r); o = np.zeros_like(t); K = min(26, int(5200 / f))
    for i in range(1 if solo else n):
        dt = 0 if solo else (i - n / 2 + .5) * .0036; vb = (.0068 if solo else .0045) * np.sin(2 * np.pi * (5.0 + .27 * i) * t + i * 2) * np.clip((t - .18) * 2.4, 0, 1); p = ph(f * (1 + dt + vb)) + i * 2.3
        for k in range(1, K + 1): o += np.sin(p * k) * (sum(g * math.exp(-((f * k - F) / (95 + F * .07)) ** 2) for F, g in FORM[v]) + .05 / k)
    br = filt(noise(d + r), 1200, 6000) * .035; return (o * (.42 if solo else .2) + br) * np.minimum(t / a, 1) ** 1.3 * np.clip((d + r - t) / r, 0, 1)
def piano(f, d=2.2, v=.8):
    t = T(d); return sum(np.sin(2 * np.pi * f * k * math.sqrt(1 + .0004 * k * k) * t) * ex(t, (1.1 + .5 * k) * (f / 330) ** .35) * v ** (k * .22) / k ** 1.15 for k in range(1, min(14, int(9000 / f)) + 1)) * .5 * np.minimum(t / .003, 1) * np.clip((d - t) * 8, 0, 1) + filt(noise(d), 1500, 5000) * ex(t, 90) * .03
def harp(f, d=1.6): t = T(d); return sum(np.sin(2 * np.pi * f * k * t) * ex(t, 2.2 + 1.7 * k) / k ** 1.4 for k in range(1, 9)) * .5 * np.minimum(t / .002, 1)
def bell(f, d=2.6): return bells(d, [f * m for m in (1, 2.0, 2.76, 5.4, 8.9)], 1.9, [.6, .25, .3, .15, .06]) * .5
def bass(f, d): t = T(d + .05); return filt(sum(np.sin(2 * np.pi * f * k * t) / k for k in range(1, 12)), 30, 700) * np.minimum(t / .01, 1) * ex(t, 1.2) * np.clip((d + .05 - t) / .05, 0, 1) * .6
def brass(f, d): t = T(d + .2); e = np.minimum(t / .07, 1); return sum(np.sin(ph(f * k * (1 + .002 * np.sin(2 * np.pi * 5 * t)))) / k ** (.6 + .8 * (1 - e)) * math.exp(-f * k / 2600) for k in range(1, 16)) * e * np.clip((d + .2 - t) / .2, 0, 1) * .3
def taiko(v=1.0, f=1.0): d = 1.1; t = T(d); return (np.sin(ph(f * (95 * ex(t, 16) + 52))) * ex(t, 5.5) * 1.2 + filt(noise(d), 90, 1400) * ex(t, 24) * .55) * v
def tom(f=1.0): d = .5; t = T(d); return np.sin(ph(f * (170 * ex(t, 13) + 95))) * ex(t, 9) + filt(noise(d), 300, 3000) * ex(t, 40) * .3
def anvil(f=1.0): return bells(.6, [780 * f * m for m in METAL[:7]], 14) * .4 + filt(noise(.6), 3000, 10000) * ex(T(.6), 60) * .4
def shaker(): return filt(noise(.09), 5000, 14000) * ex(T(.09), 45) * .5
def snare(): t = T(.3); return filt(noise(.3), 900, 9000) * ex(t, 19) * .7 + np.sin(ph(190 * ex(t, 20) + 140)) * ex(t, 22) * .5
def cym(): return filt(noise(2.4), 3500, 15000) * ex(T(2.4), 1.9) * .4

def chordv(root, q): return [root + i for i in {'m': (0, 7, 12, 15), 'M': (0, 7, 12, 16), 's': (0, 7, 12, 14), '7': (0, 7, 10, 16)}[q]]
VOW = 'aoeiuao'
def lead(S, t0, beat, mel, fn, g, p=0, w=.5):
    """mel = 'D4:1.5 F4:.5 -:1 ...'"""
    t = t0; i = 0
    for tk in mel.split():
        n, l = tk.split(':'); l = float(l) * beat
        if n != '-': S.put(t, fn(hz(nn(n)), l * .96, i), g, p, w)
        t += l; i += 1
    return t
def machine():
    """6/8 forge march in D minor: anvils, low string ostinato, mixed choir calling over it."""
    b = 60 / 132 / 1.0; bar = b * 3; ch = [('D2', 'm'), ('D2', 'm'), ('A#1', 'M'), ('C2', 'M'), ('D2', 'm'), ('F2', 'M'), ('G1', 'm'), ('A1', '7')]; S = Song(bar * 48)
    A = 'D4:1.5 E4:.5 F4:1 A4:2 G4:1 F4:1.5 G4:.5 F4:1 E4:3 D4:1.5 E4:.5 F4:1 C5:2 A4:1 G4:1.5 F4:.5 D4:1 E4:3'; B = 'A4:2 A#4:1 A4:1.5 G4:.5 F4:1 D5:2 C5:1 G4:3 A4:1 D5:1 E5:1 F5:2 E5:1 D5:1.5 C5:.5 A#4:1 A4:3'
    for i in range(48):
        r, q = ch[i % 8]; R = nn(r); t = i * bar; sec = i // 8
        if sec not in (3,):
            for k, d in enumerate((0, 0, 7, 0, 12, 7)): S.put(t + k * b / 2, strings(hz(R + 12 + d), b * .34, 3.4, .02, .08), .42 if k % 3 else .58, -.3, .15)
        S.put(t, bass(hz(R), bar * .9), .55, 0, .05)
        if sec >= 1: S.put(t, taiko(), .85, 0, .2); S.put(t + 1.5 * b, tom(.9), .45, .3, .2); S.put(t + 2.5 * b, tom(1.2), .35, -.3, .2)
        if sec in (1, 2, 4, 5): S.put(t + b, anvil(), .28, .5, .3); S.put(t + 2 * b, anvil(1.12), .22, -.5, .3); [S.put(t + k * b / 2, shaker(), .16, .4 if k % 2 else -.4, .1) for k in range(6)]
        for k, n in enumerate(chordv(R + 24, q)): S.put(t, choir(hz(n), bar * .98, 'o' if sec < 4 else 'a', .25, .35, 3), .16, (k - 1.5) * .4, .5)
        if i % 8 == 0 and sec: S.put(t, cym(), .5, 0, .4)
    for s, m, v in ((1, A, .55), (2, B, .6), (3, A, .42), (4, A, .62), (5, B, .68)): lead(S, s * 8 * bar, b, m, lambda f, d, i, s=s: choir(f, d, VOW[(i * 3 + s) % 7], .07, .2, 5, s == 3), v, 0, .55)
    for s in (4, 5): lead(S, s * 8 * bar, b, A if s == 4 else B, lambda f, d, i: strings(f / 2, d, 5), .3, .35, .3)
    for i in range(24, 32): R = nn(ch[i % 8][0]) + 36; [S.put(i * bar + k * b / 2, piano(hz(R + d)), .30, .2, .4) for k, d in enumerate((0, 7, 12, 15 if ch[i % 8][1] == 'm' else 16, 12, 7))]
    return S.out(3.2)
def replicant():
    """Slow waltz in A minor: harp, solo voice in invented syllables, answering strings."""
    b = 60 / 104; bar = 3 * b; ch = [('A2', 'm'), ('F2', 'M'), ('G2', 'M'), ('E2', 'm'), ('F2', 'M'), ('C3', 'M'), ('D2', 'm'), ('E2', '7')]; S = Song(bar * 48)
    A = 'E4:2 A4:1 C5:2 B4:1 A4:1.5 G4:.5 B4:1 G4:3 A4:2 C5:1 E5:2 D5:1 C5:1 B4:1 A4:1 G#4:3'; B = 'C5:1 D5:1 E5:1 F5:2 E5:1 D5:1.5 E5:.5 D5:1 B4:3 A4:1 C5:1 F5:1 E5:2 G5:1 F5:1 E5:1 D5:1 E5:3'
    for i in range(48):
        r, q = ch[i % 8]; R = nn(r); t = i * bar; sec = i // 8; C = chordv(R + 12, q)
        for k, n in enumerate((C[0], C[1], C[2], C[3], C[2], C[1])): S.put(t + k * b / 2, harp(hz(n + (12 if sec % 2 else 0))), .5 if k == 0 else .34, -.35 + .14 * k, .45)
        S.put(t, bass(hz(R), bar * .92), .4, 0, .08)
        if sec >= 2: [S.put(t, strings(hz(n + 12), bar, 3.6, .35, .4), .17, (k - 1.5) * .5, .5) for k, n in enumerate(C)]
        if sec >= 3: S.put(t, taiko(.8, .9), .6, 0, .3); S.put(t + b, tom(1.1), .22, .4, .3); S.put(t + 2 * b, tom(1.25), .26, -.4, .3)
        if sec >= 4: [S.put(t + k * b / 2, strings(hz(R + 24 + d), b * .3, 5, .02, .08), .22, .45, .3) for k, d in enumerate((0, 7, 12, 7, 15 if q == 'm' else 16, 12))]; S.put(t, choir(hz(C[2] + 12), bar, 'u', .4, .4, 4), .2, 0, .6)
        if i % 8 == 0 and sec >= 3: S.put(t, cym(), .4, 0, .5)
    for s, m, v in ((1, A, .62), (2, B, .62), (3, A, .66), (4, B, .72), (5, A, .7)): lead(S, s * 8 * bar, b, m, lambda f, d, i, s=s: choir(f, d, VOW[(i * 5 + s * 2) % 7], .07, .22, 1, True), v, -.05, .7)
    for s, m in ((3, 'C4:3 E4:3 D4:3 B3:3 A3:3 C4:3 D4:3 B3:3'), (5, 'E5:3 A5:3 B5:3 G5:3 A5:3 G5:3 F5:3 E5:3')): lead(S, s * 8 * bar, b, m, lambda f, d, i: strings(f, d, 5, .2), .3, .3, .5)
    return S.out(3.8)
def android():
    """4/4 in E minor: running piano, filtered pulse bass, clipped drums, wordless voices, glitches at the seams."""
    b = 60 / 142; bar = 4 * b; ch = [('E2', 'm'), ('C2', 'M'), ('G2', 'M'), ('D2', 'M'), ('E2', 'm'), ('C2', 'M'), ('A2', 'm'), ('B1', '7')]; S = Song(bar * 40)
    A = 'B4:1.5 E5:.5 G5:1 F#5:1 E5:3 D5:1 D5:1.5 B4:.5 D5:1 G5:1 F#5:3 -:1 B4:1.5 E5:.5 G5:1 B5:1 A5:3 G5:1 E5:1 A5:1 G5:1 F#5:1 D#5:4'; B = 'G4:2 B4:2 C5:3 B4:1 D5:2 B4:2 A4:4 G4:2 B4:2 E5:3 D5:1 C5:2 E5:2 F#5:4'
    for i in range(40):
        r, q = ch[i % 8]; R = nn(r); t = i * bar; sec = i // 8; C = chordv(R + 24, q); arp = (0, 1, 2, 3, 2, 1, 2, 3)
        [S.put(t + k * b / 2, piano(hz(C[a] + (12 if (sec % 2 and k % 4 == 3) else 0)), 1.6, .7 + .2 * (k % 4 == 0)), .42 if k % 2 == 0 else .32, -.25 + .07 * k, .3) for k, a in enumerate(arp)]
        if sec >= 1: [S.put(t + k * b / 2, bass(hz(R + (12 if k % 4 == 3 else 0)), b * .42), .5, 0, .04) for k in range(8)]
        else: S.put(t, bass(hz(R), bar * .9), .45, 0, .1)
        if sec in (1, 2, 4): [S.put(t + k * b, taiko(.9, 1.15), .8, 0, .1) for k in (0, 2.5)]; [S.put(t + k * b, snare(), .42, .05, .22) for k in (1, 3)]; [S.put(t + k * b / 2, shaker(), .2 if k % 2 else .12, .35, .08) for k in range(8)]
        if sec == 3: S.put(t, taiko(1, .8), .7, 0, .4)
        [S.put(t, strings(hz(n), bar, 3.8, .3, .35), .15 if sec < 3 else .2, (k - 1.5) * .5, .45) for k, n in enumerate(C)] if sec != 1 else None
        if i % 8 == 7: S.put(t + 3 * b, glitch(i % 2)[:int(b * SR)], .10, .5 if sec % 2 else -.5, .2)
        if i % 8 == 0 and sec: S.put(t, cym(), .45, 0, .4)
    lead(S, 8 * bar, b, B, lambda f, d, i: strings(f, d, 5.5), .42, .2, .45); lead(S, 16 * bar, b, A, lambda f, d, i: choir(f, d, VOW[(i * 2) % 7], .06, .2, 1, True), .6, -.05, .6); lead(S, 24 * bar, b, B, lambda f, d, i: choir(f, d, 'u', .1, .3, 5), .5, 0, .7)
    lead(S, 32 * bar, b, A, lambda f, d, i: choir(f, d, VOW[(i * 2 + 1) % 7], .06, .2, 4), .5, 0, .6); lead(S, 32 * bar, b, A, lambda f, d, i: strings(f / 2, d, 5.5), .34, .3, .4); return S.out(2.8)
def colossus():
    """Slow and huge, C minor 4/4: war drums, low brass, stacked choir in fifths, tolling bell."""
    b = 60 / 88; bar = 4 * b; ch = [('C2', 'm'), ('G#1', 'M'), ('A#1', 'M'), ('G1', 'm'), ('C2', 'm'), ('F1', 'm'), ('G#1', 'M'), ('G1', '7')]; S = Song(bar * 32)
    A = 'C4:2 D#4:1 F4:1 G4:3 F4:1 D4:2 F4:2 D4:4 G4:2 C5:1 A#4:1 G#4:3 G4:1 G#4:2 F4:1 D#4:1 D4:4'
    for i in range(32):
        r, q = ch[i % 8]; R = nn(r); t = i * bar; sec = i // 8; C = chordv(R + 24, q); [S.put(t + k * b, taiko(v, .8), .95, p, .35) for k, v, p in ((0, 1, 0), (1.5, .6, -.3), (2, .9, .1), (3, .5, .35), (3.5, .7, -.2))]; S.put(t, brass(hz(R + 12), bar * .8), .42, -.2, .35); S.put(t, brass(hz(R + 19), bar * .8), .30, .25, .35); S.put(t, bass(hz(R), bar * .95), .5, 0, .06)
        if i % 2 == 0: S.put(t, bell(hz(R + 36)), .42, .4, .6)
        [S.put(t + k * b / 2, strings(hz(R + 24 + (0, 3 if q == 'm' else 4, 7, 3 if q == 'm' else 4)[k % 4]), b * .4, 4, .02, .08), .2 if sec else .14, -.4, .25) for k in range(8)]
        if sec >= 1: [S.put(t, choir(hz(n), bar * .98, 'a' if sec > 1 else 'o', .3, .4, 4), .2, (k - 1.5) * .45, .6) for k, n in enumerate(C)]; [S.put(t + k * b, anvil(.7), .2, .55, .5) for k in (1, 3)]
        if i % 8 == 0: S.put(t, cym(), .55, 0, .5)
    for s, g in ((1, .5), (2, .62), (3, .68)): lead(S, s * 8 * bar, b, A, lambda f, d, i, s=s: choir(f, d, VOW[(i + s) % 7], .1, .3, 5), g, 0, .6)
    for s in (2, 3): lead(S, s * 8 * bar, b, A, lambda f, d, i: brass(f / 2, d), .36, .15, .4)
    return S.out(3.8)
MUSIC = {'boss_machine': machine, 'boss_replicant': replicant, 'boss_android': android, 'boss_colossus': colossus}

def save(name, x, q):
    x = np.atleast_2d(x).T; p = f'{OUT}/sounds/{name}.ogg'; os.makedirs(os.path.dirname(p), exist_ok=True)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', str(x.shape[1]), '-i', '-', '-c:a', 'libvorbis', '-q:a', str(q), '-map_metadata', '-1', '-fflags', '+bitexact', '-flags:a', '+bitexact', p], input=x.astype('<f4').tobytes(), check=True); return len(x) / SR
if __name__ == '__main__':
    want = sys.argv[1:]; js = {}
    for n, (fs, vol) in SFX.items():
        for i, f in enumerate(fs):
            fn = n + (str(i) if len(fs) > 1 else '')
            if not want or n in want: x = f(); x = x / (np.abs(x).max() + 1e-9) * .92 * vol; k = int(.004 * SR); x[-k:] *= np.linspace(1, 0, k); save(fn, x, 3); assert np.isfinite(x).all() and len(x) < 6 * SR, fn
        js[n] = {'subtitle': f'subtitles.nierautomata.{n}', 'sounds': [f'nierautomata:{n}{i}' if len(fs) > 1 else f'nierautomata:{n}' for i in range(len(fs))]}
    for n, f in MUSIC.items():
        if not want or n in want: x = f(); assert np.isfinite(x).all(); print(n, 'seconds %.1f' % save('music/' + n, x, 3), 'rms %.3f' % np.sqrt((x ** 2).mean()), flush=True)
        js[n] = {'sounds': [{'name': f'nierautomata:music/{n}', 'stream': True}]}
    json.dump(js, open(OUT + '/sounds.json', 'w'), indent=1); print(len(js), 'sound events')
