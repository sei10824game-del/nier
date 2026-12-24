"""Machine lifeform parts shared by every archetype: plate materials per skin, ball head, drum body, arms, claws, feet, weapons."""
from mech import *
from kit import _isl
from types import SimpleNamespace as NS

# plate, under-rust, dark metal, steel, eye, amount of rust
SK = {'': (0xc6bdac, 0x6e4628, 0x5a5248, 0x8c8478, 0xffd24a, .65), 'gold': (0xd8a23a, 0x7a4c18, 0x8a5c22, 0xf0d488, 0xff5030, 0), 'hacked': (0x7e8488, 0x3a3230, 0x34383c, 0x9aa6b0, 0x50e8ff, .3),
      'rampage': (0x9a8a80, 0x5c2a20, 0x3c2c28, 0x8a7c74, 0xff2a20, .8), 'blood': (0xa89a8a, 0x5c3020, 0x4a3c36, 0x8c8478, 0xff3a28, .6), 'burn': (0x6a4a3c, 0x2a1814, 0x3a2620, 0x8a6a5a, 0xffe070, .7),
      'bronze': (0xa9824a, 0x4e3a20, 0x4a3822, 0xc8a468, 0xffe08a, .25), 'grave': (0x8c9080, 0x4a4030, 0x44463c, 0x8a8c80, 0xffd24a, .7), 'samurai': (0x8a3a34, 0x3a2420, 0x2c2828, 0xa08a60, 0xffd860, .35),
      'tier': (0xb8ae9c, 0x6e4628, 0x5a5248, 0x8c8478, 0x7aff8a, .6), 'beepy': (0x4a7fae, 0x2c3a48, 0x2e4256, 0xa8b4bc, 0xffe25a, .3), 'clown': (0xc4b8c0, 0x5a3a48, 0x50405a, 0xa098a4, 0xff5a90, .5),
      'dying': (0x98947a, 0x54462c, 0x4c4a3a, 0x84806c, 0xffb040, .9), 'purple': (0x7a5a9a, 0x6a4a30, 0x4a3a58, 0x8a7ca0, 0xffd24a, .4), 'reverse': (0xa89a84, 0x6e4628, 0x4c443c, 0x8c8478, 0xff5030, .7),
      'tan': (0xb89c68, 0x6e4a28, 0x5a4c34, 0x8c8068, 0xffd860, .5), 'silver': (0xc4c8d0, 0x5a5048, 0x4a4c56, 0xd8dce4, 0xff4030, .1), 'silverb': (0xc4c8d0, 0x5a5048, 0x4a4c56, 0xd8dce4, 0x50a0ff, .1), 'white': (0xd8d4c8, 0x7a5a3c, 0x5a5650, 0x9a968c, 0xffd24a, .4)}
def spl(col=0x7a0f0c, a=.9, f=.7, thr=.56, seed=77): c_ = rgb(col); return lambda c, r: mix(r, c_, a * np.clip(sst(thr, thr + .04, c.n(f, seed)) + .8 * sst(thr + .03, thr + .06, fbm(np.c_[c.u * 1.2, c.v * .22, c.uid * 3.], seed + 1, 3)), 0, 1))
def circuits(col, step=1.9, w=.09, a=.9, thr=.5):
    e = rgb(col)
    def f(c, r): q = np.minimum(np.abs(((c.u / step) % 1) - .5), np.abs(((c.v / step + .3) % 1) - .5)) * step; m = line(q, w) * (noise(np.c_[np.floor(c.u / step + .5), np.floor(c.v / step + .8), c.uid * 7.], 5) > thr); return mix(r, e, a * m), (e * (a * m)[:, None])
    return f
