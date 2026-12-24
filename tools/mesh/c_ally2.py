"""Resistance, twins and the NieR Replicant cast."""
from c_ally1 import *
def muscle(col, k=1.0, scars=False):
    """Bare male torso with painted anatomy."""
    s_ = skin(col); S = rgb(col); ln = lambda d, w: np.exp(-(d / (w * 1.5)) ** 2)
    def f(c):
        r = s_(c); x, y = np.abs(c.P[:, 0]), c.P[:, 1]; fr = c.N[:, 2] < -.05; sh = np.zeros(len(x))
        sh = np.maximum(sh, .8 * ln(y - 2.35 - .12 * np.cos(x * 1.6), .22) * (x < 2.6) * (x > .15)); sh = np.maximum(sh, .7 * ln(x, .1) * (y > .2) * (y < 7)); 
        for q in (3.5, 4.5, 5.6): sh = np.maximum(sh, .55 * ln(y - q, .14) * (x < 1.0))
        sh = np.maximum(sh, .5 * ln(x - 1.15 - .05 * (y - 4), .16) * (y > 2.6) * (y < 7)); sh = np.maximum(sh, .6 * ln(y + .55 + .12 * x, .12) * (x > .4) * (x < 2.2)); bk = .7 * ln(x, .14) * (y < 7) + .22 * ln(np.hypot(x - 1.5, (y - .9) * .7) - 1.0, .3) * (y > .6)
        r = mix(r, S * (.62, .42, .36), np.clip(np.where(fr, sh, bk) * .62 * k, 0, 1)); r = mix(r, S * (.72, .45, .42), .8 * fr * sst(.24, .14, np.hypot(x - 1.35, y - 1.75))); r = mix(r, S * (.5, .34, .3), fr * sst(.12, .06, np.hypot(x, (y - 5.4) * .7)))
        if scars: r = mix(r, S * (1.1, .7, .65), .8 * line(c.P[:, 0] * .6 + y - 3.2, .07) * (x < 1.8))
        return r
    f.ao = .6; f.up = .35; return f
def scales(col=0xc79a3a, y0=0, y1=99, f=1.6, shape=1.0):
    """Rows of overlapping gold discs."""
    k = rgb(col)
    def g(c, r):
        m = (c.P[:, 1] > y0) & (c.P[:, 1] < y1); v = c.v * f; row = np.floor(v); u = c.u * f + .5 * (row % 2); d = np.hypot((u % 1) - .5, (v % 1) - .5); d2 = np.hypot((u % 1) - .38, (v % 1) - .36)
        r = mix(r, k * .38, m * sst(.52, .46, d)); r = mix(r, k, m * sst(.45, .38, d)); return mix(r, mix(k, (1, 1, .9), .6), m * .8 * sst(.2, .05, d2))
    return g
def bells(m, bone, rows, r=.26):
    for p in rows: m.add(bone, ball(p, (r, r, r), 7, 5), metal(0xd0a040, .4)); m.add(bone, tube([(p[0], p[1] - r * 2.2, p[2]), p], .05, 4, 1), metal(0x3a3020))

def resistance():
    m = Human('ally_resistance_soldier', Body(male=True, broad=.95)); b = m.b; sk = 0xe2bfa4; tan = cloth(0x8a7a5c, .45, .3, .1); olv = cloth(0x565a3c, .45, .3, .1); lth = leather(0x4a3626, .45, .5)
    m.head(face(sk, eye=0x6a7a5a, brow=0x5a4634, mood=.6), sk); hm = hair(0x6e5238, 0x3a281a); bob(m, hm, .9, .35, .2, .2)
    hd = cloth(0x6a6446, .5, .3, .1); m.add('head', loft([(0, -6.95, .05, 1.95, 2.02, 2.25), (0, -6.3, .05, 2.2, 2.25, 2.5), (0, -5.9, .05, 2.2, 2.26, 2.48)], 18, 1), deco(cloth(0x7a2a22, .3), lambda c, r: mix(r, rgb(0xd8c8a0), .8 * line(((c.u * .9) % 1) - .5, .16) * line(c.v - .7, .3))))
    m.add('chest', loft([(0, -3.0, .2, 1.45, 1.35, 1.5), (0, -2.3, .15, 1.95, 1.9, 1.8), (0, -1.4, .1, 2.3, 2.1, 1.95), (0, -.7, .1, 1.9, 1.7, 1.7)], 18, 3, (.2, .2), wave=lambda a, v: 1 + .05 * np.sin(np.radians(a) * 4 + v * 7)), deco(hd, lambda c, r: mix(r, rgb(0xc8b888), .6 * line(((c.u + c.v) * .8 % 1) - .5, .12))))
    m.torso(tan, lower=olv); m.arm(tan, tan, lth); m.leg(olv, olv, lth); m.trousers(olv, 1.25, 20.5, 1.05); m.sleeves(tan, 1.18, end=7.9); jk = deco(tan, seams((.0, .27, .73), (3.6,), a=.6), buttons((.3,), (.5, 1.8, 3.1, 4.4), .16, 0x3a3428))
    m.shell('chest', [(-1.2, .1), (0, .26), (1.4, .32), (3, .36), (4.6, .36)], jk, 20); m.shell('torso', [(3.8, .33), (5.6, .42), (7.6, .5), (8.6, .52)], deco(jk, hem(0x5a4a34, .2, .8)), 20, lining=tan)
    for q in (1, -1): m.add('chest', box((q * 1.25, 2.0, -1.95), (1.25, 1.2, .4), .1), deco(tan, seams((), (.4,)))); m.add('torso', box((q * 2.35, 6.1, -.9), (.9, 1.5, 1.1), .16), lth)
    m.belt('torso', 5.2, .6, .46, lth, metal(0x9a8a60)); m.add('chest', loft([(-2.4, -.7, 1.4, .28, .1), (-2.1, -1.4, 0, .28, .1), (-1.7, .1, -2.05, .3, .1), (-.2, 1.7, -2.2, .3, .1), (1.7, 3.6, -1.85, .3, .1), (2.6, 4.2, 0, .28, .1), (2.0, 4.2, 1.7, .28, .1)], 6, 4, ref=(0, 1, .4)), lth)
    m.add('chest', box((0, 1.4, 2.5), (3.2, 3.6, 1.6), .4), deco(olv, seams((.5,), (1.2,)))); m.add('chest', cyl((0, -.8, 2.5), .7, 3.6, 12, .2, 'x'), tan); m.boots(lth, 18.6, 1.3, .8, straps=(20.6,)); m.sl('Forearm', [(6.6, .7), (6.6, .86), (8.0, .74), (8.1, .56)], deco(lth, seams((), (.5, 1.0))), 12, 1)
    m.lg('Shin', [(14.6, 1.05), (14.7, 1.2, 1.3, 1.1), (16.4, 1.2, 1.28, 1.1), (16.5, 1.05)], deco(leather(0x3c3a30, .4, .5), seams((), (.6, 1.2))), 12, 1)
    ally_weapon(m, 'spear', spear(25, 5, shaft=0x5a4632, blade_c=0xb8bcc0, trim=0x7a6a4a), trail=((0, 13, 0), (0, 20, 0))); ally_weapon(m, 'gun', rifle(0x3c3c38, 0x6a4a30, 14)); m.bone('pod', 'body'); return m

