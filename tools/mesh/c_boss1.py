"""Humanoid bosses: Adam, Eve, Red Girls."""
from c_ally2 import *

def adam():
    m = Human('boss_adam', Body(male=True, broad=.94)); b = m.b; SKC = 0xe8d4c8; sk = skin(SKC); wh = cloth(0xf4f0ea, .5, .3, ff=(1.3, .2)); bk = cloth(0x25232a, .55, .5, ff=(1.6, .14)); lth = leather(0x19181c, .8, .12); gd = 0xc2a052; br = metal(gd, .4)
    m.head(face(SKC, eye=0x9a2a28, brow=0x9c98a0, lip=0xb08078, lash=0x2a2228, mood=1.2), SKC); hm = hair(0xcfcad0, 0x86808c, 0xffffff)
    hairdo(m, hm, ((-54, 5.4, .55, .3, -34), (-38, 3.2, .5, .3, -30), (18, 1.2, .5, .5, -6), (34, 2.6, .55, .5, -6), (50, 5.2, .6, .4, -8)), ((70, 7.6, .7, .3), (90, 9.4, .85, .5)), ((112, 11.5, 1.05, .8), (138, 12.6, 1.15, .9), (164, 13.2, 1.2, .9), (190, 13.2, 1.2, .9), (216, 12.6, 1.15, .9), (244, 11.5, 1.05, .8)), wavy=.22, flare=.04)
    m.torso(wh, lower=bk); m.arm(wh, sk, lth); m.leg(bk, bk, lth); pl = lambda c, r: mix(mix(r, rgb(0xc8c2ba), .7 * line(np.abs(c.P[:, 0]) - .42, .06) * (c.N[:, 2] < 0)), rgb(0x4a4640), (c.N[:, 2] < 0) * sst(.13, .08, np.hypot(c.P[:, 0], ((c.P[:, 1] + 10) % 1.5) - .75)))
    m.shell('chest', [(-1.2, .04), (-.2, .12), (1.2, .2), (2.8, .22), (4.4, .22)], deco(wh, pl), 22, wave=lambda a, v: 1 + .02 * np.sin(np.radians(a) * 7 + v * 5)); m.shell('torso', [(3.7, .2), (5, .18), (6.0, .1)], deco(wh, pl), 20)
    m.sleeves(wh, 1.25, 1.12, end=5.6); m.sl('Forearm', [(4.7, .92), (4.7, 1.06), (5.7, 1.04), (5.7, .88)], wh, 13, 1, wave=lambda a, v: 1 + .04 * np.sin(np.radians(a) * 5)); m.sl('Forearm', [(7.0, .56), (7.0, .72), (7.4, .72), (7.4, .6)], br, 12, 1); m.sl('Forearm', [(6.7, .6), (6.6, .7), (8.2, .62), (8.6, .5)], deco(lth, seams((.5,), (.5,), (.6, .5, .3), .6)), 12, 1)
    for q in (1, -1): m.add('chest', plate([(0, -1.5), (q * 1.5, -2.5), (q * 1.9, -1.5), (q * .7, -.3)], .14, .05).mv(0, 0, -1.35).rot(-14, q * -16, 0, about=(0, -1.5, -1.2)), wh)
    m.collar(wh, [(-1.4, 1.55, 1.3, 1.35), (-2.7, 1.25, 1.2, 1.25)], (32, 328), lining=wh)
    tie = lth; m.add('chest', loft([(-1.5, -1.2, -1.45, .06, .36), (-.7, -1.1, -1.75, .12, .3), (0, -1.05, -1.75, .18, .18), (.7, -1.1, -1.75, .12, .3), (1.5, -1.2, -1.45, .06, .36)], 7, 2, ref=(0, 1, 0)), tie)
    for i, q in enumerate((1, -1)): m.bone(f'tie{i}', 'chest', (q * .1, -1, -1.8), dyn=(.16, .78, .7, .5, 0, 0)); m.add(f'tie{i}', loft([(q * .1, -1, -1.85, .14, .05), (q * .45, 1.2, -2.05, .32, .05), (q * .5, 3.2 + i * .6, -2.0, .26, .04)], 6, 3), tie)
    m.trousers(bk, 1.08, 20.5, .95); gs = lambda c, r: mix(r, rgb(gd), .85 * line(np.abs(c.P[:, 0]) - 1.35 - .62, .06) * (c.N[:, 2] < .2) if False else 0 * c.u); m.belt('torso', 6.3, .9, .22, deco(lth, hem(gd, .14, .9), band(0, .14, gd)), br); m.belt('torso', 7.3, .5, .28, deco(lth, band(.38, .62, gd, fr=True)), None, 7)
    for q in (1, -1): m.add('torso', tube([(q * 2.5, 6.8, -.8), (q * 2.95, 8.0, -.6), (q * 2.7, 9.2, .2), (q * 2.3, 8.6, 1.4)], .1, 5, 3), br)
    m.boots(lth, 18.4, 1.1, .5, straps=(20.2,)); m.add('chest', ball((1.9, .9, -1.82), (.2, .2, .08), 8, 4), br)
    m.bone('sword', 'rightForearm', (-b.shx, b.wri + .95, 0), (-90, 0, 0), solo=True, dyn=TR((0, 3, 0), (0, 17, 0))); put(m, 'sword', [(blade([(-1.2, -.8, .9, .22), (-6, -.9, 1.0, .24), (-12, -.75, .9, .2), (-16, -.3, .8, .12), (-18, .5, .6, .02)], 1.4), deco(metal(0xb8a468, .6, .08, .1, .8), lambda c, r: (mix(r, (1, .9, .5), q := .9 * line(np.abs(((c.u * .55) % 1) - .5) - np.abs(c.v / c.h - .5), .06)), q[:, None] * rgb(0xffd870)))), (box((0, 0, -.8), (.6, 3.0, .6), .16), br), (cyl((0, 0, .9), .24, 3.4, 8, .06, 'z'), lth), (ball((0, 0, 2.7), .36, 8, 6), br)], (90, 0, 0)); return m

