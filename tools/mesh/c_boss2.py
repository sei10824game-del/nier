"""Giant machine bosses: Engels, Marx, Hegel, Grun, Simone."""
from mech import *
from kit import _isl
from c_yorha import *

RUST = lambda c=0xa85440, **k: paintm(c, .6, 0x4a2418, chips=.55, grime=.55, stain=.8, **k)
OCH = lambda c=0x9a8258, **k: paintm(c, .5, 0x4a3420, chips=.5, grime=.5, stain=.7, **k)
DKM = lambda c=0x34312e: metal(c, .7, edgec=0x9a948a)

def engels():
    m = Model('boss_engels', 1024); R, O, D = RUST(rivet=1.4), OCH(rivet=1.6), DKM(); G = paintm(0x8a8a78, .4, 0x4a4030, chips=.45, bands=(1.2,), rivet=1.6); lt = lattice(RUST()); A = m.add; hot = glow(0xffa040, base=0xc86a28)
    m.bone('body', None, (0, 6, 0)); m.bone('torso', 'body', (0, 6, 0)); m.bone('head', 'torso', (0, -7, -7.5))
    # stacked oil-rig decks
    for y0, y1, r0, r1, mt in ((5.4, 3.6, 5.2, 6.6, G), (3.6, 1.6, 7.0, 7.2, O), (1.4, -1.2, 5.9, 5.9, O), (-1.4, -2.4, 7.0, 7.0, G), (-2.6, -8.0, 6.1, 6.1, O), (-8.2, -9.2, 7.6, 7.6, R), (-9.4, -12.4, 6.4, 6.4, D), (-12.6, -13.6, 9.0, 9.0, G), (-13.7, -15.4, 7.4, 7.4, O), (-15.5, -16.4, 9.8, 9.8, G)): A('torso', cyl((0, (y0 + y1) / 2, 0), r0, y0 - y1, 24, .25, r2=r1).scl(1, 1, .82), mt)
    hole = [(6.15 * math.sin(a), y, -6.15 * .82 * math.cos(a)) for y in (-4.4, -6.6) for a in np.linspace(-1.3, 1.3, 9)]
    for x, y, z in hole: A('torso', ball((x, y, z), (.42, .42, .42), 7, 5), flat(0x14100e))
    for a in np.linspace(0, 2 * math.pi, 20, endpoint=False): A('torso', bar((9.5 * math.sin(a), -16.4, 7.8 * math.cos(a)), (9.5 * math.sin(a), -18.2, 7.8 * math.cos(a)), .22, b=.04), R)
    A('torso', loft([(9.5 * math.sin(a), -18.2, 7.8 * math.cos(a), .16, .16) for a in np.linspace(0, 2 * math.pi, 25)], 5, 1), R)
    for x, z, h in ((-4.5, 3, 7), (-1.6, 4, 9), (1.6, 4, 9), (4.5, 3, 7)): A('torso', cyl((x, -16.4 - h / 2, z), .75, h, 10, .12), D); A('torso', cyl((x, -16.6 - h, z), .95, .6, 10, .1), R)
    A('torso', box((0, -8.6, -5.8), (17.5, 2.4, 2.2), .3), R)                # red chest beam carrying the sensor head
    for s in (-1, 1): A('torso', bar((s * 8.4, -8.8, -5.2), (s * 11.5, -10.5, -1), 2.0, 1.8), R)
    H = 'head'; A(H, box((0, -7.4, -8.2), (3.4, 3.4, 3.0), .5), G); A(H, box((0, -9.6, -8.0), (4.2, .9, 3.6), .25), R); eye(m, H, (-.85, -7.6, -9.75), .62, 0xff4028); eye(m, H, (.85, -7.6, -9.75), .62, 0xff4028); A(H, box((0, -5.9, -8.6), (2.2, .8, 2.6), .2), D)
    for i in range(4): A(H, bar((-1 + .66 * i, -5.5, -9.5), (-1 + .66 * i, -4.2, -9.4), .3, b=.06), D)
    for i in range(6): a = -1.1 + .44 * i; A('torso', cyl((8.0 * math.sin(a), -11, -6.6 * math.cos(a)), .55, 2.4, 8, .1), D)
    for s in (-1, 1):                                                        # crane booms and shoulder stacks
        bn = 'boomR' if s < 0 else 'boomL'; m.bone(bn, 'torso', (s * 7, -17, 0)); e = (s * 24, -28.5, -1); A(bn, truss((s * 7.4, -17.4, 0), e, 2.6, 1.0), lt); A(bn, box((s * 7.4, -17.0, 0), (3.4, 2.6, 3.4), .4), R); A(bn, rod((s * 9, -23.5, 0), (s * 23.5, -28.8, -1), .1, 5), D); A(bn, rod((s * 7.4, -17.5, 0), (s * 9, -23.5, 0), .3, 6), R); A(bn, rod(e, (e[0], e[1] + 6, e[2]), .09, 5), D); A(bn, box((e[0], e[1] + 6.6, e[2]), (1.2, 1.4, 1.2), .25), D)
    for s, sd in ((-1, 'right'), (1, 'left')):
        S = (lambda g: g) if s < 0 else (lambda g: g.mir()); P = lambda b, g, mt: A(sd + b, S(g), mt); AR = 'Arm'
        m.bone(sd + AR, 'torso', (s * 11.5, -9.5, 0)); W = 'Wheel'; m.bone(sd + W, sd + AR, (s * 14.4, 14.4, -1), dyn=TR((0, -3, 0), (0, 4.6, 0))); L = 'Leg'; m.bone(sd + L, 'body', (s * 4.6, 6, 0)); m.bone(sd + 'Shin', sd + L, (s * 6.4, 14.5, -2.6)); 
        P(AR, box((-13.4, -10.6, 0), (6.6, 4.2, 7.4), .4), R); P(AR, box((-13.6, -13.4, 0), (7.4, .9, 8.4), .2), G)
        for i in range(3):
            for j in range(2): P(AR, box((-11.4 - 2.2 * i, -15.0 - 1.9 * 0, -2.1 + 4.2 * j), (1.9, 2.4, 3.6), .2), deco(DKM(0x3f4240), lambda c, r: mix(r, rgb(0x0c0c0c), (c.N[:, 2] < -.6) * sst(.3, .2, np.hypot(((c.u * .8) % 1) - .5, ((c.v * .8) % 1) - .5)))))
        P(AR, cyl((-14.2, -8.0, 0), 2.4, 5.0, 16, .3, 'x'), D); P(AR, bar((-14.2, -8, 0), (-14.4, 2.2, .4), 3.4, 3.0, .4), R); P(AR, box((-14.4, -3, -1.6), (2.2, 8.0, .8), .15), deco(D, lambda c, r: mix(r, rgb(0xa85440), .7 * line(((c.v * .55 + np.abs(c.u / c.w - .5)) % 1) - .5, .14)))); P(AR, truss((-17.2, -9.6, 1), (-16.4, 5.0, 1), 2.4, 1.4), lt); P(AR, cyl((-14.4, 2.6, .2), 1.9, 4.4, 14, .25, 'x'), O); P(AR, rod((-13.0, -6.4, 2.0), (-13.4, 2.0, 1.9), .5), D)
        P(AR, bar((-14.4, 3, 0), (-14.4, 13.2, -1), 2.6, 2.4, .3), R); P(AR, box((-14.4, 8, -1.8), (1.6, 7.2, .7), .12), D); P(AR, rod((-12.7, 3.4, 1.0), (-12.9, 12.6, 0), .4), D); P(AR, box((-14.4, 14.0, -1), (3.6, 2.6, 2.4), .4), O)
        for z in (-1.35, 1.35): P(AR, bar((-14.4 + z * 1.15, 13.2, -1), (-14.4 + z * 1.15, 17.4, -1), .55, 1.6, .12), D)
        g = gear((-14.4, 17.6, -1), 3.0, 1.9, 14, .9); m.B[sd + W]['pivot'] = np.array((s * 14.4, 17.6, -1.)); P(W, g, deco(DKM(0x2e2c2a), lambda c, r: mix(r, rgb(0xa85440), .6 * line(np.hypot(c.P[:, 1] - 17.6, c.P[:, 2] + 1) - 1.9, .2)))); P(W, cyl((-14.4, 17.6, -1), 1.1, 2.6, 12, .2, 'x'), O)
        # splayed armoured legs: hip, slab thigh, piston shin, claw foot
        P(L, cyl((-4.8, 6.2, 0), 2.3, 4.0, 16, .3, 'x'), D); P(L, bar((-4.8, 5.6, -.6), (-8.0, 14.4, -3.4), 5.0, 4.4, .6, (0, 0, 1)), O); P(L, bar((-5.4, 5.0, -3.0), (-8.8, 14.2, -5.8), 3.6, .9, .3, (0, 0, 1)), R); P(L, bar((-7.4, 5.4, -.8), (-10.6, 13.0, -3.2), .8, 3.4, .25, (0, 0, 1)), RUST(0x9a5a3c)); P(L, bar((-8.2, 12.6, -4.0), (-8.9, 16.2, -4.6), 4.8, 3.4, .5), OCH(0xa88a50)); 
        P('Shin', cyl((-7.6, 14.6, -2.6), 1.8, 4.4, 14, .25, 'x'), D); P('Shin', rod((-7.5, 15, -2.4), (-6.8, 21.2, -.6), 1.05, 12), D); P('Shin', rod((-8.6, 15.4, -3.4), (-7.8, 21.0, -1.6), .45), R); P('Shin', cyl((-6.8, 20.4, -.7), 1.5, 1.2, 12, .2), O); P('Shin', box((-6.8, 22.0, -.6), (4.6, 1.6, 4.4), .4), O)
        for a in (-38, 0, 38, 180): r_ = math.radians(a); d = np.array((math.sin(r_), 0, -math.cos(r_))); p = np.array((-6.8, 22.2, -.6)); P('Shin', bar(p + d * 1.6, p + d * 5.2 + (0, 1.2, 0), 1.7, 1.2, .25, (0, 1, 0)), R); P('Shin', bar(p + d * 4.8 + (0, .3, 0), p + d * 6.2 + (0, 1.7, 0), 1.3, 1.0, .25, (0, 1, 0)), D)
    for s in (-1, 1): A('torso', bar((s * 3, 4.8, 0), (s * 5.4, 6.8, 0), 2.6, 3.4), D); A('torso', pipe([(s * 5.6, 1, 4.4), (s * 7.6, -2, 5.6), (s * 7.0, -7, 6.0), (s * 5.4, -12, 5.2)], .5), D)
    A('torso', box((0, -4.6, 6.2), (7.4, 9.0, 3.0), .4), RUST(0x8a4a38, panel=(.25, .75), bands=(2.2, 6.4)))
    for y in (-7, -4.6, -2.2): A('torso', box((0, y, 7.9), (5.6, .7, .4), .1), hot)
    return m

