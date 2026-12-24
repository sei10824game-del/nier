"""Texel shaders for kit.Model.add(). Each returns a function(ctx) -> rgb | (rgb, glow) | (rgb, glow, alpha)."""
from kit import *
H1 = nrmz(np.array((-.25, -.62, -.74)))                                # painted key light (from the front, above)
H2 = nrmz(np.array((.55, -.35, .75)))                                  # painted rim light (from behind)

def line(d, w): return 1 - sst(w * .5, w, np.abs(d))                   # soft line mask, d = distance, w = half width
def spec(c, lo=.6, hi=.98): return sst(lo, hi, c.N @ H1) + .5 * sst(.7, 1, c.N @ H2)

def cloth(col, fold=.22, hi=.35, weave=.05, tint=None, ff=(1.1, .16), seed=3):
    b = rgb(col); t = rgb(tint) if tint is not None else mix(b, (1, .97, .92), .55)
    def f(c):
        k = c.uvn(*ff, seed); s = 1 + fold * 2 * (k - .5) + weave * (c.rng.random(len(c.u)) - .5) * 2
        r = b * s[:, None]; return mix(r, t, hi * spec(c) * (.25 + 1.1 * sst(.35, .75, k)))
    return f
def leather(col, hi=.55, wear=.25, seed=5):
    b = rgb(col); t = mix(b, (1, .96, .9), .7)
    def f(c):
        k = c.uvn(.9, .35, seed, 3); m = c.uvn(3.5, 3.5, seed + 9); r = b * (1 + .25 * (k - .5) * 2 + .12 * (m - .5))[:, None]
        r = mix(r, t, hi * sst(.72, .97, c.N @ H1) * (.35 + .9 * sst(.3, .7, k)) + .3 * hi * sst(.75, 1, c.N @ H2)); return mix(r, t, wear * sst(.62, .8, m) * .5)
    return f
def skin(col=0xf2d8c6, blush=.18):
    b = rgb(col) * 1.16; sh = b * (.80, .62, .58)
    def f(c):
        r = c.col(b) * (.97 + .05 * c.n(1.5))[:, None]; r = mix(r, sh, .38 * sst(-.1, .9, c.N[:, 1])); r = mix(r, b * (1.02, .84, .8), blush * sst(.4, .75, c.n(.35, 4)))
        return mix(r, (1, 1, 1), .16 * spec(c, .75, 1))
    f.ao = .72; f.up = .5; return f
def hair(col, dark=None, band=None, tip=None, strands=7.0, seed=2):
    b = rgb(col); d = rgb(dark) if dark is not None else b * .55; hi = rgb(band) if band is not None else mix(b, (1, 1, 1), .65); tp = rgb(tip) if tip is not None else None
    def f(c):
        k = fbm(np.c_[c.u * strands, c.v * .12, c.uid * 3.3], seed, 2); g = fbm(np.c_[c.u * strands * .3, c.v * .05, c.uid * 5.1], seed + 5, 2)
        r = mix(c.col(b), d, .62 * sst(.55, .25, k) + .28 * sst(.55, .3, g)); r = mix(r, d, .35 * sst(-.2, .9, c.N[:, 1]))
        y = c.P[:, 1] + .35 * (k - .5) + .12 * np.abs(c.P[:, 0]); r = mix(r, hi, .8 * sst(.55, .1, np.abs(y + 6.75)) * sst(.35, .6, k)); r = mix(r, hi, .45 * spec(c, .7, 1) * sst(.4, .7, k))
        if tp is not None: r = mix(r, tp, sst(.5, 1, c.v / c.h))
        return r
    f.ao = .5; f.up = .25; return f
def metal(col, wear=.5, brush=.12, grime=.25, hi=.6, seed=7, edge=.22, edgec=None):
    b = rgb(col); w = rgb(edgec) if edgec is not None else mix(b, (1, 1, 1), .55)
    def f(c):
        k = fbm(np.c_[c.u * .5, c.v * 6, c.uid * 2.2], seed, 2); g = c.n(.7, seed + 1); r = b * (1 + brush * 2 * (k - .5))[:, None]; r = r * (1 - grime * sst(.45, .75, g))[:, None]
        r = mix(r, w, hi * sst(.7, .98, c.N @ H1) * (.5 + .5 * k)); r = mix(r, w, wear * sst(edge, edge * .3, c.edge) * sst(.3, .6, c.n(2.2, seed + 3))); return r
    return f