def eve(rage=False):
    m = Human('boss_eve', Body(male=True, broad=1.12)); b = m.b; SKC = 0xdcb8a4; bk = cloth(0x24232a, .4, .5); lth = leather(0x1b1a1e, .7, .2); br = metal(0xc2a052, .4)
    def tattoo(c, r, k=1.0):
        P = c.P; q = np.abs(np.sin(P[:, 1] * 2.1 + 1.6 * np.sin(np.arctan2(P[:, 0], P[:, 2]) * 2 + P[:, 1])) - .1); z = np.floor(P[:, 1] * .9); m1 = sst(.42, .3, np.abs(((P[:, 1] * .9) % 1) - .5) + .3 * np.sin(np.arctan2(P[:, 2], np.abs(P[:, 0]) - 3.3) * 3 + z)); m2 = line(q - .4, .16); return np.clip(np.maximum(m1, m2), 0, 1) * k
    ink = rgb(0x1a1216); mu = muscle(SKC, 1.0); s0 = skin(SKC)
    armL = deco(s0, lambda c, r: mix(r, ink, tattoo(c, r) * sst(1.2, 1.6, c.P[:, 1]))) if not rage else deco(s0, lambda c, r: (mix(r, ink, t := np.maximum(tattoo(c, r), .85 * sst(.3, .5, c.n(.5)))), (line(c.n(.9, 8) - .5, .03) * t)[:, None] * rgb(0xff3a20)))
    if rage: spread = lambda c, r: (mix(r, ink, t := np.clip(tattoo(c, r) * sst(-3.5, 1.5, c.P[:, 0] + 2 * (c.n(.5, 6) - .5)) + sst(1.6, 2.8, c.P[:, 0] + 2.4 * (c.n(.6, 3) - .5)), 0, 1)), (line(c.n(.8, 8) - .5, .025) * t)[:, None] * rgb(0xff3a20)); mu = deco(mu, spread); s1 = deco(s0, spread)
    else: s1 = s0
    m.head(face(SKC, eye=0xff3a20 if rage else 0x9a2a28, brow=0x9c98a0, lip=0xb0746a, mood=1.5, extra=(lambda c, r: ((lambda o: (o[0], np.maximum(o[1], (r * ((np.hypot(np.abs(c.P[:, 0]) - .84, c.P[:, 1] + 5.2) < .3) & (c.N[:, 2] < 0))[:, None]))))(spread(c, r)))) if rage else None), SKC, jaw=1.05); hm = hair(0xc4c0c8, 0x7a7684, 0xffffff); m.add('head', cap(1.06, -4.6), hm); rr = np.random.default_rng(8)
    for az, L, el0 in [(a, .5 + 1.0 * rr.random(), 58) for a in range(-60, 70, 17)] + [(a, .8 + 1.2 * rr.random(), 60) for a in range(78, 290, 21)]: m.add('head', strand(az, L, .62, el0, 24 if abs(az) < 62 else 6, .16, .7 + .8 * rr.random(), 1.1, az0=az * .7, t=.26, side=.25 * (rr.random() - .5)), hm)
    for az in (-30, 10, 50, 140, 200, 250): a = math.radians(az); p = scalp(az, 62, 1.02); m.add('head', lock([p, p + np.array((math.sin(a) * 1.0, -.25, -math.cos(a) * 1.0)), p + np.array((math.sin(a) * 2.0, .35, -math.cos(a) * 2.0))], .55, .3, 5, 2), hm)
    m.torso(mu, lower=bk); m.arm({'right': s1, 'left': armL}, {'right': s1, 'left': armL}, lth, 1.08); m.leg(bk, bk, lth)
    m.sl('Arm', [(-.75, .5), (-.5, .95, 1.05), (.6, 1.14, 1.2), (1.6, 1.02, 1.08), (2.6, .84)], {'right': s1, 'left': armL if rage else s0}, 13, 2, (.3, .1))
    m.sl('Forearm', [(6.1, .72), (6.1, .9), (7.4, .8), (7.9, .72)], deco(lth, seams((), (.5, 1.0))), 12, 1); m.sl('Forearm', [(6.7, .84), (6.7, .94), (7.1, .92), (7.1, .8)], br, 12, 1)
    # layered scale trousers
    sc = deco(bk, lambda c, r: mix(mix(r, (0, 0, 0), .75 * line(((c.v * .95 + .5 * np.abs(((c.u * .9) % 1) - .5) * 1.6) % 1) - .5, .1)), rgb(0x6a6670), .5 * line(((c.v * .95 + .5 * np.abs(((c.u * .9) % 1) - .5) * 1.6) % 1) - .36, .07))); m.trousers(sc, 1.3, 20.6, 1.12, wave=lambda a, v: 1 + .02 * np.cos(np.radians(a) * 8))
    for y in np.arange(9.6, 14.6, 1.05):
        t = np.interp(y, (8, 12, 15.4), (1.9, 1.5, 1.16)); m.lg('Leg', [(y - .5, t * .96), (y + .45, t * 1.09), (y + .5, t * .9)], bk, 12, 1)
    for y in np.arange(16.6, 20.0, .95): m.lg('Shin', [(y - .45, 1.08), (y + .42, 1.28), (y + .47, 1.0)], bk, 12, 1)
    m.belt('torso', 6.7, .9, .24, lth, br); m.belt('torso', 7.6, .5, .34, deco(lth, rivets(.7, .25, .12)), None, -8); m.boots(lth, 19.2, 1.2, 0, straps=(20.4, 21.4))
    for sd, q in (('right', -1), ('left', 1)):
        m.bone(sd + 'Fist', sd + 'Forearm', (q * b.shx, b.wri + .4, 0), dyn=TR((0, -.6, 0), (0, 1.6, 0))); S = lambda g: g if q < 0 else g.mir(); x = -b.shx; dk = metal(0x2c2a30, .7, edgec=0x9a969e)
        m.add(sd + 'Fist', S(box((x, 9.6, 0), (1.5, 1.7, 1.9), .4)), lth); m.add(sd + 'Fist', S(box((x - .5, 9.4, 0), (.8, 1.7, 1.8), .25)), dk)
        for z in (-.6, 0, .6): m.add(sd + 'Fist', S(ball((x - .1, 10.5, z), (.4, .32, .3), 7, 5)), dk)
        if rage or True: m.add(sd + 'Fist', S(ball((x - .95, 9.3, 0), (.14, .45, .45), 9, 5)), glow(0xff4020, base=0x7a1a10))
    m.bone('rods', 'body', (0, .5, 0), solo=True); pipe = deco(paintm(0x6a625a, .8, 0x5a3420), band(.1, .16, 0x2a2624, fr=True), band(.84, .9, 0x2a2624, fr=True))
    for i in range(6): a = i * math.pi / 3; g = cyl((0, .5, 0), .55, 11, 9, .15); m.add('rods', g.rot(18, 0, 0, about=(0, .5, 0)).mv(0, 0, -11).rot(0, 60 * i, 0), pipe)
    return m