def marx():
    m = Model('boss_marx', 1024); A = m.add; R, G, D = RUST(rivet=1.4), paintm(0x8c8c84, .35, 0x4a4438, chips=.4, rivet=1.6), DKM(); lt = lattice(RUST()); BR = .3
    m.bone('chassis', None, (0, 24, 0)); C = 'chassis'
    for x in (-9.2, -5.4, 5.4, 9.2): treads(m, C, x, 24, -11.5, 11.5, 3.0, 5.2, wheels=4, seg=22)
    A(C, box((0, 18.0, 0), (15, 2.6, 17), .5), G); A(C, box((0, 16.2, 0), (12, 1.6, 13), .4), G); 
    for x in (-7.3, 7.3): A(C, box((x, 18.4, 0), (6.6, .9, 21), .25), deco(G, lambda c, r: mix(r, rgb(0x2a2826), .5 * line(((c.v * .5) % 1) - .5, .08))))
    m.bone('turret', C, (0, 14, 0)); T = 'turret'; A(T, cyl((0, 14.9, 0), 5.2, 1.6, 24, .2), D); A(T, cyl((0, 13.4, 0), 6.0, 1.6, 24, .3), R); A(T, box((0, 10.2, .8), (12.4, 5.4, 12.6), .6), R); A(T, box((0, 7.2, 1.2), (13.8, .8, 14), .2), G)
    for x in (-7.2, 7.2): A(T, box((x, 11.4, 1), (3.4, 4.0, 8), .4), RUST(0x7a4032, panel=(.25, .75))); A(T, box((x * 1.12, 9.2, 1), (3.4, .4, 10), .1), G); [A(T, bar((x * 1.3, 9.0, z), (x * 1.3, 7.2, z), .18, b=.04), R) for z in (-3.6, -.6, 2.4, 5.4)]; A(T, bar((x * 1.3, 7.2, -3.8), (x * 1.3, 7.2, 5.8), .2, b=.04), R)
    for x in (-3.6, 3.6): A(T, truss((x, 7, 4.6), (x * .8, -12, 3.2), 3.0, 2.0), lt); A(T, bar((x * 1.3, 7, 1.4), (x * .92, -11.6, 1.6), 1.0, 1.4, .2), R)
    A(T, box((0, -12.6, 2.6), (8.6, 2.4, 4.6), .4), R); A(T, box((0, -14.4, 2.6), (6.0, 1.4, 5.6), .3), G); A(T, cyl((0, -11.2, -.6), 1.4, 9.6, 14, .2, 'x'), D); A(T, box((0, -2.4, 3.8), (6, .7, 3.4), .15), G); A(T, box((0, 2.6, 3.9), (6.4, .7, 3.4), .15), G)
    for q in (-1, 1): A(T, rod((q * 2.2, -12, 1), (q * 2.4, 6.6, -3.4), .16, 6), D); A(T, pipe([(q * 5.0, 7, 5.8), (q * 5.6, 0, 6.2), (q * 4.4, -8, 5.2), (q * 3.4, -12, 4.4)], .42), D)
    A(T, box((0, 9.4, 9.4), (4.4, 4.2, 7.6), .5), RUST(0x8a4a38)); A(T, truss((0, 9, 12), (0, 11.5, 24), 3.4, 2.6), lt); A(T, box((0, 11.8, 24.4), (4.4, 2.6, 2.4), .4), D)
    m.bone('cab', T, (-3, 6, 1)); A('cab', box((-4.4, 4.2, -4.6), (4.6, 4.2, 4.4), .5), G); A('cab', box((-4.4, 3.9, -6.85), (3.6, 2.0, .3), .1), glow(0xffb850, base=0xd8903a)); A('cab', box((-4.4, 1.7, -4.6), (5.4, .6, 5.4), .15), R); eye(m, 'cab', (-5.3, 1.0, -6.6), .5, 0xffd050); eye(m, 'cab', (-3.5, 1.0, -6.6), .5, 0xffd050)
    m.bone('boom', T, (2, 9, -5), (math.degrees(BR), 0, 0)); B = lambda g, mt, b='boom': m.add(b, g, mt, local=True); B(cyl((0, 0, 0), 2.0, 5.6, 16, .3, 'x'), D)
    for x in (-1.9, 1.9): B(bar((x, 0, 0), (x, -.4, -20), 1.1, 2.6, .25, (0, 1, 0)), R); B(box((x, -.2, -10), (.5, 1.2, 15), .1), deco(D, lambda c, r: mix(r, rgb(0xa85440), .7 * line(((c.v * .4 + c.u * .4) % 1) - .5, .14))))
    B(truss((0, -.2, -1), (0, -.2, -18), 2.9, 2.6), lt); B(rod((0, 3.2, -1), (0, 1.8, -13), .7, 10), D); B(rod((0, 2.0, -11), (0, 1.0, -17), .4, 8), metal(0xb0aca4))
    R0, t0 = m.world('boom'); m.bone('saw', 'boom', tuple(t0 + R0 @ np.array((0, 0, -20.)))); g = gear((0, 0, 0), 8.2, 2.2, 22, 1.5, n=40); blk = deco(DKM(0x2a2826), lambda c, r: mix(r, rgb(0x6a4436), .4 * sst(.5, .7, c.n(.7)))); B(g, blk, 'saw'); B(lathe([(5.2, -1.5), (6.8, -1.45), (6.8, 1.45), (5.2, 1.5)], 36, axis='y').rot(0, 0, 90), R, 'saw'); B(cyl((0, 0, 0), 2.2, 4.4, 16, .3, 'x'), G, 'saw'); B(cyl((0, 0, 0), 1.0, 5.4, 10, .2, 'x'), D, 'saw')
    for i in range(8): a = i * math.pi / 4; B(bar((0, 1.6 * math.cos(a), 1.6 * math.sin(a)), (0, 5.4 * math.cos(a), 5.4 * math.sin(a)), 2.6, .8, .12, (1, 0, 0)), R, 'saw')
    for i in range(11): a = i * 2 * math.pi / 11; B(box((0, 0, 0), (3.0, 1.9, 1.5), .2).mv(0, -9.0, 0).rot(math.degrees(a), 0, 0), metal(0x8a857a, .7), 'saw')
    return m