def anemone():
    m = Human('ally_anemone', Body()); b = m.b; sk = 0xb98a6c; cr = cloth(0xe4dac6, .5, .35); kh = cloth(0x84735c, .5, .3, .08); ol = cloth(0x74783e, .5, .35); nv = cloth(0x343a5e, .5, .45); lth = leather(0x2a2624, .6, .4); gd = 0xc8a24a; br = metal(0xc8a24a, .4)
    pat = lambda c, r: mix(mix(r, rgb(0x23222c), 1.0 * (c.h - c.v < .55)), rgb(gd), ((c.h - c.v) < .55) * sst(.3, .2, np.abs(((c.u * 1.8) % 1) - .5) + np.abs((c.h - c.v) - .28)))
    m.head(face(sk, eye=0x4a8a86, brow=0x4a3626, lash=0x1a1214, lip=0x9a5a4a, mood=.7), sk); hm = hair(0x33302e, 0x171516); hairdo(m, hm, ((-44, 2.2, .55, .1, -20), (-24, 1.3, .5, .15, -8), (0, 1.2, .5, .15, 8), (22, 1.3, .5, .15, 20), (44, 2.4, .55, .1, 34)), ((64, 3.4, .7, 0),))
    H = [(0, -8.7, .6, .5, .5, .7), (0, -8.1, .6, 1.75, 1.7, 2.1), (0, -6.8, .45, 2.4, 2.25, 2.75), (0, -5.0, .45, 2.45, 2.0, 2.75), (0, -3.4, .5, 2.2, 1.7, 2.4), (0, -2.0, .4, 2.2, 1.9, 2.0)]; ed = lambda c, r: mix(mix(r, rgb(0x23222c), 1.0 * (np.minimum(c.u, c.w - c.u) < .62)), rgb(gd), (np.minimum(c.u, c.w - c.u) < .62) * sst(.34, .22, np.abs(((c.v * 1.5) % 1) - .5) + np.abs(np.minimum(c.u, c.w - c.u) - .3)))
    m.add('head', loft(H, 20, 2, (.1, 0), arc=(40, 320)), deco(ol, ed)); m.add('head', flip(loft([(q[0], q[1] + .05, q[2], *(r - .12 for r in q[3:])) for q in H], 20, 2, arc=(40, 320))), cr)
    m.add('chest', loft([(0, -2.5, .2, 1.7, 1.6, 1.7), (0, -1.7, .15, 2.5, 2.0, 2.0), (0, -.4, .1, 3.9, 2.5, 2.4), (0, .9, .1, 4.15, 2.75, 2.7), (0, 1.5, .1, 4.1, 2.8, 2.75)], 24, 3, (.2, 0), wave=lambda a, v: 1 + .05 * v * np.sin(np.radians(a) * 7)), deco(ol, pat)); m.add('chest', ball((.2, -1.3, -2.15), (.55, .55, .22), 10, 6), br); m.add('chest', ball((.2, -1.3, -2.32), (.26, .26, .14), 8, 5), flat(0x2a6a5a))
    m.torso(cr, 1.0, cr); m.arm(cr, cr, lth); m.sleeves(cr, 1.3, 1.15, end=6.6); m.sl('Forearm', [(5.2, .72), (5.2, .86), (7.6, .7), (7.8, .55)], deco(lth, seams((), (.6, 1.3, 2.0), (.5, .48, .46), .5)), 12, 1); m.shell('chest', [(0, .1), (1.4, .22), (3, .24), (4.6, .22)], cr, 20)
    add_panels(m, 'torso', [(0, 4.4, .05, 1.85, 1.3, 1.25), (0, 6.2, .05, 2.6, 1.8, 2.1), (0, 8.6, .1, 3.0, 2.3, 2.6)], ((-70, 10), (10, 70), (70, 180), (180, 290)), cr, cr, wave=lambda a, v: 1 + .05 * v * np.sin(np.radians(a) * 9), hems=(1.0, -.4, .3, .6))
    m.belt('torso', 4.9, 1.0, .3, leather(0x2a2a3a, .5, .3), br); m.belt('torso', 6.6, .4, .35, lth, None, 14); m.add('leftLeg', box((b.hipx + 1.35, 10.2, -.2), (.7, 2.0, 1.5), .16), lth); m.add('rightLeg', box((-b.hipx - 1.35, 10.0, -.2), (.7, 2.2, 1.5), .16), leather(0x8a2420, .4)); m.lg('Leg', [(9.6, 1.55), (9.6, 1.62), (10.0, 1.62), (10.0, 1.5)], lth, 12, 1)
    # long navy cape with olive back and gold fringe
    fr = lambda c, r: mix(mix(r, rgb(0x1e2030), 1.0 * (c.h - c.v < 1.3)), rgb(gd), (c.h - c.v < 1.3) * np.clip(sst(.36, .26, np.abs(((c.u * 1.3) % 1) - .5) + np.abs(((c.h - c.v) * .9) - .75)) + (np.abs(c.h - c.v - 1.2) < .08) + (c.h - c.v < .3) * (((c.u * 4) % 1) < .55), 0, 1)); C = [(0, .4, .3, 3.9, 2.4, 2.6), (0, 5, 1.0, 4.4, 2.6, 3.4), (0, 11, 2.0, 5.2, 3.0, 4.4), (0, 16.5, 2.8, 6.0, 3.4, 5.2)]
    add_panels(m, 'chest', C, ((80, 130), (130, 180), (180, 230), (230, 280)), deco(ol, fr), nv, 'cape', wave=lambda a, v: 1 + .1 * v * np.cos(np.radians(a) * 8), hems=(0, .8, .3, -1.5), dyn=lambda az: (.1, .8, 1.1, 1.2, .5, az))
    m.leg(kh, kh, lth); m.trousers(kh, 1.32, 19.6, 1.1); m.boots(lth, 18.6, 1.15, straps=None); m.lg('Shin', [(18.2, .95), (18.2, 1.12), (18.9, 1.1), (18.9, .9)], ol, 12, 1); m.pair('Shin', loft([(-b.hipx, 14.3, -.85, .7, .3), (-b.hipx, 15.3, -1.2, .95, .5), (-b.hipx, 16.5, -.95, .7, .3)], 10, 1, (.2, .2)), deco(lth, seams((), (1.0,), (.4, .4, .4))))
    gun = rifle(0x33343a, 0xb07a3a, 15); m.bone('backGun', 'chest', (0, 1.5, 3.0), (0, 0, 40), solo=True); put(m, 'backGun', gun, (90, 0, 0), (0, -2, 0)); m.bone('handGun', 'leftForearm', (b.shx, b.wri + .95, 0), solo=True); put(m, 'handGun', gun, (90, 0, 0)); ally_weapon(m, 'sabre', katana(13, .55, .14, 0xd8dade, hilt=0x5a3a26, wrap=0xc8a24a, guard=0xc8a24a, curve=.006), trail=((0, 3, 0), (0, 14, 0))); m.bone('pod', 'body'); return m

def jackass():
    m = Human('ally_jackass', Body()); b = m.b; sk = 0xc99a78; cl = cloth(0x6e6250, .6, .3, .1, ff=(.9, .2)); sf = cloth(0x4a4440, .6, .3, .1); lth = leather(0x2c2624, .5, .5); base = cloth(0x9a7a48, .4, .3, .06)
    def camo(c): n = c.n(.55, 3); n2 = c.n(.6, 17); r = base(c); r = mix(r, rgb(0x5e4a30), sst(.52, .56, n) * .9); return mix(r, rgb(0xc0a470), sst(.56, .6, n2) * .8)
    camo.ao = .42
    m.head(face(sk, eye=0x6a8a5a, brow=0x7a4a2a, lip=0xa8604c, mood=1.0), sk); hm = hair(0x8a4e2c, 0x4a2412); hairdo(m, hm, ((-46, 2.6, .6, .2, 6), (-22, 1.7, .6, .2, 18), (0, 1.5, .55, .2, 28), (22, 1.6, .55, .2, 34), (46, 1.6, .55, .2, 44)), ((66, 2.6, .7, .2),))
    H = [(0, -8.9, .7, .5, .5, .8), (0, -8.2, .65, 1.85, 1.9, 2.2), (0, -6.8, .5, 2.55, 2.6, 2.9), (0, -5.0, .5, 2.55, 2.2, 2.9), (0, -3.2, .5, 2.3, 1.7, 2.5), (0, -1.8, .4, 2.3, 2.0, 2.2)]
    m.add('head', loft(H, 20, 2, (.1, 0), arc=(36, 324), wave=lambda a, v: 1 + .03 * np.sin(np.radians(a) * 5 + v * 5)), cl); m.add('head', flip(loft([(q[0], q[1] + .05, q[2], *(r - .12 for r in q[3:])) for q in H], 20, 2, arc=(36, 324))), sf); gg = metal(0x3a3632, .6)
    m.add('head', loft([(0, -7.5, .5, 2.42, 2.55, 2.65), (0, -7.0, .5, 2.6, 2.75, 2.85)], 18, 1), lth); m.pair_('head', cyl((-.85, -7.3, -2.35), .72, .6, 12, .12, 'z').rot(-12, 0, 0, about=(0, -7.3, -2.3)), gg); m.pair_('head', ball((-.85, -7.25, -2.62), (.52, .52, .14), 10, 5), lens(0xd8a040, 0xfff0c0, r=.55))
    m.add('chest', loft([(0, -3.4, .2, 1.6, 1.7, 1.6), (0, -2.6, .1, 2.2, 2.2, 1.95), (0, -1.6, 0, 2.6, 2.4, 2.1), (0, -.6, 0, 2.3, 2.1, 2.0)], 20, 3, (.2, .2), wave=lambda a, v: 1 + .06 * np.sin(np.radians(a) * 3 + v * 9)), sf)
    m.torso(sf, 1.02, camo); m.arm(cloth(0x9a8460, .4), cloth(0x9a8460, .4), lth); m.sleeves(cloth(0x9a8460, .5, .3), 1.25, end=7.4); m.leg(camo, camo, lth); m.trousers(camo, 1.45, 20.2, 1.25); m.shell('chest', [(-.8, .2), (.6, .3), (2.6, .32), (4.8, .3)], lth, 18)
    C = [(0, -1.3, .1, 1.9, 1.6, 1.6), (0, -.4, .1, 3.7, 2.3, 2.3), (0, 2.2, .2, 4.4, 2.9, 2.9), (0, 6.5, .6, 4.6, 3.1, 3.4), (0, 10.5, 1.0, 5.0, 3.4, 4.0)]; add_panels(m, 'chest', C, ((38, 90), (90, 150), (150, 210), (210, 270), (270, 325)), cl, sf, 'cape', wave=lambda a, v: 1 + .07 * v * np.cos(np.radians(a) * 7), hems=(-1.0, .6, 2.4, 1.0, -4.5), dyn=lambda az: (.12, .8, 1.0, 1.1, .5, az))
    m.belt('torso', 6.2, .6, .4, lth, metal(0x8a7a54), 6); m.add('torso', box((2.7, 7.6, -.3), (1.0, 2.2, 2.2), .2), lth); m.add('torso', box((-2.7, 7.4, .2), (.9, 1.7, 1.8), .2), leather(0x5a4432, .4, .5)); m.sl('Forearm', [(6.2, .7), (6.2, .82), (7.4, .74), (7.4, .6)], cloth(0xc8b894, .5), 12, 1)
    for i in range(3): m.add('torso', cyl((-1.2 + .62 * i, 7.0, -2.05), .24, 1.5, 8, .06), deco(paintm(0x8a2a20, .4), band(.1, .2, 0xe0c060, fr=True)))
    m.boots(lth, 18.8, 1.3, .7, straps=(20.8,)); m.bone('launcher', 'chest', (-3.2, -1.6, 0), solo=True); T = metal(0x4c5038, .7, edgec=0xa8a890)
    for g, mt in ((cyl((0, -.6, 0), .85, 14, 14, .15, 'z'), deco(T, band(.2, .26, 0xc8a83a, fr=True), band(.75, .78, 0x2a2a24, fr=True))), (lathe([(.85, -7), (1.25, -8.6), (1.1, -8.6), (.75, -7.2)], 14, axis='z').mv(0, -.6, 0), T), (lathe([(.8, 7), (1.15, 8.2), (1.0, 8.2), (.7, 7)], 14, axis='z').mv(0, -.6, 0), T), (box((0, .7, -2), (.4, 1.4, .8), .1), lth), (box((-.9, -.9, -1.5), (.4, .9, 2.0), .1), metal(0x2a2a2a)), (ball((0, -.6, -8.2), (.8, .8, 1.4), 12, 6), paintm(0x8a3a24, .4))): m.add('launcher', g.mv(0, 0, 0), mt, local=True)
    m.bone('weapon', 'rightForearm', (-b.shx, b.wri + .95, 0), solo=True); m.bone('pod', 'body'); return m