def remap(dst, src, names, off=(0, 0, 0), sfx='', k=1.0, keep=()):
    """Copy a finished Human into dst with renamed/merged bones. names = {src bone: dst bone}; physics bones are carried over with a suffix."""
    a, off = np.array((0, 24., 0)), np.array(off, float); T = lambda V: (V - a) * k + a + off
    for n, b in src.B.items():
        if n not in names and b['dyn']: par = b['parent']; nn = n + sfx; dst.B[nn] = dict(b, parent=names.get(par, (par or '') + sfx), pivot=T(b['pivot'])); names = {**names, n: nn}
        elif n not in names: names = {**names, n: names[b['parent']]}
    for b, g, mt in src.parts:
        u = getattr(g, 'up', 0); g = g.copy(); g.V = T(g.V); g.up = u
        def f(c, mt=mt): P = c.P; c.P = (P - off - a) / k + a; r = mt(c); c.P = P; return r
        f.ao = getattr(mt, 'ao', .42); dst.parts.append((names[b], g, f))
def redgirl(net=False):
    m = Human('g', Body(child=True)); b = m.b; SKC = 0xf2d6cc; sk = skin(SKC); rd = cloth(0xa8202a, .5, .5, ff=(1.4, .12), tint=0xf08a80); bk = cloth(0x1a171b, .45, .5); lc = 0xc84a4a
    m.head(face(SKC, eye=0xc02020, brow=0x2a1c1e, lash=0x120c0e, lip=0xb03a3a, mood=.6, eh=.4, ew=.55), SKC); hm = hair(0x1d1719, 0x080607, 0x8a5a5a)
    hairdo(m, hm, ((-46, 2.4, .6, .05, -20), (-28, 1.5, .55, .05, -12), (-9, 1.35, .55, .05, -2), (9, 1.35, .55, .05, 6), (28, 1.5, .55, .05, 16), (46, 2.4, .6, .05, 26)), ((66, 7.5, .75, .2), (88, 9.5, .9, .3)), ((112, 12, 1.1, .4), (140, 13, 1.2, .5), (168, 13.5, 1.25, .5), (194, 13.5, 1.25, .5), (222, 13, 1.2, .5), (250, 12, 1.1, .4)), flare=.03)
    m.add('head', loft([(2.2 * math.sin(a), -5.7 - 2.72 * math.cos(a), -.35 - .4 * math.cos(a), .16, .55) for a in np.linspace(-1.4, 1.4, 17)], 8, 1, (.1, .1)), cloth(0xb01c26, .2, .6)); m.add('head', loft([(1.75 + d, -7.3 + e, -1.0, w, .2) for d, e, w in ((-1.0, -.5, .1), (-.4, -.2, .4), (0, 0, .2), (.5, .3, .4), (1.1, .5, .1))], 7, 2, ref=(0, 0, 1)), cloth(0xb01c26, .2, .6))
    m.torso(rd, lower=rd); m.arm(bk, bk, sk); m.leg(bk, bk, leather(0x9a1a22, .8, .1), .3); m.shell('chest', [(-1.0, .05), (0, .1), (2, .1), (4.4, .1)], deco(rd, filigree(0x1a171b, -.5, 2.5, .7, 1.8, .12), buttons((0,), (1.2, 2.4, 3.6), .16, 0x1a171b)), 18); m.collar(bk, [(-.8, 1.5, 1.2, 1.25), (-1.8, 1.05, 1.0, 1.05)]); m.add('chest', loft([(-.9, -1.0, -1.35, .08, .34), (0, -1.0, -1.5, .16, .16), (.9, -1.0, -1.35, .08, .34)], 7, 2, ref=(0, 1, 0)), bk)
    x = -b.shx; m.pair('Arm', loft([(x + .5, -1.2, 0, .5, .6), (x, -.8, 0, 1.15, 1.25), (x - .15, .3, 0, 1.3, 1.4), (x, 1.5, 0, .8, .85)], 14, 2, (.2, .1), wave=lambda a, v: 1 + .07 * np.cos(np.radians(a) * 7)), bk); m.sl('Forearm', [(6.0, .6), (7.2, .95), (8.2, 1.2)], bk, 14, 2, wave=lambda a, v: 1 + .1 * v * np.cos(np.radians(a) * 8)); lh = deco(cloth(0x1a171b, .3), lambda c, r: mix(r, rgb(0x5a3a40), .5 * line(np.hypot(((c.u * 1.6) % 1) - .5, ((c.v * 1.6) % 1) - .5) - .3, .1)))
    S = [(0, 4.2, .05, 2.05, 1.45, 1.5), (0, 6.6, .05, 3.0, 2.2, 2.4), (0, 9.6, .1, 4.1, 3.3, 3.6), (0, 11.8, .15, 4.9, 4.1, 4.4)]; wv = lambda a, v: 1 + .07 * v * np.cos(np.radians(a) * 12); add_panels(m, 'torso', S, tuple((i * 72 - 36, i * 72 + 36) for i in range(5)), deco(rd, hem(0x1a171b, .2, .9, .5)), bk, wave=wv, n=8); U = [(0, 9.0, .1, 3.7, 2.9, 3.2), (0, 11.4, .15, 4.6, 3.8, 4.1), (0, 13.0, .2, 5.2, 4.4, 4.7)]
    for i in range(5): o, inn = panel(U, i * 72 - 40, i * 72 + 40, 8, wave=wv); m.add(f'sk{i}', o, lh); m.add(f'sk{i}', inn, bk)
    bw = cloth(0x1a171b, .4); m.add('torso', loft([(-2.0, 4.2, 1.8, .1, .8), (-.8, 4.6, 1.9, .2, .5), (0, 4.6, 1.9, .3, .3), (.8, 4.6, 1.9, .2, .5), (2.0, 4.2, 1.8, .1, .8)], 8, 2, ref=(0, 1, 0)), bw); m.boots(leather(0x9a1a22, .8, .1), 19.4, 1.12)
    m = headbig(m, 1.2)
    if net:
        def nt(mt):
            def f(c):
                r = mt(c); r = r[0] if isinstance(r, tuple) else r; q = c.P * 1.5; k = np.floor(q); h = np.modf(np.abs(np.sin(k @ np.array((12.9898, 78.233, 37.719))) * 43758.5))[0]; g = np.maximum(line(np.modf(np.abs(c.P[:, 1]) * 1.4)[0] - .5, .08) * .5, line(np.where(h < .5, q[:, 1] - k[:, 1], q[:, 0] - k[:, 0]) - .5, .1) * (h > .45)); L = r.mean(1); base = np.c_[.10 + .55 * L, .02 + .04 * L, .03 + .05 * L]; return mix(base, rgb(0xff3828), g * .9), np.clip(g[:, None] * rgb(0xff3828) + base * .5 * sst(.3, .8, L)[:, None], 0, 1)
            f.ao = .6; return f
        m.parts = [(b_, g, nt(mt)) for b_, g, mt in m.parts]
    return m
