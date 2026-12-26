"""Effect sprites: textures/vfx/*.png (additive geometry) and textures/particle/*.png + particles/glow.json."""
import json, os
import numpy as np
from PIL import Image
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src/main/resources/assets/nierautomata'); rng = np.random.default_rng(4)
def save(p, a, rgb=None):
    a = np.clip(a, 0, 1); im = np.zeros((*a.shape, 4)); im[..., :3] = 1 if rgb is None else np.clip(rgb, 0, 1); im[..., 3] = a; os.makedirs(os.path.dirname(f'{R}/{p}'), exist_ok=True); Image.fromarray((im * 255).astype(np.uint8), 'RGBA').save(f'{R}/{p}', optimize=True)
def grid(n, m=None): y, x = np.mgrid[0:n, 0:m or n]; return (x + .5) / (m or n) * 2 - 1, (y + .5) / n * 2 - 1
def sm(n, m, sy, sx):                                                    # smooth tileable noise
    f = np.fft.fft2(rng.random((n, m))); ky, kx = np.fft.fftfreq(n)[:, None], np.fft.fftfreq(m)[None]; z = np.real(np.fft.ifft2(f * np.exp(-((ky * sy) ** 2 + (kx * sx) ** 2) * 20))); return (z - z.min()) / np.ptp(z)