def twin(name, popola):
    m = Human(name, Body()); b = m.b; sk = 0xf0d2c0; rd = cloth(0xb0323a, .5, .45, ff=(1.8, .12), tint=0xe88a80); bk = cloth(0x2c2a36, .55, .5); wh = cloth(0xe9e4de, .45, .35, ff=(1.2, .1)); lth = leather(0x2a2a34, .6, .2); lc = 0x3a2028
    m.head(face(sk, eye=0xb0443a if popola else 0xc05048, brow=0x9a2a28, lash=0x3a1a1e, lip=0xc05a54, mood=-.4 if popola else 1.0), sk); hm = hair(0xb52f32, 0x5a1218, 0xff9a86)
    if popola: hairdo(m, hm, ((-46, 3.4, .65, .2, -4), (-26, 1.9, .6, .2, 8), (-6, 1.3, .56, .15, 18), (14, 1.25, .56, .2, 28), (34, 2.0, .6, .2, 36), (52, 3.6, .65, .2, 44)), ((70, 6.6, .85, .6), (92, 8.0, .95, .8)), ((116, 9.0, 1.1, .9), (144, 9.8, 1.25, 1.0), (172, 10, 1.3, 1.0), (200, 9.8, 1.25, 1.0), (232, 9.2, 1.15, .9)), wavy=.28)
    else: hairdo(m, hm, ((-50, 3.0, .7, .7, -30), (-34, 1.6, .6, .6, -24), (-14, .9, .55, .5, -18), (12, 1.3, .6, .5, -14), (34, 2.4, .7, .7, -10), (54, 3.6, .7, .8, -4)), ((68, 5.0, .9, 1.3), (88, 6.0, 1.0, 1.6)), ((110, 7.5, 1.15, 1.8), (134, 8.6, 1.25, 2.0), (160, 9.2, 1.3, 2.0), (186, 9.0, 1.3, 2.0), (212, 8.6, 1.25, 2.0), (242, 7.6, 1.15, 1.8)), wavy=.7, flare=.12)
    m.torso(rd, .8, rd); m.arm(skin(sk), skin(sk), skin(sk)); m.leg(rd, rd, lth, .4); m.shell('torso', [(5, .1), (7.5, .16), (9.1, .2)], rd, 18, cap=(0, .4))
    # black shawl tied at the throat with wide sleeves hanging off the arms
    m.add('chest', loft([(0, -2.2, .2, 1.15, 1.1, 1.15), (0, -1.4, .15, 2.3, 1.55, 1.6), (0, -.2, .1, 3.7, 2.0, 1.95), (0, 1.4, .1, 4.0, 2.35, 2.3), (0, 2.6, .1, 3.9, 2.4, 2.4)], 22, 2, (.1, 0), arc=(24, 336) if not popola else None, wave=lambda a, v: 1 + .05 * v * np.cos(np.radians(a) * 9)), deco(bk, filigree(0x4a4a66, -1, 2.6, .5, 1.5, .1)))
    bow = loft([(-1.9, -1.0, -1.75, .1, .55), (-1.0, -1.2, -1.95, .16, .5), (0, -1.15, -1.95, .2, .22), (1.0, -1.2, -1.95, .16, .5), (1.9, -1.0, -1.75, .1, .55)], 8, 2, ref=(0, 1, 0)); m.add('chest', bow, bk)
    for q in (1, -1): m.add('chest', tube([(q * .1, -1, -2.0), (q * .35, .6, -2.25), (q * .3, 2.2, -2.35)], [.09, .08, .06], 5, 2), bk)
    m.sl('Arm', [(.8, 1.15, 1.2), (2.6, 1.3, 1.4), (4.6, 1.2, 1.5)], bk, 14, 1, (.4, 0)); x = -b.shx
    for q, s in (('right', 1), ('left', -1)):
        g = loft([(x, 3.9, .1, 1.0, 1.15), (x - .1, 6.0, .5, 1.05, 1.7), (x - .1, 8.2, 1.2, .95, 2.2), (x, 10.6, 2.0, .7, 2.3)], 14, 2, wave=lambda a, v: 1 + .05 * v * np.cos(np.radians(a) * 6)); i = flip(loft([(x, 3.9, .1, .9, 1.05), (x - .1, 6.0, .5, .95, 1.6), (x - .1, 8.2, 1.2, .85, 2.1), (x, 10.55, 2.0, .6, 2.2)], 14, 2, wave=lambda a, v: 1 + .05 * v * np.cos(np.radians(a) * 6)))
        m.bone(q + 'Sleeve', q + 'Forearm', (x * s, 4.6, .3), dyn=(.14, .8, .8, .7, 0, 180)); m.add(q + 'Sleeve', g if s > 0 else g.mir(), deco(bk, hem(0x5a5a80, .14, .7))); m.add(q + 'Sleeve', i if s > 0 else i.mir(), cloth(0x4a4468, .4))
    # white apron front/back, tied at the sides
    ap = [(0, -.4, .02, 1.9, 1.75, 1.6), (0, 1.4, .05, 2.4, 2.1, 1.6), (0, 4.2, .05, 2.2, 1.75, 1.45), (0, 5.4, .05, 2.4, 1.8, 1.7)]; m.add('chest', loft(ap[:3], 14, 2, arc=(-68, 68)), wh); L = 15.5 if popola else 14
    for nm, a0, a1, h in (('apF', -62, 62, L), ('apB', 122, 238, L - 1)): S = [(0, 3.9, .05, 2.2, 1.7, 1.45), (0, 6.6, .05, 2.75, 1.95, 2.0), (0, 10.5, .1, 3.1, 2.3, 2.6), (0, h, .2, 3.4, 2.7, 3.1)]; add_panels(m, 'torso', S, ((a0, a1),), deco(wh, lambda c, r: mix(r, rgb(0xb8b0a8), .5 * line(np.minimum(c.u, c.w - c.u) - .25, .06)), hem(0xb8b0a8, .07, .5, .25)), wh, nm, names=(nm,), n=9, wave=lambda a, v: 1 + .035 * v * np.cos(np.radians(a) * 10))
    m.belt('torso', 4.4, .5, .34, wh); 
    for q in (1, -1): m.add('torso', tube([(q * 2.4, 4.4, .6), (q * 2.9, 6.5, 1.1), (q * 2.8, 9.4, 1.0)], [.1, .1, .05], 5, 2), wh)
    # flared trousers laced open along the outside
    lacing = lambda c, r: mix(mix(r, np.asarray(skin(sk)(c)), sst(.34, .28, np.abs(c.P[:, 2] - .1)) * (np.abs(c.P[:, 0]) > 1.6) * (np.sign(c.N[:, 0]) == np.sign(c.P[:, 0]))), rgb(lc), (np.abs(c.P[:, 0]) > 1.6) * (np.sign(c.N[:, 0]) == np.sign(c.P[:, 0])) * np.clip((np.abs(c.P[:, 2] - .1) < .5) * line(np.abs(((c.P[:, 1] * .8) % 1) - .5) - np.abs(c.P[:, 2] - .1), .12) + line(np.abs(c.P[:, 2] - .1) - .42, .1), 0, 1)); fl = deco(rd, lacing)
    m.lg('Leg', [(7.8, 1.4, 1.35, 1.55), (10, 1.42, 1.38, 1.5), (13, 1.16), (15.8, 1.05)], fl, 16, 2, (.3, .3)); m.lg('Shin', [(15.0, 1.02), (17, 1.2), (19.5, 1.65, 1.6, 1.8), (22.6, 2.2, 2.0, 2.6), (23.3, 2.3, 2.1, 2.75)], fl, 18, 2, (.3, 0), wave=lambda a, v: 1 + .07 * v * np.cos(np.radians(a) * 8))
    gd = metal(0xc0a860, .5); wd = leather(0x6a4630, .4, .4); m.bone('weapon', 'rightForearm', (-b.shx, b.wri + .95, 0), (0, 0, 0), solo=True, dyn=TR((0, 8, 0), (0, 14, 0)))
    st = [(cyl((0, -1.5, 0), .2, 18, 9, .05), wd), (lathe([(.22, 7.2), (.62, 7.7), (.34, 8.3), (.7, 9.0), (.3, 9.6)], 12), gd), (cyl((0, -10.2, 0), .32, .9, 9, .12), gd), (loft([(1.75 * math.sin(a), 11.6 - 1.75 * math.cos(a), 0, .42 * math.sin(math.pi * min(1, (a + .3) / 5.4)) + .05, .26 * math.sin(math.pi * min(1, (a + .3) / 5.4)) + .04) for a in np.linspace(-.1, 4.6, 20)], 8, 1, (.1, .2), ref=(0, 0, 1)), gd)]
    put(m, 'weapon', st); m.bone('rune', 'chest', (0, -9.6, 0)); red = glow(0xff4a50, base=0x701820); m.add('rune', ring(4.2, .07, 40, 4).rot(90, 0, 0).mv(0, -9.6, 0), red); m.add('rune', ring(3.4, .05, 40, 4).rot(90, 0, 0).mv(0, -9.6, 0), red)
    for i in range(8): a = i * math.pi / 4; m.add('rune', box((3.8 * math.cos(a), -9.6, 3.8 * math.sin(a)), (.5, .04, .5), .01).rot(0, 45 * i + 20, 0, about=(3.8 * math.cos(a), -9.6, 3.8 * math.sin(a))), red)
    m.bone('pod', 'body'); return m
