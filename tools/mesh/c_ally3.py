"""Pascal, pods, grimoires, Emil."""
from c_ally2 import *

def pascal():
    m = Human('ally_pascal', Body(male=True)); b = m.b; R = 0x6e4238; rs = lambda **k: paintm(R, .35, 0x3a2018, chips=.45, grime=.5, stain=.6, **k); dk = metal(0x3a3438, .6, edgec=0xa8988c); br = metal(0xb08848, .5); m.parts.clear()
    m.B['chest']['pivot'] = np.array((0, 7.2, 0.)); m.B['head']['pivot'] = np.array((0, -.6, 0.)); AX = 4.3
    for sd, x in (('right', -1), ('left', 1)):
        for n_, p in (('Arm', (x * AX, .9, 0)), ('Forearm', (x * (AX + .3), 5.4, 0)), ('Leg', (x * 1.9, 9.2, 0)), ('Shin', (x * 1.9, 15.6, 0)), ('Foot', (x * 1.9, 22.0, .1))): m.B[sd + n_]['pivot'] = np.array(p, float)
    m.B['body']['pivot'] = m.B['torso']['pivot'] = np.array((0, 9.2, 0.))
    # barrel trunk with riveted plates, chest instruments
    tr = deco(rs(bands=(1.9, 5.6), panel=(.25, .75)), rivets(1.25, .5, .16)); m.add('chest', lathe([(0, -1.35), (1.7, -1.3), (2.6, -.8), (3.35, .3), (3.75, 2.2), (3.8, 4.4), (3.55, 6.2), (2.9, 7.6), (0, 7.7)], 28, hard=40), tr); m.add('chest', lathe([(1.75, -1.75), (2.0, -1.7), (2.05, -1.0), (1.7, -.9)], 22), dk)
    m.add('chest', box((-1.2, 1.6, -3.35), (1.6, .2, .4), .06), dk); m.add('chest', cyl((-1.7, 3.3, -3.6), 1.0, .5, 16, .12, 'z'), br); m.add('chest', cyl((-1.7, 3.3, -3.82), .78, .16, 16, .03, 'z'), deco(flat(0xeae2c8), lambda c, r: mix(r, rgb(0x40322a), line(np.hypot(c.P[:, 0] + 1.7, c.P[:, 1] - 3.3) - .62, .06) + line((c.P[:, 0] + 1.7) * .8 - (c.P[:, 1] - 3.3) * .5, .08)))); m.add('chest', box((1.6, 1.9, -3.45), (1.5, 1.1, .4), .1), dk)
    for i in range(3): m.add('chest', cyl((1.1 + .5 * i, 1.9, -3.7), .16, .2, 7, .04, 'z'), glow((0xffc040, 0x60d8ff, 0xff6040)[i], base=0x907030))
    m.add('torso', cyl((0, 8.3, 0), 2.5, 1.6, 20, .3), dk); m.add('torso', box((0, 9.4, 0), (4.4, 1.6, 2.2), .4), rs())
    # exhaust pipes and tank on the back
    for q in (1, -1): m.pair_('chest', tube([(-1.2 * 1, 5.2, 3.2), (-1.5, 2.0, 4.1), (-1.6, -1.6, 4.0), (-1.7, -3.0, 3.4), (-2.0, -3.4, 4.4)], .62, 10, 4), dk) if q > 0 else None
    m.add('chest', cyl((0, 3.2, 3.9), 1.35, 5.6, 14, .4), rs(rivet=1.2)); m.add('chest', cyl((0, .2, 3.9), .7, .7, 10, .15), br)
    # cylinder head: goggle lenses, slotted mouth
    slot = lambda c, r: mix(r, rgb(0x120a08), (c.N[:, 2] < -.1) * sum((np.abs(c.P[:, 0] - x) < .17) * (np.abs(c.P[:, 1] + 1.95 + .1 * abs(x)) < .6) * 1.0 for x in (-1.05, -.35, .35, 1.05)))
    m.add('head', lathe([(0, -7.0), (1.0, -6.9), (1.85, -6.3), (2.1, -5.4), (2.1, -1.4), (2.0, -1.0), (0, -.95)], 26), deco(rs(bands=(3.0,)), slot, rivets(1.1, .4, .14))); m.add('head', cyl((0, -1.15, 0), 2.28, .7, 26, .15), dk); m.add('head', cyl((0, -.5, 0), 1.3, 1.0, 14, .1), dk); m.add('head', cyl((0, -7.2, 0), .5, .5, 10, .1), dk)
    for q in (1, -1): m.add('head', cyl((q * .98, -4.3, -1.85), .88, 1.1, 16, .15, 'z'), br); m.add('head', ball((q * .98, -4.3, -2.38), (.7, .7, .22), 14, 6), lens(0x38c0f0, 0xe0ffff, r=.72, cen=(.98, -4.3)))
    m.add('head', cyl((0, -4.3, 0), 2.18, .5, 26, .1), dk); m.add('head', box((0, -4.3, -2.1), (.6, .3, .5), .08), dk)
    # segmented arms with armoured shoulders and clawed grips
    Y = lambda y: y; P = m.pair
    P('Arm', cyl((-AX, .9, 0), .95, 1.4, 14, .2, 'x'), dk); P('Arm', loft([(-AX - .1, -.9, 0, .7, .9), (-AX - .5, -.4, 0, 1.15, 1.4), (-AX - .6, 1.0, 0, 1.2, 1.45), (-AX - .5, 2.6, 0, .95, 1.1)], 12, 2, (.2, .1), e=2.8), rs(rivet=1.0)); P('Arm', cyl((-AX - .3, 3.7, 0), .5, 3.2, 10, .1), dk); P('Arm', box((-AX - .9, .9, 0), (.5, 1.6, 1.6), .15), dk)
    P('Forearm', cyl((-AX - .3, 5.4, 0), .78, 1.5, 12, .15, 'x'), br); P('Forearm', loft([(-AX - .3, 5.6, 0, .62, .62), (-AX - .3, 6.4, 0, .9, .9), (-AX - .3, 8.8, 0, .8, .8), (-AX - .3, 9.4, 0, .5, .5)], 12, 1, (.1, .1)), rs(rivet=.9)); P('Forearm', cyl((-AX - .3, 9.8, 0), .55, .7, 10, .1), dk)
    for i, a in enumerate((-50, 0, 50)): a = math.radians(a); P('Forearm', tube([(-AX - .3 - .3, 10.0, -.6 * math.sin(a)), (-AX - .75, 10.9, -.95 * math.sin(a)), (-AX - .5, 11.8, -.75 * math.sin(a))], [.28, .26, .12], 6, 2), dk)
    P('Forearm', tube([(-AX + .1, 10.0, 0), (-AX + .5, 10.8, 0), (-AX + .2, 11.6, 0)], [.28, .26, .12], 6, 2), dk)
    x = -1.9; P('Leg', cyl((x, 9.4, 0), .95, 1.7, 14, .2, 'x'), dk); P('Leg', loft([(x, 9.8, 0, .75, .8), (x, 11.0, 0, 1.0, 1.1), (x, 13.4, 0, .85, .95), (x, 14.6, 0, .55, .6)], 12, 1, (.1, .1), e=2.6), rs(rivet=1.0)); P('Shin', cyl((x, 15.6, 0), .85, 1.6, 14, .15, 'x'), br); P('Shin', cyl((x, 15.6, 0), .5, 1.9, 10, .1, 'x'), dk); P('Shin', cyl((x - .35, 18.6, .3), .3, 5.4, 8, .05), dk); P('Shin', cyl((x + .35, 18.6, .3), .3, 5.4, 8, .05), dk); P('Shin', loft([(x, 16.6, -.3, .7, .7), (x, 18.2, -.3, .8, .75), (x, 20.6, -.1, .55, .55)], 10, 1, (.15, .1), e=2.8), rs())
    P('Foot', cyl((x, 21.9, .1), .6, 1.5, 12, .12, 'x'), dk); P('Foot', loft([(x, 22.9, 1.1, .8, .65), (x, 22.7, 0, 1.0, .95), (x, 23.1, -1.4, 1.1, .75), (x, 23.4, -2.6, .9, .45)], 10, 1, (.25, .3), e=3, ref=(0, 1, 0)), rs(rivet=1.0)); P('Foot', box((x, 23.8, -.7), (2.1, .4, 3.9), .1), dk)
    m.bone('weapon', 'rightForearm', (-AX - .3, 10.4, 0), solo=True); m.bone('pod', 'body'); return m