x, y = grid(128); r = np.hypot(x, y); w = np.clip(1 - r, 0, 1)
save('textures/vfx/flare.png', np.clip(.55 * w ** 2.2 + np.exp(-(r / .17) ** 2) + .25 * np.exp(-(r / .4) ** 2) * w, 0, 1))
a = np.arctan2(y, x); sp = sum(k * np.exp(-np.abs(np.sin((a - p) / 2 * 2)) * r * s) for k, p, s in ((1, 0, 42), (1, np.pi / 2, 42), (.5, .8, 60), (.45, 2.3, 60))); save('textures/vfx/star.png', np.clip(sp * w ** 1.6 * 1.1 + np.exp(-(r / .07) ** 2), 0, 1))
n = sm(128, 128, 9, 9); rg = np.exp(-((r - .86) / .035) ** 2) + .45 * np.exp(-((r - .74) / .14) ** 2) * (.4 + .9 * n) * (r < .9); rays = .5 + .5 * np.sin(a * 46 + 9 * n); save('textures/vfx/ring.png', (rg + .22 * rays * np.clip((r - .35) / .5, 0, 1) * (r < .86)) * (r < .99))
x, y = grid(128, 64); n = sm(128, 64, 14, 3); save('textures/vfx/beam.png', np.exp(-(x / .24) ** 2) + .55 * np.exp(-(x / .5) ** 2) * (.35 + 1.1 * n) * np.clip(1 - np.abs(x), 0, 1))
u, v = np.meshgrid((np.arange(256) + .5) / 256, (np.arange(64) + .5) / 64); n = sm(64, 256, 2.2, 26); n2 = sm(64, 256, 1.2, 40)
save('textures/vfx/slash.png', (np.exp(-v / .05) + (1 - v) ** 2.1 * (.25 + 1.0 * np.clip(n * 1.7 - .35, 0, 1)) + .35 * (1 - v) * (n2 > .62)) * np.clip(u / .5, 0, 1) ** .8 * np.clip((1 - u) / .03, 0, 1) * np.clip((1 - v) / .1, 0, 1))
x, y = grid(32); r = np.hypot(x, y); w = np.clip(1 - r, 0, 1); save('textures/particle/glow.png', np.clip(w ** 2 * .7 + np.exp(-(r / .3) ** 2), 0, 1) * (w > 0))
x, y = grid(32); save('textures/particle/spark.png', np.exp(-(x / .3) ** 2) * np.clip(1 - np.abs(y), 0, 1) ** .7)
x, y = grid(64); r = np.hypot(x, y); n = sm(64, 64, 5, 5); n2 = sm(64, 64, 2.5, 2.5); d = np.clip(1.15 - r * (1.05 + .5 * (n - .5)) - .55 * (n2 - .3), 0, 1); s = np.clip(.75 + .5 * (n - .5) - .25 * y, 0, 1); save('textures/particle/smoke.png', np.clip(d * 1.8, 0, 1) * np.clip((1 - r) * 4, 0, 1), s[..., None].repeat(3, 2))
# energy bullets: solid ball (white core, coloured body, dark outline) tinted by vertex colour; body in RGB, so grey = tint
x, y = grid(256); r = np.hypot(x, y); body = np.clip(1.25 - r * .75, 0, 1); core = np.clip((.42 - r) / .12, 0, 1); rim = np.exp(-((r - .8) / .07) ** 2); save('textures/vfx/orb.png', np.clip((.94 - r) / .02, 0, 1), np.clip(body * (1 - .75 * rim) , 0, 1)[..., None].repeat(3, 2)); save('textures/vfx/orbcore.png', np.clip(core + .35 * np.exp(-(r / .55) ** 2), 0, 1))
os.makedirs(R + '/particles', exist_ok=True); json.dump({'textures': ['nierautomata:glow', 'nierautomata:spark', 'nierautomata:smoke']}, open(R + '/particles/glow.json', 'w'))
x, y = grid(128, 32); save('textures/vfx/streak.png', (np.exp(-(x / .2) ** 2) + .35 * np.exp(-(x / .55) ** 2) * np.clip(1 - np.abs(x), 0, 1)) * np.clip(1 - np.abs(y), 0, 1) ** .8)
# smoke sheet: 2 x 2 billowing puffs, density built from many soft lobes, lit from above
sheet, lum = np.zeros((256, 256)), np.ones((256, 256))
for q in range(4):
    x, y = grid(128); d = np.zeros((128, 128)); hgt = np.zeros((128, 128))
    for _ in range(34): t, rr = rng.random() * 6.283, rng.random() ** .6 * .55; s = .16 + .2 * rng.random() * (1 - rr); g = np.clip(1 - ((x - rr * np.cos(t)) ** 2 + (y - rr * np.sin(t)) ** 2) / s ** 2, 0, 1); d += g ** 1.5 * .5; hgt += np.exp(g * 5) * (g > 0) * s
    hgt = np.log1p(hgt) / 5; d *= .55 + .9 * sm(128, 128, 3.2, 3.2); edge = np.clip((1 - np.hypot(x, y)) * 2.2, 0, 1) ** 1.3; gy, gx = np.gradient(hgt); s_ = np.s_[128 * (q // 2):128 * (q // 2) + 128, 128 * (q % 2):128 * (q % 2) + 128]
    sheet[s_] = np.clip(1 - np.exp(-d * 1.05), 0, 1) * edge; lum[s_] = np.clip(.74 + 5 * gy + 2 * gx + .16 * (sm(128, 128, 2, 2) - .5), .45, 1)
k = np.exp(-(np.hypot(np.fft.fftfreq(256)[:, None], np.fft.fftfreq(256)[None]) * 24) ** 2); blur = lambda z: np.real(np.fft.ifft2(np.fft.fft2(z) * k))
save('textures/vfx/smoke.png', np.clip(blur(sheet), 0, 1) ** 1.25, blur(lum)[..., None].repeat(3, 2))
# red girls' sphere: glassy dark-red ball with a hot rim (egoorb) and blue-violet lightning inside (egobolt, spun and flickered by the renderer)
x, y = grid(256); r = np.hypot(x, y); n = sm(256, 256, 7, 7); n2 = sm(256, 256, 14, 14); rim = np.exp(-((r - .88) / .05) ** 2); d = np.clip(.18 + .75 * np.clip(n * 1.9 - .62, 0, 1) + .25 * (n2 - .5) - .25 * r, 0, 1); hi = np.exp(-(((x + .35) / .3) ** 2 + ((y + .42) / .2) ** 2))
save('textures/vfx/egoorb.png', np.clip((.96 - r) / .03, 0, 1) * np.clip(.74 + .26 * rim + .2 * d, 0, 1), np.stack([.16 + .8 * d + rim + .25 * hi, .01 + .1 * d + .36 * rim + .12 * hi, .02 + .08 * d + .3 * rim + .12 * hi], -1))
b = np.zeros((256, 256))
def bolt(p, a, n, w):
    global b
    for i in range(n):
        q = p + np.array((np.cos(a), np.sin(a))) * .11; t = np.clip(((x - p[0]) * (q - p)[0] + (y - p[1]) * (q - p)[1]) / .0121, 0, 1); dd = np.hypot(x - p[0] - t * (q - p)[0], y - p[1] - t * (q - p)[1]); b = np.maximum(b, w * np.exp(-(dd / .011) ** 2) + .4 * w * np.exp(-(dd / .045) ** 2))
        if np.hypot(*q) > .86: return
        if rng.random() < .28 and w > .5: bolt(q, a + rng.choice((-1, 1)) * .9, n // 2, w * .7)
        p = q; a += rng.normal(0, .55)
for i in range(4): bolt(np.array((.1 * np.cos(i * 1.7), .1 * np.sin(i * 1.7))), i * 1.7 + rng.normal(0, .3), 12, 1.)
save('textures/vfx/egobolt.png', b * (r < .9), np.stack([.35 + .65 * b ** 3, .4 + .6 * b ** 3, np.ones_like(b)], -1))