devola, popola = lambda: twin('ally_devola', False), lambda: twin('ally_popola', True)

def kaine():
    m = Human('ally_kaine', Body()); b = m.b; sk = skin(0xf3dcd2); bl = cloth(0x4a78b0, .5, .5, ff=(1.6, .12), tint=0xa8c8e8); bk = cloth(0x1c1a20, .4, .4); lth = leather(0x201d22, .6, .2); bd = bandage()
    m.head(face(0xf3dcd2, eye=0x8a9ab8, brow=0xa8a4ac, lip=0xc07a78, mood=1.0), 0xf3dcd2); hm = hair(0xdcdce6, 0x8e8c9e, 0xffffff); hairdo(m, hm, ((-48, 3.6, .6, .1, -10), (-28, 1.7, .56, .15, 0), (-10, 1.25, .54, .15, 10), (8, 1.15, .54, .15, 20), (26, 1.4, .56, .15, 28), (46, 3.4, .6, .1, 38)), ((68, 3.0, .75, -.1),), ((120, 1.4, 1.0, -.2), (150, 1.2, 1.05, -.2), (180, 1.1, 1.1, -.2), (210, 1.2, 1.05, -.2), (240, 1.4, 1.0, -.2)), dyn=False)
    m.bone('longhair', 'head', (0, -4.6, 2.2)); 
    for q in (-1, 1): braid(m, f'plait{q}'.replace('-', 'm'), 'longhair', [(q * .9, -4.6, 2.2), (q * 1.6, -2.4, 3.1), (q * 1.4, -.2, 3.4), (q * .3, .9, 3.3)], .46, hm, bk, 7, dyn=HR(180, .14, .6))
    wf = cloth(0xf4f2f6, .1); 
    for i in range(6): a = i * 1.047; m.add('head', ball((1.95 + .1 * math.cos(a), -6.0 + .42 * math.sin(a), -.9 + .42 * math.cos(a)), (.14, .3, .3), 7, 4), wf)
    m.add('head', ball((2.12, -6.0, -.9), (.16, .18, .18), 7, 4), flat(0xe8d060))
    m.torso(sk, 1.08, sk); m.arm({'right': sk, 'left': bd}, {'right': sk, 'left': bd}, {'right': sk, 'left': lth}); m.leg({'right': sk, 'left': bd}, {'right': sk, 'left': deco(bd, lambda c, r: mix(r, rgb(0x6a4438), .85 * (np.abs(((c.P[:, 1] * .85) % 1) - .5) < .2) * (c.P[:, 1] > 16.5)))}, lth, 1.6)
    # negligee: cups, open midriff, lace trims, asymmetric hem
    for q in (1, -1): m.add('chest', ball((q * 1.0, .95, -1.0), (1.12, 1.08, 1.02), 12, 7), deco(bl, lambda c, r: mix(r, rgb(0x1c1a20), (c.P[:, 1] < .15) * .9))); m.add('chest', loft([(q * 1.1, 0, -1.5, .12, .06), (q * 1.4, -.9, -.95, .12, .06), (q * 1.25, -1.35, 0, .12, .06), (q * .9, -.6, 1.2, .12, .06)], 6, 3, ref=(1, 0, 0)), lth)
    m.shell('chest', [(.6, .08), (2.2, .1), (4.4, .1)], deco(bl, seams((.2, .8), (), a=.3), filigree(0x1c1a20, 1.5, 4, .5, 1.6, .1)), 20, arc=(24, 336)); m.add('chest', ball((0, 1.5, -1.62), (.3, .24, .14), 7, 5), bk); lc_ = hem(0x1c1a20, .5, .95)
    add_panels(m, 'torso', [(0, 3.7, .05, 1.74, 1.15, 1.1), (0, 6.0, .05, 2.4, 1.6, 1.8), (0, 8.4, .1, 3.0, 2.2, 2.6), (0, 10.0, .15, 3.4, 2.6, 3.0)], ((16, 90), (90, 180), (180, 270), (270, 344)), deco(bl, lc_, filigree(0x1c1a20, 8.4, 9.6, .5, 2, .1)), cloth(0x8ab0d8), wave=lambda a, v: 1 + .08 * v * np.cos(np.radians(a) * 9), hems=(-.8, .8, 1.0, -.4)); m.shell('torso', [(6.6, .06), (8, .1), (9.2, .12)], cloth(0xe8e4ea, .2), 18, cap=(0, .4))
    for i, y in enumerate((11.2, 12.3)): m.lg('Leg', [(y - .2, 1.18), (y - .2, 1.3), (y + .2, 1.28), (y + .2, 1.14)], lth, 14, 1, sides=('right',)); 
    for y in (17.2, 18.6, 20.0): m.lg('Shin', [(y - .22, .7), (y - .22, .98), (y + .22, .96), (y + .22, .7)], lth, 13, 1, sides=('left',))
    m.sl('Forearm', [(3.9, .7), (3.9, .76), (6.2, .78), (8.2, .55)], deco(bl, seams((), (.5,)), hem(0x1c1a20, .3)), 12, 2, sides=('left',)); m.sl('Forearm', [(7.4, .52), (7.4, .62), (7.8, .62), (7.8, .5)], lth, 11, 1, sides=('right',)); m.add('torso', loft([(2.3, 5.4, .3, .3, .1), (2.9, 7, .8, .36, .08), (3.1, 10, 1.2, .3, .06)], 7, 2), bk)
    m.add('chest', loft([(0, -2.75, .25, .84, .84), (0, -2.35, .25, .88, .88)], 14, 1), bk)
    def saw(s=1):
        n = 9; top = [(z, -.55 - .55 * (i % 2)) for i, z in enumerate(np.linspace(-2.2, -15.5, n * 2))]; ply = [(z, y) for z, y in top] + [(-17.2, .4), (-15.4, .95), (-2.2, .85)]
        P = plate([(p[0], p[1]) for p in ply], .22, .06).rot(0, 90, 0).rot(0, 0, 0); P = P if P.V[:, 2].min() < -10 else P.scl(1, 1, -1); return [(P, deco(metal(0x3c3a40, .8, .08, .3, .5, edge=.3, edgec=0xc8c4c8), lambda c, r: mix(r, rgb(0x6a3028), .5 * sst(.55, .7, c.n(1.2))))), (box((0, 0, -1.9), (.5, 1.9, .7), .14), metal(0x6a5a44)), (cyl((0, 0, .8), .24, 5.0, 8, .06, 'z'), leather(0x2a2224, .4, .5)), (cyl((0, 0, 3.4), .36, .5, 8, .1, 'z'), metal(0x6a5a44))]
    ally_weapon(m, 'sword', saw(), trail=((0, 3, 0), (0, 17, 0))); ally_weapon(m, 'sword2', saw(), trail=((0, 3, 0), (0, 17, 0)), rest=(.3, 0, 0), parent='leftForearm', side=1); m.bone('great', 'weapon', tuple(m.B['weapon']['pivot']), solo=True); m.bone('pod', 'body'); return m