def molten(c, r): n = c.n(.6, 41) + .25 * (c.n(2, 42) - .5); q = np.exp(-(np.abs(n - .5) / .035) ** 2) + .8 * sst(.66, .8, n); h = mix(rgb(0xff4a10), rgb(0xffd070), q > .8); return mix(r, h, np.clip(q, 0, 1)), h * np.clip(q, 0, 1)[:, None]
def pal(k=''):
    p, u, d, s, e, ru = SK[k]; sm = k in ('gold', 'silver', 'silverb', 'bronze'); ex = {'hacked': (circuits(0x50e8ff),), 'blood': (spl(),), 'burn': (molten,), 'rampage': (spl(0x3a1410, .5, .5, .6), circuits(0xff3020, 2.6, .07, .8, .66)), 'dying': (spl(0x5a6a3a, .35, .5, .54),)}.get(k, ())
    def P(col=None, **kw):
        c = col or p
        if sm: kw.pop('rivet', 0); bd = kw.pop('bands', ()); m = metal(c, .55, .1, .3, .8, edgec=mix(rgb(c), (1, 1, 1), .6)); m = deco(m, lambda q, r: mix(r, rgb(u), .5 * sst(.58, .78, q.n(.6, 9)))) if k != 'silver' else m; m = deco(m, *[(lambda y: lambda q, r: mix(r, rgb(u) * .5, .85 * line(q.v - y, .14)))(y) for y in bd]) if bd else m
        else: m = paintm(c, ru, u, chips=.3 + .35 * ru, grime=.35 + .3 * ru, stain=.7, **kw)
        return deco(m, *ex) if ex else m
    D = metal(d, .6, edgec=mix(rgb(d), (1, 1, 1), .5)); S = metal(s, .6, edgec=mix(rgb(s), (1, 1, 1), .5))
    return NS(k=k, P=P, p=P(), b=P(bands=(3.1, 7.6)), D=D if k != 'burn' else deco(D, molten), S=S, e=e, c=p)
E_ = lambda g, s: g if s < 0 else g.mir()
def ballhead(m, bn, c, r, q, ey=.05, ex=.42, er=.135, sq=.92, rim=None, mat=None):
    """Bone-white ball head with two small lamps."""
    c = np.array(c, float); hr = np.array((r, r * sq, r * .96)); dots = [nrmz(np.array(v, float)) for v in ((.3, -.8, -.6), (-.3, -.8, -.6), (.55, -.62, -.55), (-.55, -.62, -.55), (0, -.95, -.3), (.8, -.3, .4), (-.8, -.3, .4))]
    pm = mat or q.P(); lt, dk = mix(rgb(q.c), (1, 1, 1), .4), rgb(SK[q.k][1])
    def hm(p, x):
        n = nrmz((p.P - c) / hr)
        for d in dots: a = np.arccos(np.clip(n @ d, -1, 1)) * r; x = mix(x, dk * .8, .75 * sst(.26, .14, a))
        for s in (-1, 1): e0 = nrmz(np.array((s * ex, -ey, -math.sqrt(1 - ex * ex)))); a = np.arccos(np.clip(n @ e0, -1, 1)) * r; x = mix(x, dk, .6 * sst(er * r * 3.2, er * r * 1.3, a) * sst(.25, .6, p.n(1.4, 8)))
        return x
    m.add(bn, ball(c, hr, 26, 16), deco(pm, hm))
    for s in (-1, 1): d = nrmz(np.array((s * ex, -ey, -math.sqrt(1 - ex * ex)))); eye(m, bn, c + d * hr * .985, er * r, q.e, d, rim or SK[q.k][2], 0xfff4c0, .3)
def drum(m, bn, q, y0, y1, r, z=.5, top=.36, k=1.0, mat=None):
    """Rusty two-band drum body with a domed top (y0 = top, y1 = bottom)."""
    h = y1 - y0; a, b = y0 + h * top, y0 + h * .80; s = r / 4.8
    m.add(bn, lathe([(0, y0), (r * .5, y0 + .12 * s), (r * .82, y0 + h * .10), (r * .93, a - .15 * s), (r * .90, a)], 28, (0, 0, z)), q.P(rivet=0)); m.add(bn, lathe([(r * .86, a - .1), (r * .96, a), (r, a + .25 * s), (r * 1.01, b - .2 * s), (r * .95, b)], 28, (0, 0, z)), mat or q.P(rivet=2.0 * s, panel=(.02, .25, .5, .75))); m.add(bn, lathe([(r * .9, b - .05), (r * 1.0, b + .05), (r * .99, b + h * .10), (r * .86, y1 - .15 * s), (r * .6, y1), (0, y1)], 28, (0, 0, z)), q.P())