def paintm(col, rust=.5, under=0x6a4a34, bands=(), rivet=0, seed=11, chips=.5, grime=.35, panel=(), dark=None, stain=.5):
    """Chipped machine enamel: rust patches, vertical stains, worn edges, seams (bands = v positions, panel = u fractions)."""
    b = rgb(col); u_ = rgb(under); lt = mix(b, (1, 1, 1), .35); dk = u_ * .45
    def f(c):
        n1 = c.n(.55, seed); n2 = c.n(2.3, seed + 2); n3 = fbm(np.c_[c.u * 1.6, c.v * .16, c.uid * 1.7], seed + 4, 3); r = b * (.93 + .16 * (c.n(4, seed + 5) - .5) * 2 + .1 * (n1 - .5))[:, None]
        r = mix(r, u_, grime * sst(.5, .8, n3) * (.4 + .6 * stain)); e = sst(.32, .06, c.edge); r = mix(r, lt, .35 * e * sst(.35, .6, n2))
        ch = sst(.66 - .16 * e, .70 - .16 * e, n2 * .55 + n1 * .5 + .02) * chips; r = mix(r, u_ * (.75 + .5 * n2)[:, None], np.clip(ch * 1.6, 0, 1) * (.4 + rust))
        for y in bands: d = c.v - y; r = mix(r, dk, .9 * line(d, .16)); r = mix(r, lt, .5 * line(d - .22, .1)); r = mix(r, u_, .45 * sst(1.3, 0, np.abs(d - .5)) * sst(.4, .65, n3))
        for x in panel: d = c.u - x * c.w; r = mix(r, dk, .85 * line(d, .13)); r = mix(r, lt, .35 * line(d - .18, .09))
        if rivet:
            uu = (c.u % rivet) - rivet / 2; ed = np.minimum(c.v, c.h - c.v); q = np.hypot(uu, ed - .45); r = mix(r, lt, .6 * sst(.2, .1, q)); r = mix(r, dk, .5 * line(q - .24, .08))
        return mix(r, lt, .22 * spec(c, .75, 1))
    return f
def flat(col, var=.06):
    b = rgb(col); return lambda c: b * (1 + var * 2 * (c.n(1.2) - .5))[:, None]
def glow(col, core=None, base=None):
    """Emissive: bright core, coloured rim (by facing)."""
    b = rgb(col); k = rgb(core) if core is not None else mix(b, (1, 1, 1), .6)
    def f(c): t = sst(.2, .95, -c.N[:, 2])[:, None] * .6; r = b * (1 - t) + k * t; return (r * .9 if base is None else c.col(base), r)
    return f
def lens(col, core=0xffffff, ring=0x1a1a1c, r=1.0, cen=None):
    """Machine eye on a disc/ball: dark ring, coloured iris, hot centre, measured around cen (x,y)."""
    b, k, o = rgb(col), rgb(core), rgb(ring)
    def f(c):
        cx, cy = cen if cen is not None else (np.median(c.P[:, 0]), np.median(c.P[:, 1])); d = np.hypot(np.abs(c.P[:, 0]) - abs(cx), c.P[:, 1] - cy) / r; m = sst(1.0, .86, d); r_ = mix(c.col(o), b, m); r_ = mix(r_, k, sst(.5, .2, d)); r_ = mix(r_, o, .7 * line(d - .68, .07))
        return r_, r_ * (m * (.55 + .45 * sst(.75, .2, d)))[:, None]
    return f

# ---- decorators: wrap a material with painted details
def deco(mat, *fs):
    def f(c):
        r = mat(c); r, g, *a = r if isinstance(r, tuple) else (r, None)
        for q in fs:
            o = q(c, r)
            if isinstance(o, tuple): r, g2 = o; g = g2 if g is None else np.maximum(g, g2)
            else: r = o
        return (r, g, *a)
    f.ao = getattr(mat, 'ao', .42); f.up = getattr(mat, 'up', 0); return f