def nier(name, father=False, shadow=False):
    m = Human(name, Body(male=True, broad=1.22 if father else 1.0)); b = m.b; SK_ = 0x1a171c if shadow else (0xd8a888 if father else 0xeacdb8); lth = leather(0x17151a if shadow else 0x4a3426, .5, .45); bk = cloth(0x141218 if shadow else 0x26242c, .5, .5); gd = 0xc8b070; mt = metal(0x6a6460 if not shadow else 0x3a3640, .6)
    gl = (lambda c, r: (mix(r, rgb(0xf0e8c0), q := .9 * line(np.abs(fbm(c.P * (.5, .34, .5) + 2.2, 4, 2) - .5), .022)), q[:, None] * rgb(0xe8d890))) if shadow else None
    dk = lambda f: deco(f, gl) if shadow else f; mu = dk(muscle(SK_, .8 if not shadow else .5, father)); s0 = dk(skin(SK_)); hc = (0xeceaf0, 0x8a8898) if not father else (0xe4e0dc, 0x8a847e)
    ep = lambda c, r: mix(r, rgb(0x141216), (c.N[:, 2] < 0) * np.clip(sst(.56, .5, np.hypot(c.P[:, 0] - .84, (c.P[:, 1] + 5.15) * 1.15)) + line(c.P[:, 1] + 5.75 - .45 * c.P[:, 0], .1), 0, 1))
    fx = (lambda c, r: (mix(r, rgb(0xffe8a0), q := sst(.3, .1, np.hypot((np.abs(c.P[:, 0]) - .84) * .8, (c.P[:, 1] + 5.15) * 1.6)) * (c.N[:, 2] < 0)), q[:, None] * rgb(0xffe0a0))) if shadow else ep
    fc = face(SK_, eye=0x7a8a90, brow=0xb8b0a8, lash=0x1a1416, lip=0x9a6458 if not shadow else 0x2a2428, mood=1.4, extra=fx); m.head(fc, SK_, jaw=1.08 if father else 1.03); hm = hair(*hc, 0xffffff)
    if father: hairdo(m, hm, ((-50, 4.4, .65, .4, -14), (-34, 2.8, .55, .4, -10), (40, 2.6, .55, .5, -2), (54, 4.6, .65, .5, 4)), ((72, 5.0, .85, .8), (94, 6.0, .95, 1.0)), ((118, 7, 1.1, 1.3), (146, 8, 1.2, 1.5), (174, 8.4, 1.25, 1.5), (202, 8, 1.2, 1.5), (232, 7, 1.1, 1.3)), wavy=.4, flare=.12, bone='longhair_')
    else:
        hairdo(m, hm, ((-48, 3.0, .6, .3, -20), (-30, 1.7, .55, .35, -12), (-12, 1.0, .5, .3, -6), (12, 1.5, .56, .3, 4), (30, 2.2, .6, .35, 14), (48, 3.4, .62, .3, 24)), ((70, 3.0, .8, .5),), ((115, 2.2, 1.0, .5), (145, 2.0, 1.05, .5), (180, 1.8, 1.1, .5), (215, 2.0, 1.05, .5), (245, 2.2, 1.0, .5)), dyn=False); braid(m, 'plait', 'head', [(0, -4.6, 2.3), (.2, -1.5, 3.0), (.3, 3, 3.0), (.3, 8.5, 3.2)], .62, hm, lth, 11, dyn=HR(180, .1, 1.0))
    m.bone('longhair', 'head', (0, -5, 1.6)); m.torso(mu if father or shadow else bk, lower=bk); m.leg(bk, lth, lth); m.trousers(bk, 1.22, 19.4)
    if father:
        m.arm(mu, {'right': dk(bandage(0x9a8a70 if not shadow else 0x2a262c)), 'left': dk(bandage(0x9a8a70 if not shadow else 0x2a262c))}, {'right': s0, 'left': lth}); x = b.shx
        m.add('leftArm', loft([(x - .9, -2.7, 0, .7, .8), (x + .1, -2.3, 0, 1.7, 1.9), (x + .55, -.8, 0, 2.05, 2.25), (x + .7, 1.0, 0, 1.75, 1.95), (x + .65, 1.5, 0, 1.8, 2.0)], 16, 2, (.2, 0)), deco(mt, filigree(0xd8d0c0, -3, 1.6, .8, 1.3, .13), hem(0xb8b0a0, .22))); m.add('chest', loft([(1.2, -3.6, .3, 1.7, 1.5), (1.7, -2.4, .2, 1.9, 1.7), (2.2, -1.3, .1, 1.7, 1.6)], 14, 2, arc=(-20, 200)), deco(mt, filigree(0xd8d0c0, -4, 0, .8, 1.3, .13)))
        for s in (((-2.7, .8, 1.5), (-2.4, -1.2, 0), (-1.6, .8, -2.0), (.4, 3.2, -1.95), (2.2, 4.8, -1.2), (2.3, 4.9, 1.2)), ((2.6, .8, 1.5), (2.2, -1.2, 0), (1.5, .8, -2.05), (-.4, 3.2, -2.0), (-2.2, 4.8, -1.2), (-2.3, 4.9, 1.2))): m.add('chest', loft([(*p, .3, .1) for p in s], 6, 4, ref=(0, 1, .4)), lth)
        m.add('chest', ball((0, 2.7, -2.12), (.5, .5, .16), 10, 5), metal(0xa89468)); m.sl('Forearm', [(6.0, .8), (6.0, 1.05), (7.2, .95), (7.2, .75)], lth, 12, 1)
    else:
        m.arm({'right': s0, 'left': bk}, {'right': s0, 'left': bk}, {'right': lth, 'left': lth}); m.sleeves(bk, 1.2, 1.1, sides=('left',)); vs = cloth(0x141218 if shadow else 0x2c2a34, .5, .5)
        m.shell('chest', [(-1.2, .06), (0, .14), (1.6, .2), (3.2, .2), (4.8, .2)], dk(deco(vs, seams((.5,), (), (.8, .76, .66), .8, .1), hem(gd, .14, .7), filigree(gd, -1, 1.2, .5, 1.5, .1))), 20, arc=(16, 344)); m.collar(deco(cloth(0xd8d0c0 if not shadow else 0x26222a, .5, .3), hem(0x6a6458, .16)), [(-.4, 2.5, 2.1, 1.9), (-1.6, 2.5, 2.1, 2.0), (-2.7, 2.2, 1.9, 1.95)], (30, 330), lining=bk)
        m.sl('Forearm', [(4.7, .8), (4.7, .9), (7.7, .68), (7.8, .5)], deco(lth, seams((), (.6, 1.3, 2.0, 2.6), (.7, .64, .5), .6)), 12, 1, sides=('right',)); m.sl('Arm', [(.4, 1.0), (.4, 1.12), (1.1, 1.08), (1.1, .95)], lth, 12, 1, sides=('right',)); m.add('chest', loft([(-2.4, -.7, 1.4, .28, .1), (-2.1, -1.4, 0, .28, .1), (-1.6, .3, -1.95, .3, .1), (0, 2.2, -2.0, .3, .1), (1.9, 4.2, -1.5, .3, .1), (2.4, 4.4, .6, .28, .1)], 6, 4, ref=(0, 1, .4)), lth)
    m.belt('torso', 5.6, .8, .3, lth, metal(0xa89468)); m.belt('torso', 6.8, .5, .34, lth, metal(0xa89468), 8); wc = cloth(0xcfc6b4 if not shadow else 0x1c1a22, .6, .3, ff=(1.4, .12))
    cuts = ((-32, 32), (60, 128), (128, 180), (180, 232), (232, 300)); add_panels(m, 'torso', [(0, 5.8, 0, 2.7, 1.75, 1.75), (0, 8.4, 0, 3.0, 2.1, 2.3), (0, 13, .4, 3.4, 2.4, 3.1), (0, 16.5, .8, 3.7, 2.7, 3.8)], cuts, dk(deco(bk if father else wc, hem(gd, .18, .8, .15), filigree(gd, 13, 16.5, .5, 1.2, .1))), bk, wave=lambda a, v: 1 + .07 * v * np.cos(np.radians(a) * 7), hems=(-1.5, -2.5, 1.0, .4, -3.0))
    m.boots(lth, 17.0, 1.3, .8, straps=(18.8, 20.6)); m.lg('Shin', [(14.6, 1.1), (14.7, 1.28, 1.42, 1.15), (16.4, 1.25, 1.36, 1.12), (16.5, 1.05)], mt, 12, 1)
    bc = 0x2a2630 if shadow else 0xb8b4b0; sd = katana(15.5, .8, .2, bc, edge=0xe8e8f0, hilt=0x2a2024, wrap=0xa89468, guard=0xa89468); gs = greatsword(23, bc, 0x5a3a30 if not shadow else 0x100e14, trim=0xa89468); ally_weapon(m, 'sword', sd, trail=((0, 3, 0), (0, 16, 0))); ally_weapon(m, 'great', gs, trail=((0, 6, 0), (0, 22, 0))); m.bone('sword2', 'leftForearm', (b.shx, b.wri + .95, 0), solo=True)
    if father or shadow: put(m, 'weapon', gs if father else sd) if shadow else None
    if shadow:                                                          # black-and-gold script wings / aura plates of the Shadowlord
        for q in (1, -1):
            for i, (L, r) in enumerate(((13, 30), (11, 58), (8.5, 86))):
                nm = f'wing{"L" if q > 0 else "R"}{i}'; m.bone(nm, 'chest', (q * 1.0, 0, 1.8), dyn=(.1, .84, .8, .5, 0, 90 * q)); g = lock([(q * 1.0, 0, 1.8), (q * (1 + L * .35 * math.sin(math.radians(r))), -L * .4 * math.cos(math.radians(r)), 3.2), (q * (1 + L * .8 * math.sin(math.radians(r))), -L * .75 * math.cos(math.radians(r)), 3.8), (q * (1 + L * math.sin(math.radians(r + 12))), -L * math.cos(math.radians(r + 12)), 3.4)], 1.5, .22, 6, 4, ref=(0, 0, 1)); m.add(nm, g, dk(cloth(0x100e14, .4, .4)))
    m.bone('pod', 'body'); return m