def podu(stone=0xb9b4a8, lamp=0xd9782c, dark=0x3a3630):
    """Stand-alone pod: the android's pod with its limbs on the fin bones."""
    m = Model('ally_pod', 512); m.bone('body', None, (0, 16, 0)); s = 1.35; at = (0, 15, 0); m.bone('rightFin', 'body', (-2.3 * s, 15 + 2.2 * s, 0)); m.bone('leftFin', 'body', (2.3 * s, 15 + 2.2 * s, 0)); m2 = Model('x'); m2.bone('b'); pod(m2, 'b', at, s, stone, lamp, dark, ('p', 'muzzle')); m.bone('muzzle', 'body', tuple(m2.B['muzzle']['pivot']))
    for bn, g, mt in m2.parts:
        c = g.V.mean(0); side = abs(c[0]) > 1.6 * s and c[1] > at[1] + 2.0 * s; m.add('muzzle' if bn == 'muzzle' else ('leftFin' if c[0] > 0 else 'rightFin') if side else 'body', g, mt)
    return m

def book():
    m = Model('ally_grimoire', 1024); m.bone('body', None, (0, 16, 0)); W, H, D = 4.6, 6.6, 1.1
    def relief(kind, X, Y):
        """Height field (0..1) of the cover ornament in cover space X -1..1, Y -1..1 (down)."""
        fr = np.maximum(np.abs(X), np.abs(Y)); h = sst(.90, .93, fr) * .8 + .35 * line(fr - .86, .02)
        if kind == 'weiss':
            q = np.abs(np.sin(X * 9 + 2.2 * np.sin(Y * 6)) * np.cos(Y * 7 + 2.0 * np.sin(np.abs(X) * 6)) - .15); h = np.maximum(h, .55 * line(q, .22) * (fr < .9)); d = np.hypot(X / .45, (Y - .18) / .52); m_ = d < 1
        elif kind == 'noir':
            a = np.hypot(X / .62, (Y - .1) / .8); h = np.maximum(h, .55 * line(a - .98, .05) + .5 * line(a - .72, .04) + .4 * (np.sin(np.arctan2(Y - .1, X) * 22) > .35) * (a > .76) * (a < .93)); h = np.maximum(h, .6 * sst(.26, .2, np.hypot(np.abs(X) - .72, np.abs(Y) - .74)) * (.6 + .4 * np.sin(np.hypot(np.abs(X) - .72, np.abs(Y) - .74) * 60))); d = np.hypot(X / .4, (Y - .2) / .5); m_ = d < 1
        else:
            r = np.hypot(X * .72, (Y - .28)); th = np.arctan2(Y - .28, X); w = np.floor(r * 13); g = np.abs((r * 13 % 1) - .5) > .3; gap = np.modf(np.abs(np.sin((np.floor(th * 5.1 + w) * 12.9898 + w * 78.233)) * 43758.5))[0] > .72; h = np.maximum(h, .55 * (g ^ gap) * (r > .42) * (fr < .86)); d = np.hypot(X / .56, (Y - .42) / .42); m_ = d < 1
        return h, d, m_
    def cover(kind, base, gold, field):
        B, G, F = rgb(base), rgb(gold), rgb(field)
        def f(c):
            X, Y = c.P[:, 0] / W, (c.P[:, 1] - 16) / H; e = .012; h, d, m_ = relief(kind, X, Y); hx = relief(kind, X + e, Y)[0]; hy = relief(kind, X, Y + e)[0]; sh = np.clip(((h - hx) * -.5 + (h - hy) * -.9) * 1.6, -.6, .6); r = mix(np.tile(F, (len(X), 1)), G, sst(.15, .4, h)); r = r * (.85 + .3 * c.n(1.6))[:, None] * (1 + sh)[:, None]; r = mix(r, rgb(0x4a4038) * .5, .4 * sst(.55, .75, c.n(.8, 4)))
            return r
        f.ao = .62; return f
    def dome(kind, gold):
        G = rgb(gold)
        def f(c):
            X, Y = c.P[:, 0], c.P[:, 1] - 16; r = np.tile(G, (len(X), 1)) * (.85 + .25 * c.n(1.8))[:, None]; dk = G * .28; ax = np.abs(X); g = np.zeros((len(X), 3))
            if kind == 'weiss': r = mix(r, dk, sst(.24, .1, np.abs(Y - .2 - .35 * (ax - .9)) + .5 * np.maximum(np.abs(ax - .95) - .5, 0))); e = sst(.22, .12, np.hypot(ax - .95, Y - .38)); r = mix(r, dk, line(Y - 3.2 + .16 * np.cos(X * 3), .14) * (ax < .9)); r = mix(r, dk, .7 * line(Y - .3 + .55 * ax - .2 * np.sin(X * 3) + 1.1, .1)); g = e[:, None] * rgb(0xfff0c0)
            elif kind == 'noir': d = np.hypot(ax - .72, Y - 1.0); r = mix(r, dk, sst(.5, .42, d)); e = sst(.3, .16, d); g = e[:, None] * rgb(0xff5040); r = mix(r, dk, sst(.2, .1, np.abs(Y - 3.0 - .5 * np.cos(X * 1.3) + .45)) * (ax < 1.25)); r = mix(r, dk, (ax < .16) * sst(.35, .25, np.abs(Y - 1.9)))
            else: r = mix(r, dk, .8 * line(np.hypot((ax - 1.05), (Y - 2.2) * 1.2) - .82, .1)); r = mix(r, dk, line(Y - 2.25, .12) * (np.abs(ax - 1.05) < .7)); r = mix(r, dk * .6, (ax < .42) * (np.abs(Y - 4.35) < .45)); e = line(Y - 2.25, .1) * (np.abs(ax - 1.05) < .6); g = e[:, None] * rgb(0xffb050)
            return mix(r, np.clip(g, 0, 1), g.max(1)), g
        f.ao = .6; return f
    KS = dict(weiss=(0xd8d2c4, 0xcfc8b8, 0x4a241a, 0xe0dace), noir=(0x565c4c, 0x9fb4b0, 0x3e6a70, 0xb4c4c0), rubrum=(0x5a3410, 0xc08a3a, 0x3a120a, 0xc8a05a)); pg = deco(flat(0xe4d8b8), lambda c, r: r * (1 - .3 * line(((c.v if False else c.P[:, 2] * 3.2) % 1) - .5, .22))[:, None])
    for k, (base, gold, field, dm) in KS.items():
        m.bone(k, 'body', (0, 16, 0), solo=True); m.add(k, box((.15, 16, 0), (2 * W - .5, 2 * H - .6, 2 * D - .2), .08), pg); m.add(k, loft([(-W - .1, 16 - H, 0, .5, D + .22), (-W - .1, 16 + H, 0, .5, D + .22)], 12, 1, (.1, .1), arc=(180, 360)), leather(base, .5, .5))
        for y in (-4.6, -1.6, 1.6, 4.6): m.add(k, loft([(-W - .1, 16 + y - .3, 0, .62, D + .34), (-W - .1, 16 + y + .3, 0, .62, D + .34)], 12, 1, (.1, .1), arc=(180, 360)), metal(gold, .6))
        for fin, sg in (('F', -1), ('B', 1)):
            sp, nm = f'{k}Sp{fin}', f'{k}{fin}'; m.bone(sp, k, (-W, 16, sg * D), (90, 0, 0)); m.bone(nm, sp, (-W, 16, sg * D), (-90, 0, 0)); m.add(nm, box((0, 16, sg * (D + .12)), (2 * W + .1, 2 * H + .2, .34), .1), cover(k, base, gold, field))
            for sx in (-1, 1):
                for sy in (-1, 1): m.add(nm, box((sx * (W - .45), 16 + sy * (H - .45), sg * (D + .28)), (1.1, 1.1, .2), .09), metal(gold, .6))
        el = dict(weiss=(2.05, 3.3, 1.2), noir=(1.85, 3.2, 1.3), rubrum=(2.6, 2.75, 2.75))[k]; m.add(f'{k}F', ball((0, 16 + el[2], -D - .22), (el[0], el[1], 1.0), 22, 12), dome(k, dm))
        if k == 'weiss':
            for q in (1, -1): m.add(f'{k}F', tube([(q * .4, 13.8, -D - 1.1), (q * 1.6, 12.6, -D - .8), (q * 2.6, 13.4, -D - .5), (q * 3.0, 15.2, -D - .4), (q * 2.6, 17.6, -D - .4), (q * 2.9, 20.4, -D - .4)], [.3, .26, .22, .2, .22, .3], 7, 3), metal(dm, .6))
            m.add(f'{k}F', tube([(-1.4, 12.2, -D - .7), (.2, 13.9, -D - 1.25), (2.0, 14.6, -D - .9)], [.12, .3, .08], 7, 3), metal(dm, .6))
        if k == 'noir':
            for r_ in (2.5, 3.0): m.add(f'{k}F', loft([(r_ * math.cos(a), 17.4 + r_ * 1.45 * math.sin(a), -D - .3, .16, .16) for a in np.linspace(math.pi * .95, math.pi * 2.05, 22)], 6, 1, ref=(0, 0, 1)), metal(0x9fb4b0, .6))
    m.bone('muzzle', 'body', (0, 16, -3)); 
    for r_, w in ((3.6, .08), (3.0, .05)): m.add('muzzle', ring(r_, w, 40, 4).mv(0, 16, -3), glow(0xb060ff, base=0x4a2080))
    for i in range(10): a = i * .628; m.add('muzzle', box((3.3 * math.cos(a), 16 + 3.3 * math.sin(a), -3), (.45, .12, .06), .02).rot(0, 0, math.degrees(a) + 90 * (i % 2), about=(3.3 * math.cos(a), 16 + 3.3 * math.sin(a), -3)), glow(0xc080ff, base=0x5a28a0))
    return m