def redgirls(net=False):
    m = Model('boss_red_girls', 1024); gl = glow(0xff3828, base=0x901c14)
    for s, x in (('A', -6), ('B', 6)):
        with res(.72): g = redgirl(net)
        m.bone('girl' + s, None, (x, 24 - 15.8 * .74, 0)); 
        for n, p in (('head', 'girl'), ('armR', 'girl'), ('armL', 'girl')): q = g.B[dict(head='head', armR='rightArm', armL='leftArm')[n]]['pivot']; m.bone(n + s, p + s, tuple((q - (0, 24, 0)) * .74 + (x, 24, 0)))
        remap(m, g, {'body': 'girl' + s, 'torso': 'girl' + s, 'chest': 'girl' + s, 'head': 'head' + s, 'rightArm': 'armR' + s, 'leftArm': 'armL' + s, 'rightForearm': 'armR' + s, 'leftForearm': 'armL' + s, **{k: 'girl' + s for k in ('rightLeg', 'leftLeg', 'rightShin', 'leftShin', 'rightFoot', 'leftFoot')}}, (x, 0, 0), s, .74)
        m.bone('halo' + s, 'head' + s, (x, -1.6, 0)); 
        for r_, w in ((3.4, .09), (2.8, .05)): m.add('halo' + s, ring(r_, w, 40, 4).rot(90, 0, 0).mv(x, -1.6, 0), gl)
        for i in range(12): a = i * math.pi / 6; m.add('halo' + s, box((x + 3.1 * math.cos(a), -1.6, 3.1 * math.sin(a)), (.4, .05, .12 + .2 * (i % 2)), .02).rot(0, -30 * i, 0, about=(x + 3.1 * math.cos(a), -1.6, 3.1 * math.sin(a))), gl)
    return m
if __name__ == '__main__':
    todo = sys.argv[1:] or ['adam', 'eve', 'redgirls']
    if 'adam' in todo: build(adam)
    if 'eve' in todo: build(eve, variants=(('boss_eve_rage', dict(rage=True)),))
    if 'redgirls' in todo: build(redgirls, variants=(('boss_red_girls_network', dict(net=True)),))