brother, father, sl_b, sl_f = lambda: nier('ally_nier_brother'), lambda: nier('ally_nier_father', True), lambda: nier('ally_shadowlord_brother', False, True), lambda: nier('ally_shadowlord_father', True, True)

def fmask(m, bone, g0=0x8a6a48, tilt=0, mv=(0, 0, 0), s=1.0):
    """Facade mask: tall wooden box with a stepped crown, red eyes in white rings and white teeth."""
    w = 2.35; pl = plate([(-w, 4.4), (w, 4.4), (w * 1.05, -4.6), (w * .45, -4.6), (w * .4, -2.6), (-w * .35, -2.6), (-w * .4, -5.6), (-w * 1.05, -5.6)], 4.4, .16, split=True)
    def pt(c, r):
        X, Y = c.P[:, 0] - mv[0], c.P[:, 1] - mv[1]; fr = c.N[:, 2] < -.5; d = np.hypot(np.abs(X) - 1.15 * s, (Y + .3 * s) * .85) / s; r = mix(r, rgb(0xf2ece0), fr * sst(.92, .84, d)); r = mix(r, rgb(0x2a1a14), fr * line(d - .9, .07)); r = mix(r, rgb(0xc8201c), fr * sst(.56, .48, d))
        for y in (1.5, 2.4, 3.3): r = mix(r, rgb(0xf2ece0), fr * (np.abs(Y - y * s) < .26 * s) * (np.abs(X) > .3 * s) * (np.abs(X) < 1.7 * s))
        return mix(r, rgb(0xf2ece0), .85 * fr * line(X, .1 * s) * (Y < -1 * s)), (fr * sst(.5, .3, d))[:, None] * rgb(0xff2018) * .8
    wood = deco(leather(g0, .3, .6), lambda c, r: r * (1 + .3 * (fbm(np.c_[c.u * 3, c.v * .25, c.uid], 3, 2) - .5))[:, None], pt); m.add(bone, pl.scl(s).rot(tilt, 0, 0).mv(*mv), wood)
def fyra():
    m = Human('ally_fyra', Body()); b = m.b; sk = skin(0xeed2cc); wh = cloth(0xece8ec, .6, .3, ff=(1.1, .12)); gr = cloth(0x6a687e, .55, .4); gs = scales(0xc79a3a)
    m.head(face(0xeed2cc, eye=0x6a6aa0), 0xeed2cc, nose=0); fmask(m, 'head', mv=(0, -6.6, .1), s=.98); m.add('head', loft([(0, -7.0, .9, 1.6, .6, 2.2), (0, -5, .7, 2.4, .8, 2.7), (0, -3, .5, 2.4, 1.6, 2.6), (0, -1.5, .3, 2.7, 1.9, 2.4)], 18, 2, (.3, 0), arc=(50, 310)), gr)
    m.torso(wh, .95, wh); m.arm(sk, sk, sk); m.leg(sk, sk, sk, bare=True); C = [(0, -2.4, .2, 1.5, 1.3, 1.4), (0, -1.3, .15, 2.9, 1.9, 1.9), (0, .5, .1, 4.1, 2.5, 2.5), (0, 3.4, .1, 4.7, 2.9, 2.9), (0, 5.6, .1, 4.9, 3.1, 3.1)]
    trim = lambda c, r: mix(r, np.asarray(scales()(c, r)), (c.h - c.v < 1.35) | (np.abs(c.u - c.w * .5) < .7)); add_panels(m, 'chest', C, ((-52, 52), (52, 128), (128, 232), (232, 308)), deco(wh, trim), gr, 'cape', wave=lambda a, v: 1 + .05 * v * np.cos(np.radians(a) * 7), hems=(-1.8, .6, 1.4, .6), n=8, dyn=lambda az: (.14, .78, 1.0, .6, .3, az))
    for i, (az, r) in enumerate(((60, 5), (90, 5), (120, 4.6), (240, 4.6), (270, 5), (300, 5))): a = math.radians(az); bells(m, 'cape1' if az < 180 else 'cape3', [(math.sin(a) * 5.0, 6.7, -math.cos(a) * 3.2)])
    add_panels(m, 'torso', [(0, 4.2, .05, 1.9, 1.35, 1.3), (0, 7, .05, 2.8, 2.0, 2.3), (0, 12, .2, 3.6, 2.8, 3.4), (0, 18, .6, 4.6, 3.6, 4.8)], ((-30, 40), (40, 110), (110, 180), (180, 250), (250, 330)), deco(wh, lambda c, r: mix(r, np.asarray(scales(f=1.1)(c, r)), 1.0 * (c.h - c.v < 3.6))), gr, wave=lambda a, v: 1 + .09 * v * np.cos(np.radians(a) * 8), hems=(-1.5, 0, .8, .8, 0)); m.belt('torso', 4.6, .9, .3, deco(cloth(0x8a7030), scales(f=2.2)))
    for i, az in enumerate((5, 75, 145, 215, 290)): a = math.radians(az); bells(m, f'sk{i}', [(math.sin(a) * 4.6, 18.8, .6 - math.cos(a) * (3.7 if abs(az - 180) > 90 else 4.8))], .3)
    m.bone('weapon', 'rightForearm', (-b.shx, b.wri + .95, 0), (-10, 0, 0), solo=True); put(m, 'weapon', [(tube([(0, 1.5, 0), (0, -2, .1), (0, -5, .5)], .1, 5, 2), cloth(0x6a9a5a))] + [(lock([(0, -5, .5), (math.cos(a) * 1.1, -6.6, .5 + math.sin(a) * 1.1), (math.cos(a) * 2.0, -6.4, .5 + math.sin(a) * 2.0)], .5, .08, 5, 2, ref=(-math.sin(a), 0, math.cos(a))), cloth(0xf4f2f0, .1)) for a in np.linspace(0, 5.24, 6)]); 
    for n_ in ('sword', 'great'): m.bone(n_, 'weapon', tuple(m.B['weapon']['pivot']), solo=True)
    m.bone('pod', 'body'); return m
def facade():
    m = Human('ally_king_of_facade', Body(male=True, broad=.95)); b = m.b; sk = skin(0xd8b0a0); bk = cloth(0x2c2a36, .6, .4, ff=(1.6, .12)); mt = metal(0x7a625a, .6, edgec=0xc8b8a8)
    m.head(face(0xd8b0a0, eye=0x5a78a8, brow=0x2a2430, mood=1.3), 0xd8b0a0); hm = hair(0x342e44, 0x18141f, 0x8a80a8); hairdo(m, hm, ((-46, 3.2, .65, 0, 0), (-26, 1.6, .6, .05, 10), (-6, 1.2, .56, .05, 20), (14, 1.2, .56, .05, 30), (34, 1.7, .6, .05, 38), (52, 3.4, .65, 0, 48)), ((70, 4.6, .8, 0), (92, 4.6, .9, 0)), ((120, 4.4, 1.05, 0), (150, 4.4, 1.1, 0), (180, 4.4, 1.1, 0), (210, 4.4, 1.1, 0), (240, 4.4, 1.05, 0)), dyn=False, flare=0)
    fmask(m, 'head', 0x7a5a44, 14, (0, -9.6, .6), .72); m.torso(bk, lower=bk); m.arm(sk, sk, sk); m.leg(sk, sk, sk, bare=True); C = [(0, -3.6, .3, 2.0, 1.9, 1.9), (0, -2.6, .3, 2.0, 1.8, 1.9), (0, -1.6, .2, 2.7, 2.0, 2.0), (0, .4, .1, 4.3, 2.7, 2.6), (0, 3.2, .1, 4.9, 3.1, 3.0)]
    m.collar(deco(bk, scales(f=2.0)), [(-1.7, 1.9, 1.7, 1.7), (-2.6, 2.1, 2.0, 2.0), (-3.5, 2.45, 2.35, 2.35)], (26, 334)); m.add('chest', loft([(0, -2.3, .1, 1.7, 1.7, 1.7), (0, -1.5, 0, 2.5, 2.4, 2.1), (0, -.5, 0, 2.7, 2.5, 2.2), (0, .3, 0, 2.3, 2.1, 1.9)], 18, 2, (.2, .2), wave=lambda a, v: 1 + .06 * np.sin(np.radians(a) * 3 + v * 8)), bk)
    add_panels(m, 'chest', C[2:], ((-64, 40), (40, 128), (128, 232), (232, 296)), deco(bk, lambda c, r: mix(r, np.asarray(scales(f=1.7)(c, r)), 1.0 * (c.h - c.v < 1.25))), cloth(0x4a3a50), 'cape', wave=lambda a, v: 1 + .05 * v * np.cos(np.radians(a) * 7), hems=(-.6, 1.2, 1.6, 1.2), n=8, dyn=lambda az: (.14, .78, 1.0, .6, .3, az))
    pleat = lambda a, v: 1 + .08 * v * np.cos(np.radians(a) * 14); add_panels(m, 'torso', [(0, 4.2, 0, 2.25, 1.45, 1.4), (0, 7, 0, 3.1, 2.3, 2.4), (0, 12, .2, 4.3, 3.6, 3.8), (0, 17.6, .5, 5.2, 4.6, 5.0)], ((-36, 36), (36, 108), (108, 180), (180, 252), (252, 324)), deco(bk, lambda c, r: mix(r, np.asarray(scales(f=1.25)(c, r)), 1.0 * (c.h - c.v < 5.4) * (c.h - c.v > .3))), cloth(0x3a3444), wave=pleat, n=9); m.belt('torso', 4.8, .8, .3, deco(cloth(0x8a7030), scales(f=2.2)))
    for i in range(5):
        for da in (-20, 15): a = math.radians(i * 72 + da); bells(m, f'sk{i}', [(math.sin(a) * 5.2, 18.3, .5 - math.cos(a) * 4.8)], .3)
    for q in (40, 80, 120): 
        for s in (1, -1): a = math.radians(q * s); bells(m, 'cape1' if s > 0 else 'cape3', [(math.sin(a) * 4.95, 5.0, -math.cos(a) * 3.1)], .24)
    ally_weapon(m, 'own', spear(28, 7, shaft=0x4a3a3a, blade_c=0x8a6a62, trim=0xb08a4a) + [(blade([(14, -.5, .5, .2), (16, -.9, .9, .2), (20, 0, .02, .02)], 1.2) if False else blade([(-0, -.5, .5, .2), (-2, -.9, .9, .2), (-6, 0, .02, .02)], 1.2).rot(0, 180, 0).mv(0, 0, 10.5), mt)], trail=((0, 13, 0), (0, 24, 0)))
    m.bone('pod', 'body'); return m