def claw(m, bn, q, w, k=1.0, s=-1, d=(0, 1, 0), n=(0, 0, 1)):
    """Three-finger grabber hanging from the wrist w along d."""
    w, d, n = np.array(w, float), nrmz(np.array(d, float)), np.array(n, float); o = np.cross(d, n); A = lambda g, mt: m.add(bn, E_(g, s), mt)
    A(along(box((0, .55 * k, 0), (1.5 * k, 1.1 * k, 1.1 * k), .2 * k), w, w + d, tuple(n)), q.p); A(along(cyl((0, 0, 0), .55 * k, 1.5 * k, 10, .1, 'x'), w, w + d, tuple(n)), q.D)
    for u, v, cu in ((.55, -.35, 1), (.55, .35, 1), (-.6, 0, -1)):
        b = w + d * 1.0 * k + o * u * k + n * v * k; P = [b, b + d * .9 * k + o * cu * .55 * k, b + d * 1.9 * k + o * cu * .25 * k, b + d * 2.6 * k - o * cu * .35 * k]; A(tube(P, [.34 * k, .32 * k, .26 * k, .08 * k], 7, 2), q.p if v else q.S); A(ball(P[1], (.4 * k,) * 3, 8, 5), q.D)
def thinarm(m, sd, q, sh, el, wr, k=1.0, hand=True):
    """Bracket shoulder, plated upper arm, ring joint, rod forearm, claw. Coordinates given for the right side (x<0)."""
    s = -1 if sd == 'right' else 1; M = lambda p: (p[0] if s < 0 else -p[0], p[1], p[2]); a, f = sd + 'Arm', sd + 'Forearm'; m.bone(a, 'body', M(sh)); m.bone(f, a, M(el)); A = lambda b, g, mt: m.add(b, E_(g, s), mt); sh, el, wr = (np.array(v, float) for v in (sh, el, wr))
    A(a, along(box((0, .4 * k, 0), (.7 * k, 2.4 * k, 1.9 * k), .16), sh + (0, -1.2 * k, 0), sh + (el - sh) * .3), q.p); A(a, cyl(tuple(sh + (.35 * k, 0, 0)), .75 * k, 1.5 * k, 12, .12, 'x'), q.D)
    A(a, bar(sh + (el - sh) * .1, sh + (el - sh) * .92, .95 * k, 1.35 * k, .18), q.D); A(a, bar(sh + (el - sh) * .32 + (-.4 * k, 0, 0), sh + (el - sh) * .78 + (-.4 * k, 0, 0), .5 * k, 1.5 * k, .14), q.p)
    A(a, rod(sh + (el - sh) * .86, el + (el - sh) * .02, .78 * k, 12), q.p); A(f, ball(el, (.72 * k,) * 3, 10, 7), q.D); fd = nrmz(wr - el); A(f, rod(el + fd * .3 * k, wr, .42 * k, 10, r2=.36 * k), q.S); A(f, rod(el + fd * .5 * k, el + fd * 1.3 * k, .66 * k, 12), q.p); A(f, rod(wr - fd * .9 * k, wr - fd * .2 * k, .6 * k, 12), q.p)
    if hand: claw(m, f, q, wr, k * .9, s, fd)
def shoe(m, bn, q, c, k=1.0, s=-1, w=5.0, l=6.4):
    c = np.array(c, float); A = lambda g, mt: m.add(bn, E_(g, s), mt); x, y, z = c
    A(box((x, y + .25 * k, z - .5 * k), (w * k, 1.5 * k, l * k), .32 * k), q.p); A(box((x, y - .62 * k, z + .6 * k), (w * .72 * k, .7 * k, l * .6 * k), .18 * k), q.p); A(box((x, y + .55 * k, z - (l / 2 + .35) * k), (w * .8 * k, .8 * k, .9 * k), .2 * k), q.D); A(cyl((x, y - 1.2 * k, z + .8 * k), .85 * k, 2.2 * k, 12, .14, 'x'), q.D)