def hegel():
    m = Model('boss_hegel', 1024); cr = 0xd2c096; D = DKM(0x26262a)
    def shellm(r):
        """Cream armour panels: meridian and parallel seams, worn edges, dark hatches."""
        pm = paintm(cr, .4, 0x6a5238, chips=.4, grime=.45, stain=.6)
        def f(c):
            q = pm(c); L = c.P; la = np.arccos(np.clip(c.N[:, 1], -1, 1)); lo = np.arctan2(c.N[:, 0], c.N[:, 2]); s = np.minimum(np.abs(((la / math.pi * 6) % 1) - .5) * math.pi / 6 * r, 9); off = np.floor(la / math.pi * 6 + .5) % 2; s2 = np.abs(((lo / math.pi * 5 + off * .5) % 1) - .5) * math.pi / 5 * r * np.sin(la)
            e = np.minimum(np.abs(.5 * math.pi / 6 * r - s) if False else s, s2); q = mix(q, rgb(0x2a2018), .85 * sst(.16, .06, e)); q = mix(q, rgb(0xf0e6c8), .4 * line(e - .26, .08)); return q
        f.ao = .5; return f
    m.bone('core', None, (0, 10, 0)); CR = 7.4; bs = ball((0, 0, 0), (CR, CR, CR), 32, 20); m.add('core', bs.mv(0, 10, 0), shellm(CR)); m.add('core', cyl((0, 2.9, 0), 3.4, 1.2, 20, .3), D); m.add('core', cyl((0, 2.2, 0), 2.2, .8, 16, .2), OCH()); eye(m, 'core', (0, 9.2, -7.3), 1.5, 0xff3020, (0, -.05, -1)); 
    for q in (1, -1): eye(m, 'core', (q * 2.6, 7.8, -6.55), .6, 0xff3020, (q * .36, -.3, -.9))
    m.add('core', ball((0, 12.6, -6.6), (1.5, 1.1, 1.4), 12, 7), OCH(0xb89a62))
    def claw(bn, az, r, at, L, k=1.0, cy=0.0):
        """Folded black hydraulic leg around a sphere."""
        a = math.radians(az); d = np.array((math.sin(a), 0, -math.cos(a))); t = np.array((d[2], 0, -d[0])); c = np.array(at, float) + (0, cy, 0); P0 = c + d * r * .86 + (0, r * .45, 0); P1 = c + d * r * 1.32 + (0, -r * .12, 0); P2 = c + d * r * 1.36 + (0, r * .95, 0); P3 = c + d * r * 1.12 + (0, r * 1.25 + L, 0); m.add(bn, ball(P0, (.9 * k,) * 3, 9, 6), D)
        for s in (-1, 1): m.add(bn, bar(P0 + t * s * .55 * k, P1 + t * s * .55 * k, .42 * k, .8 * k, .1), D); m.add(bn, bar(P1 + t * s * .5 * k, P2 + t * s * .5 * k, .42 * k, .8 * k, .1), D)
        m.add(bn, along(cyl((0, 0, 0), .62 * k, 1.9 * k, 9, .1, 'x'), P1, P1 + (0, 1, 0), d), metal(0x6a665e)); m.add(bn, along(cyl((0, 0, 0), .55 * k, 1.8 * k, 9, .1, 'x'), P2, P2 + (0, 1, 0), d), metal(0x6a665e)); m.add(bn, rod(P2, P3, .5 * k, 9, r2=.34 * k), D); m.add(bn, rod(P1 + d * .5 * k, P2 + d * .4 * k, .2 * k, 6), metal(0x8a857a))
        for q in (-1, 0, 1): m.add(bn, along(loft([(0, 0, 0, .26 * k, .3 * k), (0, .9 * k, .35 * k, .24 * k, .28 * k), (0, 1.9 * k, 0, .05, .05)], 6, 2), P3 + t * q * .35 * k, P3 + t * q * (.35 + .5) * k + (0, 1.9 * k, 0), d), D)
    for k in range(4): claw('core', 45 + 90 * k, CR, (0, 10, 0), 1.6, 1.35)
    m.bone('plate', 'core', (0, 16, 0)); m.add('plate', lathe([(1.2, 15.6), (8.6, 15.8), (9.4, 16.4), (8.8, 17.0), (1.2, 17.2)], 30), OCH(0x7a6a50, rivet=1.6)); m.add('plate', lathe([(0, 16.4), (3.2, 16.9), (2.4, 18.2), (0, 18.4)], 16), D); m.add('plate', cyl((0, 18.3, 0), 1.3, .5, 14, .1), glow(0xff5030, base=0xa03018))
    m.bone('ring', None, (0, 10, 0)); r_ = 4.5; geos = None
    for i in range(8):
        a = i * math.pi / 4; nm = f'seg{i}'; m.bone(nm, 'ring', (math.sin(a) * 15, 10, -math.cos(a) * 15), (0, -45 * i, 0)); 
        if geos is None:
            k0 = len(m.parts); hold = m.world(nm); m.add(nm, ball((0, 0, 0), (r_, r_, r_), 20, 12).mv(0, 10, -15), shellm(r_)); m.add(nm, cyl((0, 5.7, -15), 2.0, .9, 14, .2), D); eye(m, nm, (0, 9.6, -15 - r_ + .05), .95, 0xff3020); [claw(nm, az, r_, (0, 10, -15), .8, .85) for az in (55, 125, 235, 305)]; geos = [(g, mt) for _, g, mt in m.parts[k0:]]; piv = np.array((0, 10, -15.))
        else:
            R1 = rotm(0, -a, 0); t1 = m.B[nm]['pivot']
            for g, mt in geos: u = getattr(g, 'up', 0); h = g.copy(); h.V = (h.V - piv) @ R1.T + t1; h.N = h.N @ R1.T; m.add(nm, h, _local(mt, R1, piv, t1))
    return m