def child(name): return Human(name, Body(child=True))
def headbig(m, k=1.36):
    """Child proportions: enlarge everything on the head around the neck, then shrink the whole body."""
    hs = {n for n in m.B if n == 'head' or (lambda q: any(p == 'head' for p in q))((lambda n: [n] + (lambda f, n: f(f, n))(lambda f, n: [m.B[n]['parent']] + f(f, m.B[n]['parent']) if m.B[n]['parent'] else [], n))(n))}; a = np.array((0, -2.4, .2)); out = []
    for b, g, mt in m.parts:
        if b in hs: u = getattr(g, 'up', 0); g = g.copy(); g.V = (g.V - a) * k + a; g.up = u; mt = _unscale(mt, a, k)
        out.append((b, g, mt))
    m.parts = out
    for n in hs - {'head'}: m.B[n]['pivot'] = (m.B[n]['pivot'] - a) * k + a
    return m
def _unscale(mt, a, k):
    def f(c): P = c.P; c.P = (P - a) / k + a; r = mt(c); c.P = P; return r
    f.ao = getattr(mt, 'ao', .42); return f
def yonah():
    m = child('ally_yonah'); b = m.b; sk = skin(0xf6dcd8); wh = cloth(0xf0eef2, .4, .3); tl = cloth(0x3a6478, .45, .4)
    m.head(face(0xf6dcd8, eye=0x6a9ac8, brow=0xb8b4bc, lip=0xd08a88, mood=-.9, eh=.42, ew=.56), 0xf6dcd8); hm = hair(0xe6e4ec, 0xa09cb0, 0xffffff); bob(m, hm, 1.4, .3, .5, .3)
    m.add('head', loft([(0, -8.35, .3, .6, .6, .9), (0, -7.8, .3, 1.75, 1.7, 2.2), (0, -6.8, .3, 2.3, 2.2, 2.65), (0, -6.2, .25, 2.36, 2.3, 2.7)], 18, 2, (.1, 0), wave=lambda a, v: 1 + .02 * np.sin(np.radians(a) * 7)), deco(tl, hem(0x8ab0c0, .16, .8), filigree(0x7aa4b8, -8.4, -6.2, .5, 1.8, .1))); m.bone('kerch', 'head', (0, -6.2, 2.5), dyn=HR(180, .14, .8))
    for q in (1, -1): m.add('kerch', loft([(0, -6.2, 2.7, .3, .1), (q * .6, -4.6, 3.3, .55, .08), (q * .9, -3.0, 3.5, .2, .05)], 7, 2, ref=(0, 0, 1)), tl)
    m.torso(wh, lower=wh); m.arm(sk, sk, sk); m.leg(sk, sk, tl, bare=True); m.shell('chest', [(-.6, .12, .1, .1), (.4, .3), (2.4, .42), (4.6, .6)], wh, 18, wave=lambda a, v: 1 + .03 * np.cos(np.radians(a) * 11)); m.add('chest', loft([(0, -.95, .05, 2.75, 1.4, 1.35), (0, -.35, .05, 3.0, 1.65, 1.55), (0, .3, .05, 2.95, 1.8, 1.65)], 20, 2, wave=lambda a, v: 1 + .05 * np.cos(np.radians(a) * 13)), deco(tl, hem(0xe8f0f4, .16)))
    m.add('chest', loft([(-1.2, -.2, -1.85, .1, .4), (-.6, -.35, -2.0, .14, .32), (0, -.3, -2.0, .16, .16), (.6, -.35, -2.0, .14, .32), (1.2, -.2, -1.85, .1, .4)], 7, 2, ref=(0, 1, 0)), tl)
    for q in (1, -1): m.add('chest', tube([(q * .1, -.2, -2.05), (q * .4, 1.4, -2.2), (q * .5, 2.8, -2.2)], [.12, .1, .05], 5, 2), tl); m.add('rightArm' if q < 0 else 'leftArm', loft([(q * b.shx, -1.0, 0, .5, .6), (q * b.shx, -.3, 0, 1.0, 1.05), (q * b.shx, .9, 0, .98, 1.0)], 12, 2, (.3, 0), wave=lambda a, v: 1 + .06 * v * np.cos(np.radians(a) * 8)), deco(wh, hem(0x3a6478, .2)))
    add_panels(m, 'torso', [(0, 4.2, .05, 2.2, 1.6, 1.6), (0, 7, .05, 2.9, 2.1, 2.3), (0, 10.4, .1, 3.5, 2.7, 3.0)], ((-60, 60), (60, 180), (180, 300)), wh, wh, wave=lambda a, v: 1 + .06 * v * np.cos(np.radians(a) * 9), n=8); m.shell('torso', [(7, .1), (8.4, .2), (9.3, .2)], tl, 18, cap=(0, .4)); m.lg('Leg', [(7.8, 1.3), (9.2, 1.38), (10.4, 1.4)], tl, 13, 1, (.3, 0))
    m.lg('Shin', [(20.9, .55), (20.9, .64), (21.3, .62), (21.3, .5)], tl, 11, 1); m.sl('Forearm', [(7.2, .5), (7.2, .6), (7.6, .58), (7.6, .45)], tl, 10, 1); m.bone('weapon', 'rightForearm', (-b.shx, b.wri + .95, 0), solo=True); m.bone('pod', 'body'); return headbig(m).shrink(.74)
def halua():
    m = child('ally_halua'); b = m.b; sk = skin(0xe9dcd0); gr = cloth(0x7fa596, .45, .35, ff=(1.2, .14)); m.head(face(0xe9dcd0, eye=0x4a4a44, brow=0x5a4c40, lip=0xb88a80, mood=-1.0, eh=.38), 0xe9dcd0); hm = hair(0x6e5c4a, 0x3a2e24, 0xb8a48c)
    hairdo(m, hm, ((-46, 2.4, .62, 0, -20), (-28, 1.4, .6, .05, -14), (-8, .8, .55, .05, -8), (14, 1.0, .58, .05, -4), (34, 1.8, .62, .05, 0), (52, 2.8, .62, 0, 6)), ((68, 3.4, .8, -.1), (90, 3.3, .9, -.1)), ((116, 3.0, 1.0, 0), (144, 2.8, 1.05, 0), (172, 2.8, 1.1, 0), (200, 2.8, 1.05, 0), (232, 3.0, 1.0, 0)), dyn=False, flare=0)
    m.torso(gr, lower=gr); m.arm(sk, sk, sk); m.leg(sk, sk, sk, bare=True); m.shell('chest', [(-.95, .06), (0, .16), (2.4, .3), (4.6, .42)], deco(gr, seams((.5,), (), a=.3)), 18); m.add('torso', loft([(0, 4.2, .05, 2.05, 1.5, 1.5), (0, 6.4, .05, 2.55, 1.85, 2.0), (0, 8.0, .08, 2.85, 2.1, 2.35)], 20, 2, wave=lambda a, v: 1 + .05 * v * np.cos(np.radians(a) * 8)), deco(gr, hem(0x4a6a60, .14, .7, .1))); m.lg('Leg', [(7.6, 1.35), (9.6, 1.5), (11.4, 1.55)], deco(gr, hem(0x4a6a60, .14, .7, .1)), 14, 2, (.3, 0), wave=lambda a, v: 1 + .05 * v * np.cos(np.radians(a) * 6))
    m.add('chest', loft([(-.9, -.6, -1.45, .08, .3), (0, -.55, -1.6, .14, .14), (.9, -.6, -1.45, .08, .3)], 7, 2, ref=(0, 1, 0)), gr); m.add('chest', loft([(0, -1.5, .1, 1.3, 1.1, 1.2), (0, -.9, .1, 1.7, 1.3, 1.4)], 14, 1), cloth(0xc8d8d0, .3))
    q = glow(0xd8c878, base=0x8a7a4a); m.bone('weapon', 'rightForearm', (-b.shx, b.wri + .95, 0), solo=True); m.bone('halo', 'chest', (0, -1, 3.4), dyn=(.1, .84, .5, .4, 0, 180)); m.add('halo', ring(4.2, .06, 40, 4).mv(0, -1, 3.4), q); m.add('halo', ring(3.5, .05, 40, 4).mv(0, -1, 3.4), q)
    for i in range(12): a = i * math.pi / 6; m.add('halo', box((3.85 * math.cos(a), -1 + 3.85 * math.sin(a), 3.4), (.16 + .3 * (i % 2), .3, .05), .02).rot(0, 0, 30 * i + 90, about=(3.85 * math.cos(a), -1 + 3.85 * math.sin(a), 3.4)), q)
    m.bone('pod', 'body'); return headbig(m, 1.28).shrink(.8)