def band(v0, v1, col, a=1.0, fr=False):
    """Stripe between v0..v1 (px along the part; negative = from the end; fr=fractions)."""
    k = rgb(col)
    def f(c, r): h = c.h if fr else 1; p = v0 * h if v0 >= 0 else c.h + v0 * h; q = v1 * h if v1 > 0 else c.h + v1 * h; return mix(r, k, a * ((c.v >= p) & (c.v <= q)))
    return f
def seams(us=(), vs=(), col=(0, 0, 0), a=.6, w=.09, hi=.25):
    k = rgb(col)
    def f(c, r):
        for x in us: d = c.u - x * c.w; r = mix(r, k, a * line(d, w)); r = mix(r, (1, 1, 1), hi * line(d - w * 1.6, w * .7))
        for y in vs: d = c.v - (y if y >= 0 else c.h + y); r = mix(r, k, a * line(d, w)); r = mix(r, (1, 1, 1), hi * line(d - w * 1.6, w * .7))
        return r
    return f
def where(mask, col, a=1.0):
    k = rgb(col); return lambda c, r: mix(r, k, a * mask(c))
def filigree(col, y0, y1, a=.8, f=1.5, w=.16, seed=0):
    """Embroidered scrollwork between rest heights y0..y1."""
    k = rgb(col)
    def g(c, r):
        u = c.u * f; v = c.v * f; q = np.sin(u * 2 + 1.6 * np.sin(v * 1.7 + seed)) * np.cos(v * 2.1 + 1.3 * np.sin(u * 1.1 + seed)); m = sst(y0, y0 + .5, c.P[:, 1]) * sst(y1 + .1, y1 - .1, c.P[:, 1])
        return mix(r, k, a * m * line(np.abs(q) - .32, w))
    return g
def hem(col, w=.22, a=1.0, off=0.0):
    k = rgb(col); return lambda c, r: mix(r, k, a * ((c.h - c.v > off) & (c.h - c.v < off + w)))
def rivets(step, inset=.45, r=.17, col=None):
    def f(c, q):
        for e in (c.v - inset, c.h - c.v - inset): d = np.hypot((c.u % step) - step / 2, e); q = mix(q, (.95, .93, .9), .5 * sst(r, r * .4, d)); q = mix(q, (.05, .04, .04), .5 * line(d - r * 1.25, r * .5))
        return q
    return f
def emblem(cx, cy, r, col, a=.9, z=-1):
    """YoRHa-like ring mark centred on rest position."""
    k = rgb(col)
    def f(c, q): d = np.hypot(c.P[:, 0] - cx, c.P[:, 1] - cy) / r; m = np.maximum(line(d - .85, .12), line(d - .4, .1)); return mix(q, k, a * m * (c.N[:, 2] * z > .2))
    return f
def buttons(xs, ys, r, col, dark=0x201810, back=False):
    k, d_ = rgb(col), rgb(dark)
    def f(c, q):
        fr = (c.N[:, 2] > .2) if back else (c.N[:, 2] < -.2)
        for x in xs:
            for y in ys: d = np.hypot(c.P[:, 0] - x, c.P[:, 1] - y) / r; q = mix(q, d_, fr * sst(1.35, 1.1, d)); q = mix(q, k, fr * sst(1.0, .85, d)); q = mix(q, d_, fr * .6 * line(d - .5, .12)); q = mix(q, (1, 1, .95), fr * .6 * sst(.5, .1, np.hypot(c.P[:, 0] - x + r * .3, c.P[:, 1] - y + r * .35) / r))
        return q
    return f
def laces(x, y0, y1, col, w=.09, half=.5, n=6, dark=None):
    k = rgb(col)
    def f(c, q):
        X = (c.P[:, 0] - x) / half; Y = (c.P[:, 1] - y0) / (y1 - y0); m = (np.abs(X) < 1) & (Y > 0) & (Y < 1) & (c.N[:, 2] < 0); t = (Y * n) % 1
        if dark is not None: q = mix(q, rgb(dark), m * .8)
        return mix(q, k, m * np.maximum(line(X - (2 * t - 1), w / half * 1.6), line(X + (2 * t - 1), w / half * 1.6)))
    return f