def _local(mt, R, p0, p1):
    def f(c): P, N = c.P, c.N; c.P = (P - p1) @ R + p0; c.N = N @ R; r = mt(c); c.P, c.N = P, N; return r
    f.ao = getattr(mt, 'ao', .42); return f

def grun():
    """Giant black scrap hulk rising from the sea: bristling barrel body, four long arms, two legs."""
    m = Model('boss_grun', 1024); A = m.add; rr = np.random.default_rng(11)
    bk = deco(metal(0x211d1b, .8, .16, .35, .4, edgec=0x7a6a5c), lambda c, r: mix(mix(r, rgb(0x5a3424), .55 * sst(.55, .72, c.n(.55, 3))), (0, 0, 0), .55 * line(((c.v * .62 + .25 * np.sin(c.u * .5 + c.uid)) % 1) - .5, .1)), lambda c, r: mix(r, rgb(0x080606), .5 * sst(.62, .7, c.n(1.7, 9)))); dk = metal(0x171413, .7, edgec=0x6a5e54); yl = 0xffd048; rust = RUST(0x5a3426)
    m.bone('base', None, (0, 24, 0)); m.bone('head', 'base', (0, 5, 0)); nz = lambda a, v: 1 + .035 * np.sin(np.radians(a) * 5 + v * 21) + .025 * np.cos(np.radians(a) * 11 - v * 33)
    A('base', loft([(0, 3.0, 0, 7.8, 6.6), (0, 6.5, 0, 7.6, 6.6), (0, 10, 0, 6.9, 6.0), (0, 13.5, 0, 6.0, 5.2), (0, 16, 0, 5.4, 4.6), (0, 17.6, 0, 3.4, 3.2)], 26, 4, (0, 1.2), wave=nz), bk)
    for y in (4.4, 7.4, 10.2, 13.0): w = np.interp(y, (3, 6.5, 10, 13.5), (7.95, 7.75, 7.05, 6.15)); A('base', loft([(0, y - .4, 0, w, w * .87), (0, y, 0, w + .45, w * .87 + .45), (0, y + .4, 0, w, w * .87)], 26, 1, wave=nz), dk)
    for y, z in ((6.0, -6.7), (9.2, -6.35), (12.2, -5.65)): eye(m, 'base', (0, y, z), .95, yl, (0, .05, -1), 0x1c1816)
    for s in (-1, 1):
        S = (lambda g: g) if s < 0 else (lambda g: g.mir()); A('base', S(loft([(-3.0, 14.4, 0, 2.9, 2.9), (-4.4, 18, -.4, 2.5, 2.5), (-5.0, 21.4, 0, 2.3, 2.3), (-5.4, 23.4, -.2, 2.8, 3.2)], 14, 3, (.5, .3), wave=nz)), bk); A('base', S(box((-5.4, 23.3, -1.6), (4.8, 1.4, 5.4), .45)), dk); [A('base', S(tube([(-5.4 + x, 23.2, -4), (-5.4 + x * 1.3, 23.8, -5.8)], [.55, .15], 6, 1)), dk) for x in (-1.5, 0, 1.5)]
        eye(m, 'base', (s * 4.6, 18.6, -2.75), .3, yl, (0, 0, -1), 0x1c1816)
    A('head', loft([(0, -12.2, 0, 2.2, 2.2), (0, -11.2, 0, 5.4, 5.0), (0, -8.4, 0, 7.9, 7.0), (0, -4.0, 0, 8.7, 7.4), (0, .6, 0, 8.6, 7.3), (0, 4.4, .3, 8.0, 6.2, 6.8)], 28, 4, (.6, .4), wave=nz), bk)
    for y in (-9.0, -5.6, -.6, 2.6): w = np.interp(y, (-11, -8.4, -4, .6, 4.4), (5.5, 8.0, 8.8, 8.7, 8.1)); A('head', loft([(0, y - .35, 0, w, w * .86), (0, y, 0, w + .4, w * .86 + .4), (0, y + .35, 0, w, w * .86)], 26, 1, wave=nz, arc=None), dk)
    # bristles, pipes and scrap plates all over the shell
    for i in range(64):
        a = rr.random() * 2 * math.pi; y = -10.5 + 24 * rr.random(); w = np.interp(y, (-11, -8.4, -4, .6, 4.4, 10, 13.5), (5.2, 7.7, 8.5, 8.4, 7.8, 6.9, 6.0)); d = np.array((math.sin(a), 0, -math.cos(a) * .86)); p = d * w + (0, y, 0); bn = 'head' if y < 4 else 'base'
        if d[2] < -.7 and abs(d[0]) < .5: continue
        if i % 3: A(bn, tube([p, p + d * (1.0 + 1.4 * rr.random()) + (0, -.6 * rr.random(), 0)], [.24, .05], 5, 1), dk)
        else: A(bn, along(box((0, 0, 0), (1.6 + rr.random(), .5, 2.0 + rr.random()), .12), p, p + d, (0, 1, 0)), rust if i % 2 else dk)
    for i in range(7): a = .9 + i * .75; w = 8.3; q = lambda y, k=1.0: (math.sin(a) * w * k, y, -math.cos(a) * w * .86 * k); A('head', pipe([q(-8, .97), q(-6, 1.08), q(-2, 1.1), q(1, 1.08), q(3, .98)], .32, 6, 2), dk)
    A('head', cyl((0, -14.2, 1.2), 1.5, 5.6, 14, .2), dk); A('head', cyl((0, -16.6, 1.2), 1.85, 1.0, 14, .2), rust)
    m.bone('core', 'head', (0, -5.4, -7.2)); eye(m, 'core', (0, -7.4, -7.5), 1.15, 0xff3440, (0, -.15, -1), 0x1c1614, 0xffe0e0); 
    for s in (-1, 1): eye(m, 'core', (s * 4.1, -6.0, -7.0), 1.3, 0xff3440, (s * .42, -.05, -.9), 0x1c1614, 0xffe0e0)
    for x, y, r in ((-1.5, -4.0, .5), (1.5, -4.2, .5), (-2.6, -2.6, .42), (2.6, -2.8, .42), (-.7, -2.2, .4), (.9, -2.0, .4), (0, -3.4, .35)): eye(m, 'core', (x, y, -7.75), r, 0xff3440, (x * .06, 0, -1), 0x1c1614, 0xffd0d0)
    for i, (x, z) in enumerate(((-6.4, -3.6), (6.4, -3.6), (-6.0, 4.0), (6.0, 4.0))): n = f'laser{i}'; m.bone(n, 'head', (x, -9.4, z)); A(n, cyl((x, -9.8, z), 1.7, 1.6, 12, .2), dk); A(n, rod((x, -10, z), (x * 1.12, -14.4, z * 1.1), 1.0, 12, r2=.7), rust); A(n, cyl((x * 1.12, -14.8, z * 1.1), 1.0, .9, 12, .15), dk); A(n, ball((x * 1.12, -15.2, z * 1.1), (.65, .4, .65), 10, 5), glow(0x60f0ff, base=0x40b0c8))
    m.bone('jaw', 'head', (0, 1.0, 4)); A('jaw', loft([(0, .8, -.2, 7.4, 7.9, 1), (0, 2.6, 0, 7.6, 8.2, 1), (0, 4.6, .4, 6.6, 7.2, 1)], 18, 2, arc=(-74, 74)), dk)
    for i in range(9): a = math.radians(-60 + 15 * i); A('jaw', loft([(math.sin(a) * 7.4, .9, -math.cos(a) * 7.9, .5, .4), (math.sin(a) * 7.5, -.9, -math.cos(a) * 8.0, .05, .05)], 6, 1, ref=(math.cos(a), 0, math.sin(a))), metal(0x8a8074, .6))
    m.bone('maw', 'jaw', (0, 1.4, -6)); A('maw', ball((0, 2.0, -6.6), (3.6, 1.5, 1.6), 16, 8), glow(0xff5020, 0xfff0b0, 0xc83010))
    for s, sd in ((-1, 'right'), (1, 'left')):
        S = (lambda g: g) if s < 0 else (lambda g: g.mir()); arm = [(0, -1, 0, 2.5, 2.5), (-1.2, 4, 0, 2.2, 2.2), (-1.0, 9, -.3, 1.9, 1.9), (0, 14.5, -.5, 2.0, 2.0), (.6, 19.6, -.6, 2.3, 2.3)]
        for nm, at, rot, k in ((sd + 'Arm', (s * 8.0, -6, 0), (-23, 0, -s * 17), 1.0), (sd + 'Arm2', (s * 7.6, -1, 3.4), (6, 0, -s * 14), .74)):
            m.bone(nm, 'head', at, rot); m.add(nm, S(loft([(x * k, y * k, z * k, a * k, b * k) for x, y, z, a, b in arm], 14, 4, (.8, .3), wave=nz)), bk, local=True)
            for y in (2.5, 6, 9.5, 13, 16.4): m.add(nm, S(loft([(np.interp(y, (0, 4, 14, 20), (0, -1.2, -.1, .6)) * k, (y + d) * k, -.3 * k, w * k, w * k) for d, w in ((-.3, 2.05), (0, 2.45), (.3, 2.05))], 14, 1)), dk, local=True)
            for i in range(9): y = 1 + 18 * rr.random(); a = rr.random() * 6.28; d = np.array((math.sin(a), 0, math.cos(a))); p = np.array((-.6, y, 0)) + d * 2.0; m.add(nm, S(tube([p * k, (p + d * 1.4) * k], [.22 * k, .04], 5, 1)), dk, local=True)
            if k == 1: h = sd + 'Hand'; m.bone(h, nm, tuple(m.world(nm)[1] + m.world(nm)[0] @ np.array((0, 19., 0)))); 
            else: h = nm
            ho = (0, 0, 0) if k < 1 else (0, 0, 0); base = np.array((-s * 0 + (-.6 if False else 0), 0, 0)); put_ = (lambda g, mt: m.add(nm, S(g), mt, local=True)) if k < 1 else (lambda g, mt: m.add(h, S(g), mt, local=False) if False else _addl(m, h, nm, S(g), mt))
            put_(ball((.6 * k, 20.6 * k, -.6 * k), (2.7 * k, 2.2 * k, 2.6 * k), 14, 9), dk)
            for j, (x, z) in enumerate(((-1.6, -1.8), (.2, -2.4), (2.0, -1.8), (2.4, 1.0), (-1.2, 1.6))): put_(tube([((.6 + x) * k, 21.6 * k, (-.6 + z) * k), ((.6 + x * 1.5) * k, 24.2 * k, (-.6 + z * 1.5) * k), ((.6 + x * 1.0) * k, 27.0 * k, (-.6 + z * .9) * k)], [.85 * k, .7 * k, .12], 7, 2), dk)
    return m