def emil_r():
    m = child('ally_emil_replicant'); b = m.b; sk = skin(0xf4dcd8); pu = cloth(0x6a58a8, .5, .5, tint=0xb0a4e0); dv = cloth(0x3c3658, .5, .4); wh = cloth(0xf2f0f4, .35, .3); gd = 0xc8a860; mt = metal(0x6a9a90, .5, edgec=0xd8e8d8); wd = metal(0x7a5a40, .5, edgec=0xc89a60)
    m.head(face(0xf4dcd8, eye=0x7a8ac8, brow=0x9a98a4, lip=0xd08a88, mood=-.7, eh=.38), 0xf4dcd8); hm = hair(0xb8b6bc, 0x6a6876, 0xffffff); bob(m, hm, 1.1, .3, .4, .3)
    m.torso(wh, lower=pu); m.arm(wh, wh, sk); m.leg(wh, wh, leather(0x4a4468, .7, .1)); m.sleeves(pu, 1.35, 1.2, 1.1, end=7.2); m.sl('Forearm', [(6.9, .5), (7.2, .86), (7.9, .92)], wh, 13, 1, wave=lambda a, v: 1 + .1 * v * np.cos(np.radians(a) * 8)); fz = lambda c, r: mix(r, rgb(0xb8b4c0), .7 * line(((c.v * 1.5) % 1) - .5, .16) * (np.abs(c.P[:, 0]) < .75) * (c.N[:, 2] < 0))
    m.shell('chest', [(-1.2, .04), (0, .1), (2, .12), (4.6, .12)], deco(wh, fz), 18); m.shell('chest', [(-1.0, .16), (0, .24), (2.4, .28), (4.8, .3)], deco(pu, lambda c, r: mix(r, rgb(gd), .9 * (np.minimum(c.u, c.w - c.u) < .16)), hem(gd, .14, .8), filigree(gd, 0, 4, .4, 1.4, .1)), 18, arc=(38, 322)); m.collar(wh, [(-.9, 1.3, 1.15, 1.2), (-2.0, 1.0, .98, 1.0), (-2.9, 1.1, 1.1, 1.1)])
    m.add('chest', loft([(0, -1.9, -.95, .9, .2), (0, -.8, -1.45, .8, .3), (0, .6, -1.75, .5, .15)], 9, 2, (.1, .1), wave=lambda a, v: 1 + .1 * np.sin(np.radians(a) * 5)), wh); add_panels(m, 'torso', [(0, 4.4, .05, 2.05, 1.4, 1.45), (0, 7, .1, 2.8, 2, 2.4), (0, 12.5, .8, 3.0, 2.2, 3.6)], ((92, 172), (188, 268)), deco(pu, hem(gd, .16, .8, .1)), dv, hems=(0, 0)); m.belt('torso', 5.0, .8, .26, dv, metal(gd))
    pf = lambda a, v: 1 + .06 * math.sin(v * 3.1) * np.cos(np.radians(a) * 7); m.lg('Leg', [(7.8, 1.35), (10, 1.65), (13, 1.72), (15.4, 1.3)], pu, 14, 2, (.3, .4), pf); m.lg('Shin', [(15.0, 1.25), (16.2, 1.45), (17.4, .95), (17.6, .82)], pu, 14, 2, (.3, .1), pf); m.boots(leather(0x4a4468, .7, .1), 21.6, 1.02)
    st = [(cyl((0, 0, 0), .19, 17, 8, .05), wd), (ball((0, -8.7, 0), (.5, .5, .5), 9, 6), metal(gd)), (lathe([(.2, 8), (.7, 8.8), (.4, 9.6), (.2, 10)], 10), metal(gd)), (ball((0, 11.2, 0), (.95, 1.2, .95), 6, 4), mt), (ball((0, 11.2, 0), (.5, .5, 1.05), 8, 5), glow(0x70e8d0, base=0x40a090))] + [(lock([(math.cos(a) * .3, 9.6, math.sin(a) * .3), (math.cos(a) * 1.9, 10.4, math.sin(a) * 1.9), (math.cos(a) * 2.2, 12.2, math.sin(a) * 2.2), (math.cos(a) * 1.3, 13.6, math.sin(a) * 1.3)], .36, .22, 6, 2, ref=(-math.sin(a), 0, math.cos(a))), wd) for a in np.linspace(0, 5.24, 6)]
    m.bone('weapon', 'rightForearm', (-b.shx, b.wri + .95, 0), solo=True); put(m, 'weapon', st); m.bone('pod', 'body'); return headbig(m, 1.3).shrink(.84)

def tyrann():
    m = Human('ally_tyrann', Body(male=True, broad=1.05)); b = m.b; B0 = 0x100e10
    def glyph(c):
        """Black shell engraved with golden circuit script."""
        r = c.col(rgb(B0)) * (1 + .8 * spec(c))[:, None]; q = c.P * 1.55; k = np.floor(q); h = np.modf(np.abs(np.sin(k @ np.array((12.9898, 78.233, 37.719))) * 43758.5))[0]; f = q - k; a = np.where(h < .5, f[:, 0] + f[:, 2] - 1 if False else f[:, 1], f[:, 0]); m1 = line(np.modf(a * 2)[0] - .5, .16) * (h > .2); m2 = sst(.38, .52, c.n(.3, 21)); g = np.clip(m1 * m2, 0, 1); col = rgb(0xe8c860); return mix(r, col, g), g[:, None] * col * .85
    glyph.ao = .5; m.head(deco(glyph, lambda c, r: (mix(r, rgb(0xfff0b0), e := (c.N[:, 2] < 0) * sst(.2, .1, np.maximum(np.abs(np.abs(c.P[:, 0]) - .85) - .16, 0) + np.maximum(np.abs(c.P[:, 1] + 5.1) - .06, 0))), e[:, None] * rgb(0xfff0b0))), B0, ears=False); m.torso(glyph, lower=glyph); m.arm(glyph, glyph, glyph, 1.05); m.leg(glyph, glyph, glyph)
    r = np.random.default_rng(5); sh = cloth(0x0c0a0c, .3, .5)
    m.bone('longhair', 'head', (0, -5, 1.6))
    for i, az in enumerate((70, 100, 130, 155, 180, 205, 230, 260, 290)): nm = f'fl{i}'; m.bone(nm, 'longhair', tuple(scalp(az, 5)), dyn=HR(az, .1, 1.0)); m.add(nm, strand(az, 6 + 5 * r.random(), .55, 60, 6, .1, 1.2, 1.05, t=.16, wavy=.5, ph=i), glyph)
    for i in range(16): az = r.random() * 360; a = math.radians(az); y = 5 + 3 * r.random(); nm = f'rag{i}'; m.bone(nm, 'torso', (math.sin(a) * 2.3, y, -math.cos(a) * 1.5), dyn=SK(az)); m.add(nm, lock([(math.sin(a) * 2.2, y, -math.cos(a) * 1.4), (math.sin(a) * 3.1, y + 3, -math.cos(a) * 2.3), (math.sin(a) * 3.6, y + 6 + 3 * r.random(), -math.cos(a) * 2.9)], .7, .12, 5, 2, ref=(-math.sin(a), 0, math.cos(a))), glyph if i % 3 == 0 else sh)
    red = glow(0xff3a28, base=0x801810); m.bone('halo', 'body', (0, 1, 0)); 
    for R, w in ((7.2, .09), (6.2, .05)): m.add('halo', ring(R, w, 56, 4).rot(78, 0, 0).mv(0, 1, 0), red)
    for i in range(14): a = i * math.pi / 7; k = (.5, .9, .3)[i % 3]; m.add('halo', (box((6.7, 0, 0), (.7, .1, .06), .02) + box((6.7, k * .5, 0), (.08, k, .06), .02) + box((6.9, -.3, 0), (.4, .08, .06), .02)).rot(0, 0, math.degrees(a)).rot(78, 0, 0).mv(0, 1, 0), red)
    bl = lambda: [(blade([(-1, -.7, .7, .18), (-6, -.9, .8, .2), (-12, -.5, .9, .16), (-16, .4, .6, .02)], 1.4), glyph), (cyl((0, 0, .8), .24, 4, 7, .05, 'z'), sh)]; ally_weapon(m, 'sword', bl(), trail=((0, 3, 0), (0, 15.5, 0))); ally_weapon(m, 'sword2', bl(), trail=((0, 3, 0), (0, 15.5, 0)), rest=(.3, 0, 0), parent='leftForearm', side=1); m.bone('great', 'weapon', tuple(m.B['weapon']['pivot']), solo=True); m.bone('pod', 'body'); return m
ALL2 = 'resistance anemone jackass devola popola kaine brother father sl_b sl_f fyra facade yonah halua emil_r tyrann'.split()
if __name__ == '__main__':
    for k in sys.argv[1:] or ALL2: build(globals()[k])