# ---- weapons: grip at the origin, pointing along -z
hot = lambda c=0xffb060, core=0xfff4d8: (lambda f: (setattr(f, 'ao', 1), f)[1])(lambda q: (mix(np.tile(rgb(c), (len(q.u), 1)), rgb(core), sst(.45, .1, q.edge)), mix(np.tile(rgb(c), (len(q.u), 1)), rgb(core), sst(.45, .1, q.edge)) * (.55 + .45 * sst(.8, .1, q.edge))[:, None]))
def shaft(L0, L1, r=.38, wrap=None): return tube([(0, 0, L0), (0, 0, (L0 + L1) / 2), (0, 0, L1)], r, 9, 1)
def wraps(col=0x5a4632): return deco(leather(col), lambda c, r: mix(r, rgb(col) * .4, .7 * line(((c.v * 1.1 + c.u * .4) % 1) - .5, .14)))
def yz(poly, t, b=.12): return plate(poly, t, b).rot(0, 90, 0)                   # polygon in (z,y) -> thin in x; x of the polygon points to -z
def weapons(m, par, at, q, kinds, k=1.0, side=-1):
    m.bone('weapon', par, at); at = np.array(at, float); D = metal(0x5c5148, .8, edgec=0xb0a490); I = paintm(0x7a746a, .7, 0x5c3a24, chips=.6); ED = deco(metal(0x9c968c, .7, edgec=0xf0ece0), lambda c, r: mix(r, rgb(0x5c3a24), .7 * sst(.5, .68, c.n(.8, 5))))
    def add(n, parts, tr): m.bone(n, 'weapon', tuple(at), dyn=TR(*[tuple(np.array(v) * k) for v in tr])); [m.add(n, g.scl(k).mv(*at), mt) for g, mt in parts]
    pz = lambda P: [(-z, y) for z, y in P]
    if 'axe' in kinds: add('axe', [(shaft(4, -12.6), wraps()), (yz(pz([(-8.8, -.7), (-9.8, -4.8), (-15.6, -7.0), (-14.6, -3.0), (-15.4, .4), (-12.0, .7)]), .5, .22), ED), (yz(pz([(-9.0, .7), (-10.2, 2.9), (-12.8, 3.2), (-12.0, .7)]), .6, .2), I), (box((0, -.2, -10.9), (1.3, 2.0, 3.8), .22), I), (cyl((0, 0, 4.2), .62, .9, 10, .1, 'z'), D)] + [(ball((x, -.3, z), (.24,) * 3, 6, 4), D) for x in (-.68, .68) for z in (-9.8, -12)], ((0, -4, -10), (0, -5, -15.5)))
    if 'spear' in kinds: add('spear', [(shaft(6, -17), wraps(0x4c443a)), (along(blade([(0, 1.1, .5), (2.2, 1.5, .55), (6.0, .9, .4), (8.6, .06, .1)]), (0, 0, -16.4), (0, 0, -25), (0, 1, 0)), ED), (cyl((0, 0, -16.2), .75, 1.6, 10, .14, 'z'), I), (cyl((0, 0, 6), .55, 1.2, 10, .14, 'z'), I), (yz(pz([(-15.4, .5), (-17.4, 2.6), (-16.4, .4)]), .4, .1), I), (yz(pz([(-15.4, -.5), (-17.4, -2.6), (-16.4, -.4)]), .4, .1), I)], ((0, 0, -15), (0, 0, -25)))
    if 'hammer' in kinds: add('hammer', [(shaft(4, -13), wraps()), (box((0, 0, -13.4), (4.4, 7.4, 4.4), .5), I)] + [(box((0, y, -13.4), (5.0, 1.0, 5.0), .22), ED) for y in (-3.4, 3.4)] + [(cyl((0, y, -13.4), 1.6, .8, 14, .18, 'y'), D) for y in (-4.2, 4.2)] + [(ball((x, 0, z), (.36,) * 3, 7, 4), D) for x in (-2.2, 2.2) for z in (-14.6, -12.2)], ((0, 0, -9), (0, 0, -16)))
    if 'staff' in kinds:
        ob = _lens(np.array((0, 0, -16.6)) * k + at, 1.9 * k, q.e if q.k in ('hacked', 'gold') else 0xff9a4a, 0xfff6e0) if False else glow(0xff8a3a, 0xfff2d0); add('staff', [(shaft(6, -13.6), wraps(0x4c443a)), (cyl((0, 0, -13.6), .9, 1.2, 12, .16, 'z'), I), (ball((0, 0, -17.0), (1.7,) * 3, 16, 10), ob)] + [(tube([(math.cos(a) * .7, math.sin(a) * .7, -13.8), (math.cos(a) * 2.5, math.sin(a) * 2.5, -16.0), (math.cos(a) * 2.2, math.sin(a) * 2.2, -18.6), (math.cos(a) * .9, math.sin(a) * .9, -20.0)], [.34, .32, .24, .08], 6, 2), I) for a in (0.5, 2.07, 3.64, 5.21)], ((0, 0, -13), (0, 0, -20)))
    if 'gun' in kinds: add('gun', [(cyl((0, 5.2, 0), .55, 7.4, 12, .1), D), (cyl((0, 9.0, 0), .75, .8, 12, .1), I), (box((0, .8, -.1), (1.3, 3.4, 2.2), .25), I), (cyl((0, .8, -.1), 1.0, 2.0, 12, .2), D), (loft([(0, -.2, .8, .45, .7), (0, -.8, 2.2, .45, .7), (0, -.6, 3.4, .5, .8)], 9, 2, (.1, .2)), leather(0x5a3a22))], ((0, 0, 0), (0, 0, 0)))