def _addl(m, h, nm, g, mt):
    R, t = m.world(nm); g = g.copy(); g.V = g.V @ R.T + t; g.N = g.N @ R.T; m.add(h, g, mt)

def simone():
    m = Model('boss_simone', 1024); A = m.add; sv = metal(0xb4b0aa, .5, .08, .25, .8, edgec=0xf4f0ea); gy = metal(0x6c6862, .6, edgec=0xc0bab0); dk = metal(0x3a3634, .6, edgec=0xa09a90); gd = metal(0xc09a48, .5); red = cloth(0xb81c22, .75, .45, ff=(.55, .10), tint=0xff7a68); steel = paintm(0x9a9488, .4, 0x5a4636, chips=.4, rivet=1.4)
    m.bone('body', None, (0, 4, 0)); m.bone('skirt', 'body', (0, 4, 0))
    # tiered hoop skirt: 12-sided truss rings
    tri = lambda c, r: r
    def tier(y0, y1, r0, r1):
        n = 12
        for i in range(n):
            a0, a1 = i * 2 * math.pi / n, (i + 1) * 2 * math.pi / n; p = lambda a, r, y: np.array((math.sin(a) * r, y, -math.cos(a) * r)); A('skirt', bar(p(a0, r0, y0), p(a0, r1, y1), .9, .7, .14, (math.sin(a0), 0, -math.cos(a0))), steel); A('skirt', bar(p(a0, r1, y1), p(a1, r1, y1), .8, .9, .14, (0, 1, 0)), steel); A('skirt', bar(p(a0, r0, y0), p(a1, r0, y0), .7, .7, .12, (0, 1, 0)), steel)
            mid0 = (p(a0, r0, y0) + p(a1, r0, y0)) / 2; V = [p(a0, r0, y0), p(a1, r0, y0), p(a1, r1, y1), p(a0, r1, y1)]; w, h = dist(V[0], V[1]), dist(V[0], V[3]); k = tier.k if hasattr(tier, 'k') and tier.k[1] == (y0, y1) else (_isl(w, h), (y0, y1)); tier.k = k; nv = nrmz(np.array((math.sin((a0 + a1) / 2), -.2, -math.cos((a0 + a1) / 2)))); A('skirt', Geo(V, [(0, 1, 2, 3)], [((0, 0), (w, 0), (w, h), (0, h))], [k[0]], np.tile(nv, (4, 1))), lat)
    def lat(c):
        r = steel(c); s, t = c.u / c.w * 3, c.v / c.h * 2; q = np.minimum(np.abs(((s + t) % 1) - .5), np.abs(((s - t) % 1) - .5)); a = (q < .1) | (np.abs((t % 1) - .5) > .43); return r, None, a * 1.0
    lat.ao = .5
    for t in ((9.5, 13.6, 9.2, 10.8), (14.2, 18.4, 11.2, 12.4), (19.0, 23.4, 12.8, 13.4)): tier(*t)
    A('skirt', lathe([(8.6, 9.4), (10.2, 13.8), (11.8, 18.6), (12.6, 23.6)], 24), deco(flat(0x1c1816), lambda c, r: (mix(r, rgb(0xff8038), q := .5 * sst(.55, .75, c.n(.35, 4))), q[:, None] * rgb(0xff6020) * .5)))
    for i in range(12): a = (i + .5) * math.pi / 6; A('skirt', box((math.sin(a) * 13.2, 23.6, -math.cos(a) * 13.2), (1.6, .8, 1.6), .2), dk)
    # red drape gathered over the hoops
    fold = lambda a, v: 1 + .05 * np.cos(np.radians(a) * 9 + v * 4) * (.3 + v) + .04 * np.cos(np.radians(a) * 17 - v * 7) * v
    dr = [(0, 3.2, 0, 3.4, 3.0), (0, 4.6, 0, 7.4, 7.0), (0, 7.4, 0, 10.4, 10.2), (0, 11.0, 0, 12.0, 12.0)]; tilt = lambda g: g.map(lambda V: V + np.c_[0 * V[:, 0], (.17 * V[:, 0] + .10 * V[:, 2]) * sst(4, 9, V[:, 1]) + .5 * np.sin(np.arctan2(V[:, 0], V[:, 2]) * 5) * sst(6, 11, V[:, 1]), 0 * V[:, 0]]); g = tilt(loft(dr, 48, 4, wave=fold)); A('skirt', g, red); A('skirt', flip(tilt(loft([(q[0], q[1] + .1, q[2], q[3] - .25, q[4] - .25) for q in dr], 48, 4, wave=fold))), red)
    hem = lambda a, v: (1 + .045 * np.cos(np.radians(a) * 13 + v * 5) * v) ; ragged = lambda g: g.map(lambda V: V + np.c_[0 * V[:, 0], (2.2 * np.sin(np.arctan2(V[:, 0], V[:, 2]) * 3 + .8) + 1.1 * np.sin(np.arctan2(V[:, 0], V[:, 2]) * 11) + .16 * V[:, 0]) * sst(8, 14, V[:, 1]), 0 * V[:, 0]])
    d2 = [(0, 5.6, 0, 8.0, 7.6), (0, 8.2, 0, 10.8, 10.6), (0, 11.6, 0, 12.0, 12.0), (0, 14.6, 0, 12.9, 12.9)]; A('skirt', ragged(loft(d2, 48, 4, wave=hem)), cloth(0x9c161c, .8, .45, ff=(.5, .10), tint=0xff7a68)); A('skirt', flip(ragged(loft([(*q[:3], q[3] - .2, q[4] - .2) for q in d2], 48, 4, wave=hem))), red)
    for i, (az, L) in enumerate(((38, 7), (100, 9), (165, 8), (222, 9), (292, 7))):
        a = math.radians(az); d = np.array((math.sin(a), 0, -math.cos(a))); p = d * 11.9 + (0, 10.6, 0); nm = f'rag{i}'; m.bone(nm, 'skirt', tuple(p), dyn=(.1, .82, .9, .6, 0, az)); A(nm, lock([p, p + d * 1.3 + (0, L * .4, 0), p + d * 1.9 + (0, L * .75, 0), p + d * 2.2 + (0, L, 0)], 2.6, .3, 9, 2, ref=tuple(-d), prof=lambda s: 1 - .85 * s ** 1.4), red)
    # android bodies strung around the drape
    def corpse(bn, at, rot, s=1.0):
        P = []; q = lambda g, mt: P.append((g, mt)); q(ball((0, .7, 0), (.62, .75, .66), 9, 6), sv); q(loft([(0, 1.5, 0, .35, .3), (0, 2.1, 0, 1.0, .5), (0, 3.6, 0, .7, .42), (0, 4.8, 0, .85, .5)], 9, 2, (.1, .2)), dk)
        for z in (-1, 1): q(tube([(z * .95, 2.1, 0), (z * 1.5, 3.8, -.2), (z * 1.6, 5.6, -.5)], [.26, .22, .16], 6, 2), sv); q(tube([(z * .42, 4.9, 0), (z * .55, 7.2, -.25), (z * .5, 9.8, .1), (z * .5, 10.6, -.4)], [.36, .28, .2, .12], 6, 2), sv)
        for g, mt in P: A(bn, g.scl(s).rot(*rot).mv(*at), mt)
    for i, az in enumerate((-64, -34, 0, 34, 64, 108, 252)): a = math.radians(az); corpse('skirt', (math.sin(a) * 7.7, 4.0 + 1.1 * math.sin(a) - .5 * math.cos(a), -math.cos(a) * 7.4), (-46 * math.cos(a), 0, -46 * math.sin(a)), .8)
    A('skirt', pipe([(math.sin(a) * 7.9, 4.2 + 1.1 * math.sin(a) - .5 * math.cos(a), -math.cos(a) * 7.6) for a in np.linspace(-1.9, 1.9, 15)], .2, 6, 1), dk)
    # corset torso, neck, elongated porcelain head with radial headdress
    m.bone('torso', 'body', (0, 4, 0)); T = 'torso'; A(T, loft([(0, 4.4, 0, 3.4, 2.9), (0, 2.4, 0, 2.6, 2.2), (0, .4, 0, 1.75, 1.5), (0, -2.2, 0, 2.3, 1.8), (0, -4.6, 0, 2.7, 2.0), (0, -6.2, 0, 2.0, 1.5), (0, -7.0, 0, .9, .85)], 18, 3, (.2, .1)), deco(sv, seams((.3, .5, .7), (), (.1, .08, .06), .8, .09), band(.42, .5, 0x5a5650, fr=True), band(.2, .24, 0xc09a48, fr=True)))
    for s in (-1, 1): A(T, ball((s * 1.15, -3.6, -1.6), (1.15, 1.05, 1.0), 12, 7), sv); A(T, plate([(s * .4, 1.2), (s * 3.2, .6), (s * 3.9, 3.8), (s * 1.0, 4.6)], .5, .14).mv(0, 0, -2.5), deco(sv, seams((.5,))))
    A(T, box((0, -1.4, -2.0), (1.6, 2.4, .7), .25), gd); A(T, cyl((0, -7.6, 0), .72, 2.6, 12, .1), dk)
    for i in range(4): A(T, cyl((0, -6.9 - .5 * i, 0), .92, .22, 12, .06), gy)
    m.bone('head', T, (0, -8.4, 0)); H = 'head'; A(H, loft([(0, -13.8, .2, .7, .7), (0, -13.0, .1, 1.7, 1.7, 2.0), (0, -11.4, 0, 1.95, 1.9, 2.2), (0, -9.8, -.05, 1.5, 1.75, 1.3), (0, -8.6, -.2, .75, 1.2, .4)], 18, 3, (.2, .2)), deco(sv, seams((.5,), (), a=.5))); A(H, loft([(0, -12.4, .05, 1.98, 1.96, 2.1), (0, -11.5, .05, 2.05, 2.04, 2.1), (0, -10.9, .05, 1.92, 1.92, 1.9)], 18, 1, arc=(-80, 80)), gd)
    for s in (-1, 1): eye(m, H, (s * .8, -11.6, -1.9), .42, 0xff4030, (s * .3, 0, -1), 0x2a2220)
    A(H, box((0, -9.4, -1.55), (1.0, .28, .3), .08), dk)
    for i in range(26): a = i * 2 * math.pi / 26; d = np.array((math.sin(a), 0, -math.cos(a))); A(H, tube([d * 1.5 + (0, -13.2, .2), d * 4.4 + (0, -14.6, .2), d * 7.6 + (0, -14.9, .2)], [.17, .13, .06], 5, 2), gd if i % 2 else metal(0xb06a5a, .5))
    for r_, y in ((4.6, -14.6), (7.0, -14.95)): A(H, loft([(r_ * math.sin(a), y, .2 - r_ * math.cos(a), .1, .1) for a in np.linspace(0, 2 * math.pi, 37)], 5, 1), gd)
    for i, az in enumerate((110, 145, 180, 215, 250)): a = math.radians(az); p = np.array((math.sin(a) * 1.8, -11.8, -math.cos(a) * 1.8)); d = np.array((math.sin(a), 0, -math.cos(a))); nm = f'veil{i}'; m.bone(nm, H, tuple(p), dyn=HR(az, .08, .8)); A(nm, lock([p, p + d * 1.2 + (0, 3, 0), p + d * 2.2 + (0, 8, 0), p + d * 3.4 + (0, 14, 0), p + d * 3.8 + (0, 18, 0)], 2.6, .3, 8, 3, ref=tuple(-d), prof=lambda s: .6 + .7 * s), red)
    for s, sd in ((-1, 'right'), (1, 'left')):
        S = (lambda g: g) if s < 0 else (lambda g: g.mir()); a = sd + 'Arm'; f = sd + 'Forearm'; m.bone(a, T, (s * 3.6, -5, 0)); m.bone(f, a, (s * 4.4, 1.4, 0)); P = lambda b, g, mt: A(b, S(g), mt); A(T, S(cyl((-5.4, -7.6, 1.2), 1.5, 4.6, 16, .3, 'x')), sv); A(T, S(cyl((-7.6, -7.6, 1.2), 1.7, .5, 16, .12, 'x')), gd); A(T, S(bar((-2.6, -5.4, .4), (-4.6, -7.2, 1.2), 1.0, 1.0)), dk)
        P(a, ball((-3.7, -5, 0), 1.25, 12, 8), gy); P(a, loft([(-3.8, -4.4, 0, .7, .7), (-4.0, -2.2, 0, .95, .95), (-4.3, .6, 0, .6, .6)], 10, 2, (.2, .2)), sv); [P(a, rod((-3.7 + z, -4.2, .8), (-4.3 + z, 1, .7), .16, 6), dk) for z in (-.4, .4)]; P(f, ball((-4.4, 1.4, 0), .85, 10, 7), dk); P(f, loft([(-4.4, 1.8, 0, .6, .6), (-4.6, 4.2, 0, .85, .85), (-4.8, 8.4, 0, .45, .45)], 10, 2, (.2, .2)), sv); P(f, rod((-4.9, 2, .8), (-5.1, 8, .5), .16, 6), dk); P(f, ball((-4.8, 8.8, 0), .55, 8, 6), dk)
        for z in (-.55, -.18, .18, .55): P(f, tube([(-4.8, 9.0, z), (-5.1, 10.4, z * 1.8), (-4.8, 11.9, z * 2.2)], [.2, .17, .04], 5, 2), sv)
        nm = 'hangR' if s < 0 else 'hangL'; m.bone(nm, T, (s * 11.5, -14.4, 0), dyn=(.12, .86, 1.0, .8, 0, 90 * s)); A(T, S(bar((-2, -13.2 + 6.4, 1.6), (-11.5, -14.4, 0), .5, .5)), gd); A(nm, rod((s * 11.5, -14.4, 0), (s * 11.5, -11.4, 0), .09, 5), dk); corpse(nm, (s * 11.5, -11.6, 0), (0, 0, 0), .95)
    m.bone('wings', T, (0, -5, 2.4)); W = 'wings'
    for s in (-1, 1):
        for i, (r, L) in enumerate(((22, 17), (44, 19), (66, 19), (88, 17), (110, 14))): a = math.radians(r); e = np.array((s * math.sin(a) * L, -5 - math.cos(a) * L, 5.5)); A(W, tube([(s * .8, -5, 2.4), tuple(e * .5 + np.array((s * .4, -2.5 - .8, 1.9))), tuple(e)], [.42, .3, .08], 6, 3), gd); A(W, lock([(s * .8, -4.4, 2.6), tuple(e * .5 + np.array((0, -1.9, 1.6))), tuple(e * .97)], 1.9, .12, 6, 3, ref=(0, 0, 1)), deco(red, lambda c, r: (mix(r, rgb(0xff7040), q := .7 * line(c.u / c.w - .5, .16)), q[:, None] * rgb(0xff4020)))); corpse(W, tuple(e + np.array((0, -.4, .1))), (0, 0, 0), .55) if i in (1, 3) else None
    return m
ALLB = ['engels', 'marx', 'hegel', 'grun', 'simone']
if __name__ == '__main__':
    V = {'engels': (('boss_engels_hot', {}, 1.3),), 'grun': (('boss_grun_core', {}, 1.0),)}
    for k in sys.argv[1:] or ALLB: build(globals()[k], variants=V.get(k, ()))