def emilhead(m, bone, c, R, eyes=0xffffff, glowc=None, n=30, dirt=1.0, sz=1.0):
    """Emil: chalky sphere, ring eyes, nostrils, huge toothy grin (painted on the front, eyes and teeth modelled)."""
    c = np.array(c, float); B = rgb(0xb4b8a0)
    def f(q):
        X, Y, Z = ((q.P - c) / R).T; r = np.tile(B, (len(X), 1)) * (.86 + .26 * q.n(3.2 / R, 5))[:, None]; r = mix(r, rgb(0x6a6e50), dirt * .6 * sst(.5, .75, fbm(q.P * 1.4 / R + 9, 3, 4))); fr = Z < -.05
        d = np.hypot(np.abs(X) - .40, Y + .16); r = mix(r, rgb(0x14130f), fr * sst(.21, .185, d) * sst(.13, .15, d)); r = mix(r, rgb(0x5e6248), .5 * fr * sst(.29, .2, d)); g = np.zeros(len(X))
        for s in (-1, 1): r = mix(r, rgb(0x14130f), fr * sst(.034, .024, np.hypot(X - s * .06, (Y - .10) * .8)))
        # grin: wide smile band with two rows of teeth
        yc = .47 - .42 * X * X; hh = .155 * np.sqrt(np.clip(1 - (X / .72) ** 2, 0, 1)); m_ = fr * (np.abs(Y - yc) < hh) * (np.abs(X) < .72); r = mix(r, rgb(0x17120c), fr * sst(.02, .0, np.abs(Y - yc) - hh - .012) * (np.abs(X) < .74)); u = X * 11; t = np.abs((u % 1) - .5); row = np.sign(Y - yc); v = np.abs(Y - yc) / np.maximum(hh, 1e-3)
        tooth = m_ * sst(.47, .36, t) * sst(.03, .10, v) * sst(1.0, .86, v + .12 * (t * 2) ** 2); r = mix(r, rgb(0xd6cfae) * (1.1 - .35 * v)[:, None], tooth); r = mix(r, rgb(0x14130f), fr * line(Y - yc + .02, .022) * (np.abs(X) > .70) * (np.abs(X) < .86))
        return r
    f.ao = .6; m.add(bone, ball(tuple(c), (R, R, R), n, max(8, n // 2)), f)
    for s in (-1, 1):
        x, y = s * .40 * R, -.16 * R; z = -math.sqrt(max(0, R * R - x * x - y * y)); p = c + (x, y, z * .985); nrm = np.array((x, y, z)) / R; rx = math.degrees(math.asin(nrm[1])) ; ry = math.degrees(math.atan2(-nrm[0], -nrm[2]))
        g = ball((0, 0, 0), (.135 * R, .135 * R, .05 * R), 12, 6).rot(-rx if False else rx, ry, 0).mv(*p); m.add(bone, g, glow(glowc, base=glowc) if glowc else deco(flat(0xb0b4a4), lambda q, r: mix(r, (1, 1, .95), .35)))

def emil():
    m = Model('ally_emil', 1024); m.bone('body', None, (0, 14, 0)); m.bone('torso', 'body', (0, 14, 0)); m.bone('head', 'torso', (0, 15.5, 0)); emilhead(m, 'head', (0, 9.8, .8), 6.0)
    m.bone('cart', None, (0, 20, 0)); m.bone('wheels', 'cart', (0, 22, -5.4)); m.bone('wheelsB', 'cart', (0, 22, 5.2)); rd = paintm(0x9a3a2a, .5, 0x4a2418, rivet=1.4, chips=.5); cr = paintm(0xcfc4a4, .4, 0x7a5a3a, chips=.45); dk = metal(0x3a3634, .6); wd = leather(0x7a5636, .3, .6); br = metal(0xb08a4a, .5)
    A = lambda g, mt: m.add('cart', g, mt)
    A(box((0, 19.0, .6), (8.6, 2.2, 15.5), .4), rd); A(box((0, 21.4, 0), (4.0, .6, 14), .2), dk); [A(cyl((0, 22, z_), .35, 9.6, 8, .06, 'x'), dk) for z_ in (-5.4, 5.2)]; [A(box((x_, 20.8, z_), (.6, 2.0, 1.2), .12), dk) for x_ in (-3, 3) for z_ in (-5.4, 5.2)]; A(box((0, 17.2, -5.2), (9.0, 2.6, 4.2), .7), rd); A(box((0, 17.0, -7.4), (6.4, 1.8, .5), .15), deco(dk, lambda c, r: mix(r, rgb(0xb8b0a0), line(((c.u * 1.4) % 1) - .5, .2)))); A(box((0, 19.4, -7.7), (10.2, .7, .7), .2), dk)
    for q in (1, -1): A(cyl((q * 3.9, 17.0, -7.4), .95, .8, 14, .15, 'z'), br); A(ball((q * 3.9, 17.0, -7.8), (.75, .75, .25), 12, 5), glow(0xffe8a0, base=0xe8d8a0)); A(loft([(q * 4.4, 20.4, -7.6, .9, .2), (q * 4.6, 18.7, -6.6, .95, .25), (q * 4.6, 18.4, -4.8, .95, .25), (q * 4.5, 19.8, -3.2, .9, .2)], 8, 2, (.1, .1), ref=(1, 0, 0), e=3), rd)
    for q in (1, -1): A(cyl((q * 4.9, 9.8, 7.0), .28, 17, 8, .06), wd); A(cyl((q * 4.9, 10.4, -5.6), .24, 15.8, 8, .06), wd); A(box((q * 4.55, 15.6, 3.0), (.5, 4.4, 9.4), .12), deco(wd, seams((), (1.4, 2.9), a=.8)))
    A(box((0, 15.6, 7.4), (9.2, 4.6, .5), .12), deco(wd, seams((), (1.4, 2.9), a=.8)))
    aw = lambda c: mix(cloth(0xc23a2a, .2)(c), cloth(0xeae0c8, .2)(c), ((c.P[:, 0] + 20) % 2.4 > 1.2)); aw.ao = .55
    A(loft([(0, 5.8, 8.2, 5.4, .12), (0, 3.6, 7.0, 5.6, .14), (0, 2.6, 2.0, 5.7, .15), (0, 3.4, -3.4, 5.6, .14), (0, 4.6, -4.8, 5.4, .12)], 10, 3, ref=(0, 1, 0), e=6) if False else sum((box((-4.8 + 1.2 * i, 5.2, 1.6), (1.2, .22, 14.6), .06).rot(-6, 0, 0, about=(0, 5.2, 1.6)).mv(0, -3.6, -.6) for i in range(9)), 0) + sum((box((-4.8 + 1.2 * i, 3.4, -6.2), (1.2, 1.3, .2), .06) for i in range(9)), 0), aw)
    A(box((0, -.6, -5.4), (7.6, 2.2, .3), .1), deco(wd, lambda c, r: mix(r, rgb(0xf0e6c8), (c.N[:, 2] < -.5) * np.clip(sum(line(np.hypot(c.P[:, 0] - x, (c.P[:, 1] + .6)) - .45, .1) for x in (-2.2, -.7, .8, 2.3)), 0, 1))))
    for q in (1, -1): A(cyl((q * 4.9, 5.6, -6.2), .55, 1.3, 10, .2), glow(0xffb050, base=0xd8702a)); A(cyl((q * 4.9, 4.7, -6.2), .4, .25, 8, .05), dk)
    for x, y, z, s_, mt in ((-3.0, 17.0, 6.0, 2.0, wd), (2.8, 16.8, 5.8, 2.4, cr)): A(box((x, y, z), (s_, s_ * .8, s_ * .8), .15), mt)
    A(cyl((0, 16.4, -5.4), .2, 2.0, 8, .04).rot(-30, 0, 0, about=(0, 16.4, -5.4)), dk); A(loft([(1.3 * math.cos(a), 15.4 + 1.3 * math.sin(a) * .6, -5.3 + .8 * math.sin(a), .16, .16) for a in np.linspace(0, 6.283, 19)], 6, 1), dk)
    whl = lambda x, z, r=2.0: (cyl((x, 22, z), r, 1.3, 20, .4, 'x'), cyl((x, 22, z), r * .55, 1.45, 14, .1, 'x')); tr = deco(leather(0x24211f, .3, .5), lambda c, r: mix(r, (0, 0, 0), .5 * line(((c.u * 1.2) % 1) - .5, .16)))
    for x in (-4.6, 4.6): a, b_ = whl(x, -5.4); m.add('wheels', a, tr); m.add('wheels', b_, br); a, b_ = whl(x, 5.2); m.add('wheelsB', a, tr); m.add('wheelsB', b_, br)
    m.bone('ring', None, (0, 8, 0))
    for k in range(6): a = k * math.pi / 3; emilhead(m, 'ring', (math.cos(a) * 13, 8 + (k % 2) * 3, math.sin(a) * 13), 2.6, n=14) if False else None; h = Model('t'); h.bone('ring'); emilhead(h, 'ring', (0, 0, 0), 2.6, n=16); [m.add('ring', g.rot(0, -math.degrees(a) - 90, 0).mv(math.cos(a) * 13, 8 + (k % 2) * 3, math.sin(a) * 13), _shift(mt, a, k)) for _, g, mt in h.parts]
    return m
def _shift(mt, a, k):
    R = rotm(0, math.radians(-math.degrees(a) - 90), 0); t = np.array((math.cos(a) * 13, 8 + (k % 2) * 3, math.sin(a) * 13))
    def f(c): P, N = c.P, c.N; c.P = (P - t) @ R; c.N = N @ R; r = mt(c); c.P, c.N = P, N; return r
    f.ao = getattr(mt, 'ao', .42); return f

def emil_hacked():
    """Experimental Weapon No. 7: a giant grinning skull-sphere on a long skeletal body."""
    m = Model('ally_emil_hacked', 1024); bn = metal(0x77725f, .5, .1, .5, .35, edgec=0xc8c2a8); dk = deco(metal(0x35322c, .6, edgec=0x8a8470), lambda c, r: mix(r, rgb(0x5a5a3a), .4 * sst(.55, .7, c.n(.6)))); gl = glow(0xff3020)
    m.bone('body', None, (0, 6, 0)); m.bone('torso', 'body', (0, 6, 0)); m.bone('chest', 'torso', (0, 0, 0)); m.bone('head', 'chest', (0, -10, 0)); emilhead(m, 'head', (0, -17.4, -.6), 8.2, glowc=0xff3828, n=34, dirt=1.4)
    for i in range(7): y = -9 + 2.0 * i; m.add('chest' if y < 1 else 'torso', lathe([(0, y - .9), (1.1, y - .8), (1.5, y), (1.1, y + .8), (0, y + .9)], 10).mv(0, 0, 1.0), dk); m.add('chest' if y < 1 else 'torso', lock([(0, y, 1.8), (0, y + .3, 3.2), (0, y + 1.0, 3.8)], .5, .4, 5, 1), bn)
    for i in range(5):
        y = -8.0 + 1.75 * i; w = (5.4, 6.0, 5.9, 5.2, 4.2)[i]
        for q in (1, -1): m.add('chest', tube([(0, y, 1.6), (q * w * .75, y - .2, 1.9), (q * w, y + .9, -.6), (q * w * .72, y + 1.9, -3.2), (q * .7, y + 2.0, -3.8)], [.5, .62, .6, .5, .4], 7, 4), bn)
    m.add('chest', lock([(0, -7.6, -3.8), (0, -3, -4.4), (0, 1.6, -3.6)], .9, .4, 6, 2, prof=lambda s: .7 + .3 * np.sin(s * 9)), bn); m.add('chest', ball((0, -3.2, -.8), (2.0, 2.4, 1.8), 14, 9), deco(flat(0x5a120c), lambda c, r: (mix(r, (1, .3, .15), q := line(fbm(c.P * .9, 3, 2) - .5, .05)), q[:, None] * rgb(0xff4020))))
    m.pair_ = lambda b_, g, mt: (m.add(b_, g, mt), m.add(b_, g.mir(), mt)); m.pair_('chest', tube([(-.6, -9.4, 0), (-4, -10.2, .6), (-8.0, -9.0, .2)], [.6, .7, .9], 8, 3), bn); m.pair_('chest', plate([(-2, -8.6), (-6.4, -8.0), (-5.0, -2.8), (-3.4, -3.4)], .5, .15).mv(0, 0, 2.6), bn)
    pv = lath = lathe([(0, 4.8), (2.6, 5.0), (3.8, 6.2), (3.0, 7.6), (1.4, 8.0), (0, 8.0)], 16).scl(1, 1, .7); m.add('torso', pv, bn)
    for sd, q in (('right', -1), ('left', 1)):
        S = lambda g: g if q < 0 else g.mir(); m.bone(sd + 'Arm', 'chest', (q * 8, -9, 0)); m.bone(sd + 'Forearm', sd + 'Arm', (q * 9.6, 1.6, 0)); m.bone(sd + 'Leg', 'body', (q * 3, 7, 0)); m.bone(sd + 'Shin', sd + 'Leg', (q * 3.4, 15, 0)); m.bone(sd + 'Foot', sd + 'Shin', (q * 3.4, 22.4, 0))
        m.add(sd + 'Arm', S(ball((-8.2, -9, 0), (2.0, 2.0, 2.0), 14, 9)), dk); m.add(sd + 'Arm', S(loft([(-8.4, -8, 0, .9, .9), (-8.8, -4, 0, .75, .75), (-9.5, .6, 0, .95, .95)], 9, 3, (.3, .3))), bn); m.add(sd + 'Arm', S(tube([(-8.0, -7.6, 1), (-8.4, -3, 1.4), (-9.2, 1, 1)], .3, 6, 3)), dk)
        m.add(sd + 'Forearm', S(ball((-9.6, 1.6, 0), 1.3, 12, 8)), dk); 
        for z in (-.6, .6): m.add(sd + 'Forearm', S(loft([(-9.6, 2, z, .5, .5), (-9.7, 7, z * 1.5, .5, .5), (-9.8, 11.4, z, .55, .55)], 8, 3, (.2, .2))), bn)
        m.add(sd + 'Forearm', S(box((-9.8, 12.6, 0), (1.5, 2.2, 3.4), .5)), dk)
        for z in (-1.3, -.45, .45, 1.3): m.add(sd + 'Forearm', S(tube([(-10.0, 13.4, z), (-10.6, 15.6, z * 1.3), (-10.0, 17.4, z * 1.25), (-9.0, 18.6, z * 1.1)], [.42, .4, .32, .08], 6, 3)), bn)
        m.add(sd + 'Forearm', S(tube([(-9.2, 12.4, -1.6), (-8.4, 14, -2.6), (-8.2, 15.6, -2.4)], [.42, .38, .08], 6, 3)), bn)
        m.add(sd + 'Leg', S(ball((-3, 7, 0), 1.5, 12, 8)), dk); m.add(sd + 'Leg', S(loft([(-3, 7.6, 0, .9, .9), (-3.2, 11, 0, .7, .7), (-3.4, 14.6, 0, 1.0, 1.0)], 9, 3, (.3, .3))), bn); m.add(sd + 'Shin', S(ball((-3.4, 15, 0), 1.25, 12, 8)), dk); m.add(sd + 'Shin', S(loft([(-3.4, 15.4, 0, .9, .9), (-3.4, 18.4, 0, .6, .6), (-3.4, 22.4, 0, .7, .7)], 9, 3, (.2, .2))), bn); m.add(sd + 'Foot', S(ball((-3.4, 22.6, 0), (1.0, .8, 1.0), 10, 6)), dk)
        for x in (-4.6, -3.4, -2.2): m.add(sd + 'Foot', S(tube([(-3.4, 22.8, 0), ((x + -3.4) / 2, 23.0, -1.8), (x, 23.7, -3.6)], [.5, .42, .1], 6, 3)), bn)
    m.bone('weapon', 'rightForearm', (-9.8, 13, 0)); m.bone('pod', 'body'); return m
if __name__ == '__main__':
    todo = sys.argv[1:] or 'pascal podu book emil emil_hacked'.split()
    for k in todo: build(globals()[k], variants=(('ally_pod_153', dict(stone=0x2c312c, lamp=0x9a1f1c, dark=0x1c1c1c)),) if k == 'podu' else ())