def studwall(m, bn, q, c, r, y0, y1, n=6, stud=True, arc=100, mat=None):
    """Tall curved shield wall of stacked rings with round studs."""
    h = (y1 - y0) / n; x0, z0 = c
    for i in range(n):
        a, b = y0 + i * h, y0 + (i + 1) * h; m.add(bn, loft([(x0, a + .1, z0, r - .15, r - .15), (x0, a + .35, z0, r, r), (x0, b - .35, z0, r, r), (x0, b - .1, z0, r - .15, r - .15)], 20, 1, arc=(-arc, arc), thick=.7), mat or q.P(rivet=0))
        if stud:
            for t in np.linspace(-arc * .8, arc * .8, 5): g = math.radians(t); d = np.array((math.sin(g), 0, -math.cos(g))); p = np.array((x0, (a + b) / 2, z0)) + d * r; m.add(bn, along(cyl((0, .3, 0), .82, .8, 12, .24), p, p + d), q.S)
def rhat(m, bn, y, r, k=1.0, z=0.0):
    """Gunman hat."""
    f = lambda V: V + np.c_[0 * V[:, 0], -.14 * np.maximum(np.abs(V[:, 0]) - r * .7, 0) ** 1.4 + .02 * V[:, 2] ** 2 * 0, 0 * V[:, 0]]; mt = leather(0x3a2a20, .5, .4)
    m.add(bn, lathe([(0, y - r * .95), (r * .5, y - r * 1.02), (r * .74, y - r * .8), (r * .86, y - .1), (r * 1.75, y + .1), (r * 1.78, y + .3), (r * .8, y + .35)], 26, (0, 0, z)).map(f), mt); m.add(bn, cyl((0, y - .5, z), r * .89, .8, 26, .1), leather(0x1c1410)); m.add(bn, cyl((0, y - .5, z - r * .86), .55, .5, 12, .12, 'z'), metal(0xd8a840))
