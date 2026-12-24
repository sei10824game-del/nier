"""YoRHa main cast: 2B, 9S, A2."""
from human import *
BK, BK2, WH, GD = 0x1d1b1e, 0x141316, 0xeae8ea, 0xb49a62

def weapons(m, rw, lw=None, great=None, spr=None, back=None, backrot=35, gl='right', rx=20, L=15):
    """Hand weapons (rightWeapon + optional swap weapons that clips scale in) and the floating back weapon with its light ring."""
    b = m.b; hx, hy = -b.shx, b.wri + .95; m.bone('rightWeapon', 'rightForearm', (hx, hy, 0), (rx, 0, 0), solo=True, dyn=TR((0, 0, -3), (0, 0, -L - 1))); m.bone('leftWeapon', 'leftForearm', (-hx, hy, 0), (rx, 0, 0), solo=True); put(m, 'rightWeapon', rw)
    for nm, sd, parts, r in ((('heldGreat', gl, great, 20),) if great else ()) + ((('heldSpear', 'right', spr, 6),) if spr else ()) + ((('leftGreat', 'left', great, 20),) if gl == 'both' else ()):
        sd = 'right' if sd == 'both' else sd; m.bone(nm, sd + 'Forearm', (hx if sd == 'right' else -hx, hy, 0), (r, 0, 0), solo=True, dyn=TR((0, 0, -5), (0, 0, -21))); put(m, nm, parts)
    if back:
        m.bone('backBlade', 'chest', (0, 2.2, 3.2), (0, 0, backrot), solo=True); put(m, 'backBlade', back, (90, 0, 0), (0, -8, 0)); m.add('backBlade', ring(1.9, .07).mv(0, 0, .3), glow(0xffdf9a, base=0x8a7440), local=True)

def boots(m, y0, mat, heel, k=1.05, trim=None):
    """Thigh/knee-high boot shafts over the legs from height y0."""
    return None

def y2b(name='yorha_2b', hairc=0xf0eff2, style='android', dress=BK, eyes=None, visor=True, gold=0x8f8268, wp=True, podc=None):
    m = Human(name, Body(), style, 1024); b = m.b; blk = cloth(dress, .3, .55, tint=0x8c857e); lth = leather(dress, .75, .15); sk = skin(); lace = deco(cloth(dress, .25, .45), filigree(gold, -1.6, .9, .6, 2.6, .12))
    bl = lambda c, r: mix(r, rgb(0x0e0d10) * (1 + 2.2 * sst(.55, .8, c.n(1.4)))[:, None], ((c.P[:, 1] > -5.95) & (c.P[:, 1] < -4.78 - .34 * np.exp(-(c.P[:, 0] / .34) ** 2) + .12 * np.abs(c.P[:, 0])))) if visor else r
    m.head(face(mole=(-.36, -3.62), eye=0x7f98b0, lip=0xc4857c, extra=bl)); 
    if visor: m.add('head', loft([(0, -5.98, .1, 2.0, 2.06, 2.26), (0, -5.4, .1, 2.03, 2.10, 2.24), (0, -4.82, .1, 1.98, 2.06, 2.0)], 22, 2, wave=lambda a, v: 1.0 + .012 * np.sin(np.radians(a) * 9)).map(lambda V: V + np.c_[0 * V[:, 0], .34 * np.exp(-(V[:, 0] / .4) ** 2) * (V[:, 2] < 0) * (V[:, 1] > -5.2), 0 * V[:, 0]]), cloth(0x121114, .35, .5, tint=0x6a645e))
    # hair: parted bob, long bangs swept to her left, chin-length sides with flicked tips
    hm = hair(hairc, 0xa9a6b4, 0xffffff, strands=6.5); m.add('head', cap(1.05, -3.9), hm)
    for az, L, w, fl, cu, el, az0 in [(-34, 1.9, .62, .02, .25, 60, 20), (-14, 1.35, .6, .10, .2, 58, 22), (6, 1.3, .58, .12, .25, 60, 25), (24, 1.7, .6, .08, .3, 62, 30), (42, 2.6, .62, .05, .35, 62, 34), (-52, 2.6, .62, .0, .35, 62, 0)]:
        m.add('head', strand(az, L, w, el, 14, fl, cu, 1.1, az0=az0, t=.2), hm)
    for sd in (1, -1):
        for az, L, w, cu in ((64, 3.3, .72, .1), (82, 3.5, .78, .45), (104, 3.3, .8, .7), (126, 3.0, .8, .8)): m.add('head', strand(az * sd, L, w, 66, 0, .03, cu, 1.09, t=.3), hm)
    m.bone('braid', 'head', (0, -4.6, 2.2), dyn=HR(180, .2, .5))
    for az, L in ((150, 2.5), (172, 2.3), (194, 2.4), (212, 2.6)): m.add('braid', strand(az, L, .85, 62, 0, .05, .8, 1.09, t=.32), hm)
    hb = cloth(0x141316, .2, .6); m.add('head', loft([(2.16 * math.sin(a), -5.62 - 2.62 * math.cos(a), -.05 - .55 * math.cos(a), .2, .42) for a in np.linspace(-1.35, 1.35, 15)], 8, 1, (.1, .1), ref=(0, 0, 1)), hb)
    # torso: collar, keyhole neckline, corset seams
    def key(c, r):
        x, y = c.P[:, 0], c.P[:, 1]; d = np.hypot(x / .78, (y - .28) / .46); k = (c.N[:, 2] < -.1); r = mix(r, rgb(0xf2d8c6) * (1 - .35 * np.exp(-(x / .12) ** 2) * (y > .1))[:, None], k * sst(1.03, .97, d)); r = mix(r, rgb(gold), k * .7 * line(d - 1.1, .07)); return r
    m.torso(deco(lace, key, seams((.32, .68), (), a=.5)), bust=1.0, lower=deco(blk, lambda c, r: mix(r, rgb(WH) * .95, sst(8.0, 8.2, c.P[:, 1]))))
    m.add('chest', loft([(0, -2.95, .24, .82, .82), (0, -2.2, .28, .84, .86), (0, -1.45, .22, 1.12, 1.0)], 14, 2), deco(blk, hem(gold, .1, .5)))
    # arms: puffed juliet shoulders, slim sleeve, feathered cuff, bare wrist, short glove
    x = -b.shx; m.arm(blk, deco(blk, lambda c, r: mix(r, rgb(0xeee4dc), (c.P[:, 1] > 6.35) * 1.0)), lth)
    m.pair('Arm', loft([(x + .55, -1.35, 0, .55, .7), (x + .0, -.95, 0, 1.12, 1.25), (x - .15, -.05, 0, 1.22, 1.35), (x - .05, 1.0, 0, .98, 1.08), (x, 1.75, 0, .72, .76)], 14, 3, (.2, .1), wave=lambda a, v: 1 + .06 * np.cos(np.radians(a) * 6) * math.sin(v * 3.14)), deco(cloth(dress, .5, .8, ff=(2.4, .2), tint=0x9a928a)))
    for i, (yy, r0, r1, L) in enumerate(((5.7, .62, 1.05, 1.1), (6.05, .6, .92, .95))): o, inn = panel([(x, yy, 0, r0, r0), (x, yy + L * .5, 0, (r0 + r1) / 2 * .95, (r0 + r1) / 2 * .95), (x, yy + L, 0, r1, r1)], 180, 540, 20, 1, wave=lambda a, v: 1 + .16 * v * np.cos(np.radians(a) * 7)); m.pair('Forearm', o, blk); m.pair('Forearm', inn, blk)
    m.pair('Forearm', loft([(x, 7.9, 0, .5, .5), (x, 8.45, 0, .46, .5)], 10, 1), lth)
    # legs: bare thigh, sheer stocking, thigh-high heeled boots
    stk = lambda c: mix(skin(0xf2d8c6)(c), rgb(0x2a2426), np.clip(sst(9.6, 9.8, c.P[:, 1]) * (.62 + .3 * sst(.3, 1, np.abs(c.N[:, 0]))) + 1.0 * line(c.P[:, 1] - 9.85, .22), 0, 1))
    m.leg(stk, lth, lth, 1.5); hx = -b.hipx
    m.pair('Leg', loft([(hx, 11.5, 0, 1.2, 1.26), (hx, 11.8, 0, 1.17, 1.22), (hx, 14.2, 0, .92, .98), (hx, b.knee, 0, .87, .93)], 14, 2, (0, .5)), deco(lth, band(0, .28, 0x4a4644, .9), seams((), (.36,), (.5, .47, .42), .5, .05)))
    m.pair('Shin', loft([(hx, b.knee, 0, .86, .92), (hx, 17.3, .15, .96, .9, 1.04), (hx, 19.4, .1, .74, .72, .8), (hx, 21.4, 0, .54, .56)], 14, 3, (.5, .05)), deco(lth, seams((.25, .75), (), (.45, .42, .4), .35, .06)))
    # skirt: petal panels with pale lining and embroidered hems, open slit over her left thigh
    lin = cloth(0xcfc9c4, .3, .3); skm = deco(cloth(dress, .5, .6, ff=(1.5, .1), tint=0x8c857e), filigree(gold, 8.2, 10.9, .8, 1.5, .11), hem(gold, .12, .8, .1)); m.bone('coatFront', 'torso', (0, 5.2, 0)); m.bone('coatBack', 'torso', (0, 5.2, 0))
    S = [(0, 4.9, .05, 1.8, 1.2, 1.3), (0, 6.4, .05, 2.65, 1.75, 2.15), (0, 8.8, .1, 3.5, 2.6, 3.2), (0, 11.0, .2, 4.35, 3.4, 4.1)]; wv = lambda a, v: 1 + .07 * v * np.cos(np.radians(a) * 8)
    add_panels(m, ['coatFront', 'coatFront', 'torso', 'coatBack', 'coatBack', 'torso'], S, ((-60, 8), (52, 74), (74, 128), (128, 182), (182, 238), (238, 300)), skm, lin, wave=wv, hems=(.2, -.6, .5, 1.3, 1.3, .5), names=('skFR', 'skFL', 'skL', 'skBL', 'skBR', 'skR'))
    # back bow with long tails
    m.add('torso', loft([(-1.5, 4.7, 1.7, .5, .12), (-.35, 5.0, 1.5, .28, .16), (0, 5.05, 1.55, .3, .25), (.35, 5.0, 1.5, .28, .16), (1.5, 4.7, 1.7, .5, .12)], 8, 3, ref=(0, 0, 1)), blk)
    for i, sx in enumerate((-1, 1)): m.bone(f'tail{i}', 'torso', (sx * .3, 5.2, 1.6), dyn=HR(180, .1, 1.2)); m.add(f'tail{i}', loft([(sx * .3, 5.1, 1.6, .22, .06), (sx * 1.0, 7.4, 2.8, .5, .07), (sx * 1.5, 10.2, 3.5, .62, .06), (sx * 1.7, 11.6, 3.7, .1, .04)], 7, 3, ref=(sx * -.5, 0, 1)), blk)
    if wp:
        with res(.6): pod(m, None, (-9.5, -4, 3.5), .8, **(podc or {}))
        vc = katana(15, blade_c=0xeceef2, hilt=0xd8d2c6, wrap=0xb8a070, guard=0xc9b27a); weapons(m, vc, great=greatsword(21), back=greatsword(21), gl='both')
    return m

BL = lambda y0=-5.95, y1=-4.72, dip=.34: (lambda c, r: mix(r, rgb(0x0e0d10) * (1 + 2.2 * sst(.55, .8, c.n(1.4)))[:, None], (c.P[:, 1] > y0) & (c.P[:, 1] < y1 - dip * np.exp(-(c.P[:, 0] / .34) ** 2) + .1 * np.abs(c.P[:, 0]))))
def blindfold(m, tails=0, col=0x121114):
    m.add('head', loft([(0, -5.98, .1, 2.0, 2.06, 2.26), (0, -5.4, .1, 2.03, 2.10, 2.24), (0, -4.82, .1, 1.98, 2.06, 2.0)], 22, 2, wave=lambda a, v: 1.0 + .012 * np.sin(np.radians(a) * 9)).map(lambda V: V + np.c_[0 * V[:, 0], .34 * np.exp(-(V[:, 0] / .4) ** 2) * (V[:, 2] < 0) * (V[:, 1] > -5.2), 0 * V[:, 0]]), cloth(col, .35, .5, tint=0x6a645e))
    if tails:
        m.add('head', ball((0, -5.35, 2.3), (.42, .36, .26), 8, 6), cloth(col, .3, .5, tint=0x6a645e))
        for i, (sx, L) in enumerate(((-1, 3.2), (1, 4.0))): m.bone(f'knot{i}', 'head', (sx * .2, -5.3, 2.35), dyn=HR(180, .1, 1.3)); m.add(f'knot{i}', loft([(sx * .15, -5.35, 2.35, .16, .06), (sx * .7, -5.0 + L * .4, 2.75, .42, .06), (sx * 1.0, -5.2 + L, 2.9, .5, .05), (sx * 1.05, -5.0 + L, 2.9, .4, .03)], 7, 3, ref=(0, 0, 1)), cloth(col, .3, .5, tint=0x6a645e))

def bob(m, hm, L=1.6, bang=1.4, flick=.35, wild=0, tw=.62, side=1.0):
    """Short tousled bowl hair (9S/Resistance/Halua...)."""
    m.add('head', cap(1.06, -4.6), hm); r = np.random.default_rng(3)
    for i, az in enumerate((-58, -40, -24, -8, 8, 24, 40, 58)): m.add('head', strand(az + 8, bang + .35 * (i % 3) + abs(az) * .012 + wild * r.random(), tw, 60, 15, .06, flick + wild * r.random(), 1.1, az0=az * .3 + 18, t=.22), hm)
    for sd in (1, -1):
        for az in (76, 94, 112): m.add('head', strand(az * sd, L * side + .5 * r.random() * (1 + wild), .72, 64, 4, .05, flick + wild * r.random(), 1.09, t=.28), hm)
    for az in (130, 150, 170, 190, 210, 230): m.add('head', strand(az, L * .8 + .6 * r.random() * (1 + wild), .8, 62, -4, .06, flick + wild * r.random(), 1.08, t=.3), hm)

def y9s(name='yorha_9s', hairc=0xf0ecdf):
    m = Human(name, Body(male=True, broad=.88), 'android', 1024); b = m.b; bk = cloth(BK, .45, .6, ff=(1.4, .25), tint=0x9a9288); lth = leather(BK, .7, .2); sk = skin(0xf0d6c4); wl = cloth(0xd8d4d0, .3, .3); br = metal(0xb49a62, .5)
    m.head(face(0xf0d6c4, extra=BL(), lip=0xc89088), 0xf0d6c4); blindfold(m, 2); bob(m, hair(hairc, 0xa8a090, 0xffffff, strands=6.5), 1.3, 1.25)
    m.arm(bk, bk, lth); m.torso(bk, lower=bk); m.leg(sk, sk, lth); sx = .9
    m.add('chest', loft([(0, -2.75, .25, 1.0, 1.0), (0, -2.45, .25, 1.03, 1.03)], 14, 1), lth); m.add('chest', box((0, -2.2, -.86), (.3, .5, .16), .06), metal(0x2a2a2e))
    # double-breasted coat: closed chest, flared skirt in swinging panels
    btn = buttons((-.95, .55), (.1, 1.25, 2.4, 3.55), .3, 0xb49a62); em = filigree(0xa89878, 8.0, 10.6, .85, 1.3, .1)
    fr = lambda c, r: mix(r, rgb(0xb0a89c), .75 * (c.N[:, 2] < 0) * line(c.P[:, 0] - 1.18 + .03 * c.P[:, 1], .07))
    m.shell('chest', [(-1.1, .12), (-.2, .2), (1.2, .28), (2.8, .3), (4.2, .3), (5.0, .3)], deco(bk, btn, fr, seams((.3, .7), (), (.7, .66, .6), .35)), 22)
    S = [(0, 4.2, .05, 2.42, 1.66, 1.52), (0, 6.2, .05, 2.75, 1.95, 1.95), (0, 8.6, .1, 3.2, 2.5, 2.6), (0, 10.9, .15, 3.65, 3.0, 3.2)]; m.bone('jacketTail', 'torso', (0, 5, 0))
    ed = hem(0xb0a89c, .12, .7, .12); add_panels(m, ['torso', 'torso', 'torso', 'jacketTail', 'jacketTail', 'torso'], S, ((-62, -4), (4, 62), (62, 122), (122, 180), (180, 238), (238, 298)), deco(bk, em, ed, seams((.08, .92), (), (.72, .68, .6), .4, .06)), cloth(0x2a282a, .3), prefix='ct', hems=(0, .3, .1, .4, .4, .1))
    # wide shawl collar, white inside, standing at the nape
    C = [(-.1, 1.9, 1.62, 1.6), (-1.1, 2.0, 1.75, 1.7), (-1.9, 2.05, 1.95, 1.75), (-2.55, 2.3, 2.3, 1.95)]; m.collar(deco(bk, hem(0x9a9288, .1, .6)), C, (52, 308), 18, lining=wl); m.add('chest', loft([(0, -1.9, .1, 1.0, 1.0), (0, -.9, .05, 1.35, 1.35), (0, .3, 0, 1.0, 1.55)], 14, 2, arc=(-75, 75)), wl)
    for q in (1, -1): m.add('chest', loft([(q * .15, .75, -1.86, .5, .07), (q * .95, -.35, -1.78, .62, .08), (q * 1.75, -1.45, -1.05, .6, .08), (q * 2.0, -2.2, -.2, .4, .07)], 7, 3, ref=(q * .4, 0, 1)), deco(bk, hem(0xb0a89c, .1, .7)))
    m.sleeves(bk, 1.16, end=7.7); m.sl('Forearm', [(7.0, .74), (6.9, .92), (7.6, .95), (8.2, .8)], deco(lth, seams((), (.55,), (.7, .66, .6), .5)), 12, 1); m.pair('Forearm', box((-b.shx - .82, 7.5, -.1), (.2, .55, .7), .06), metal(0xa8a090))
    # strap + backpack
    m.add('chest', loft([(-2.3, -.65, 1.35, .3, .1), (-2.0, -1.35, 0, .3, .1), (-1.7, .1, -1.85, .32, .1), (-.2, 1.7, -2.1, .32, .1), (1.7, 3.2, -1.65, .32, .1), (2.55, 3.8, 0, .3, .1), (2.1, 3.9, 1.5, .3, .1)], 6, 4, ref=(0, 1, .4)), leather(0x5a5c32, .4, .5)); m.add('chest', box((-.55, 1.35, -2.18), (.9, .75, .16), .06).rot(0, 0, 40, about=(-.55, 1.35, -2.18)), br)
    m.add('chest', loft([(.3, -.1, 2.35, 1.5, .6), (.3, 1.2, 2.75, 1.75, 1.1), (.3, 3.4, 2.75, 1.7, 1.05), (.3, 4.6, 2.4, 1.3, .55)], 16, 3, (.4, .4), e=2.8), deco(cloth(0x55582c, .35, .3, .1), seams((.25, .75), (1.7,), a=.5))); m.add('chest', loft([(.3, -.2, 2.4, 1.6, .75), (.3, .9, 2.85, 1.85, 1.2), (.3, 1.7, 2.9, 1.8, 1.2)], 14, 2, (.3, 0)), leather(0x484a26, .3, .4))
    m.bone('hood', 'chest', (0, -1.4, 1.6))
    sh = deco(bk, buttons((-2.35,), (13.1, 14.0), .24, 0xb49a62), hem(0xa09888, .1, .6, .12)); m.lg('Leg', [(8.0, 1.5, 1.45, 1.6), (10.5, 1.5, 1.45, 1.55), (13, 1.5, 1.42, 1.5), (15.0, 1.52, 1.42, 1.48)], sh, 14, 2, (.3, 0)); m.lg('Leg', [(15.0, 1.44, 1.34, 1.4), (12.5, 1.3)], cloth(0x1a181a), 14, 1)
    m.lg('Shin', [(17.6, 1.08, .98, 1.12), (18.4, 1.04, .94, 1.06), (19.6, .84)], deco(cloth(0x252226, .1, .2), lambda c, r: mix(r, rgb(0x8a857c), .6 * line((c.u * 1.6 % 1) - .5, .13) * (np.abs((c.v * .9 % 1) - .5) < .3))), 14, 2)
    m.boots(lth, 19.0, 1.32, .9, straps=(20.7, 21.6))
    weapons(m, katana(14, blade_c=0xe4e6ea, hilt=0x1a1a1e, wrap=0x8a8478, guard=0x3a3a40), great=greatsword(20, 0xd8dade, 0x1c1c22), spr=spear(), back=katana(16, blade_c=0x30303a, edge=0xe0e0e8, hilt=0x1a1a1e, wrap=0x8a8478, guard=0xc9b27a), L=14)
    with res(.6): pod(m, None, (-9.5, -4, 3.5), .8, stone=0x2c312c, lamp=0x9a1f1c, dark=0x1c1c1c)
    return m

def a2(name='a2', berserk=False):
    m = Human(name, Body(), 'android', 1024); b = m.b; SKN = 0xecd0be; lth = leather(0x17161a, .85, .15); steel = metal(0x4a4a52, .5)
    # exposed joint seams of the worn synthetic skin
    def joint(c, r):
        q = np.abs(fbm(c.P * (.42, .30, .42) + 7.7, 9, 2) - .5); e = line(q, .018); r = mix(r, (.10, .08, .08), .9 * e); return mix(r, rgb(0x8a7264), .5 * line(q - .024, .012))
    sj = deco(skin(SKN), joint); red = (lambda c, r: (mix(r, (1, .15, .05), m_ := np.clip(sst(.52, .66, fbm(c.P * .55, 4, 3)) + .5 * joint_line(c), 0, 1)), m_[:, None] * rgb(0xff3010))) if berserk else None
    if berserk: sj = deco(sj, red); lth = deco(lth, lambda c, r: (mix(r, (1, .2, .06), q := .8 * joint_line(c)), q[:, None] * rgb(0xff3010)))
    m.head(face(SKN, eye=0xff3020 if berserk else 0x7d97a6, brow=0xb8b2a8, mood=.9, lip=0xb9857a, extra=(lambda c, r: (r, r * ((np.hypot(np.abs(c.P[:, 0]) - .84, c.P[:, 1] + 5.2) < .3) & (c.N[:, 2] < 0))[:, None])) if berserk else None), SKN)
    hm = hair(0xece8de, 0x9a958c, 0xffffff, strands=6); m.add('head', cap(1.05, -4.2), hm); m.bone('hairBack', 'head', (0, -5, 1.6))
    for az, L, w, cu, a0 in ((-50, 4.8, .55, .3, -14), (-36, 2.0, .42, .35, -14), (-22, .55, .4, .3, -14), (4, .5, .42, .35, 4), (18, 1.5, .46, .5, 4), (32, 2.4, .5, .4, 0), (48, 4.8, .6, .4, -6)): m.add('head', strand(az, L, w, 60, 12, .05, cu, 1.09, az0=a0, t=.18), hm)
    for sd in (1, -1):
        for az, L, w in ((62, 6.5, .62), (80, 8.2, .75)): m.add('head', strand(az * sd, L, w, 66, 0, .05, .8, 1.08, t=.24, wavy=.18), hm)
    for i, (az, L, w) in enumerate(((104, 12, 1.0), (128, 14.5, 1.15), (152, 15.5, 1.25), (176, 16, 1.3), (200, 15.5, 1.25), (224, 14.8, 1.15), (250, 12.5, 1.0))):
        m.bone(f'hair{i}', 'hairBack', tuple(scalp(az, 5, 1.05)), dyn=HR(az, .09, 1.0)); m.add(f'hair{i}', strand(az, L, w, 66, 4, .07, 1.6, 1.07, t=.42, wavy=.35, ph=i, back=.03, n=6, tipk=.6), hm); m.add(f'hair{i}', strand(az + 11, L * .86, w * .7, 62, 2, .13, 2.2, 1.05, t=.24, wavy=.5, ph=i + 2, tipk=.6), hm)
    m.arm(sj, lth, lth); m.torso(deco(sj, lambda c, r: mix(r, rgb(0x17161a), 0)), 1.02, lower=sj); m.leg(sj, {'right': lth, 'left': sj}, {'right': lth, 'left': lth}, .6)
    # tight square-neck tank with torn, embroidered hem; hot pants
    tk = deco(leather(0x1b1a1e, .8, .15), filigree(0xa89c88, 5.2, 7.2, .8, 1.5, .1)); m.shell('chest', [(-.2, .05, .06, -.1), (.6, .09), (1.3, .09), (2.6, .08), (4, .08), (5.4, .08)], tk, 22, cap=(0, 0)); m.pair_('chest', ball((-.98, .95, -.95), (1.08, 1.05, 1.0), 12, 7), leather(0x1b1a1e, .8, .1))
    m.shell('torso', [(4.6, .1), (5.8, .12), (7.2, .16)], tk, 22, wave=lambda a, v: 1 + .03 * np.sin(np.radians(a) * 5) * v)
    for q in (1, -1): m.add('chest', loft([(q * 1.15, .3, -1.42, .13, .07), (q * 1.35, -.75, -1.0, .13, .07), (q * 1.35, -1.25, 0, .13, .07), (q * 1.2, -.4, 1.25, .13, .07)], 6, 3, ref=(1, 0, 0)), lth)
    m.shell('torso', [(6.7, .12), (8.0, .14), (9.1, .16)], lth, 20, cap=(0, .4)); m.lg('Leg', [(7.6, 1.42, 1.42, 1.6), (8.9, 1.42, 1.42, 1.56), (9.6, 1.4, 1.38, 1.5)], deco(lth, hem(0x5a5654, .15, .7)), 14, 1, (.3, 0))
    # long gloves with torn top edge + arm band; asymmetric leg sleeves, crimson wound on her left thigh
    tear = lambda a, v: 1 + .0 * a
    def torn(y, amp=.7, f=3): return lambda c, r: mix(r, np.asarray(skin(SKN)(c)), sst(.05, -.05, c.P[:, 1] - y - amp * (fbm(np.c_[c.P[:, 0] * f, c.P[:, 2] * f, 0 * c.u], 8, 2) - .5) * 2))
    m.sl('Arm', [(1.6, .74), (2.9, .72), (4.5, .67)], deco(lth, torn(2.4, .7, 1.2)), 12, 2, (0, .3)); m.sl('Arm', [(.95, .8), (.97, .86), (1.35, .85), (1.37, .78)], lth, 12, 1)
    dmg = lambda c, r: mix(r, rgb(0xb01018) * (1.15 - .5 * c.n(2.5))[:, None], sst(.6, .68, c.n(.7, 5) + .16 * (c.P[:, 0] > 1.9)))
    m.lg('Leg', [(11.0, 1.36, 1.36, 1.42), (13.2, 1.14, 1.14, 1.18), (15.6, .88, .9)], {'right': deco(lth, torn(12.0, .9, .8)), 'left': deco(lth, torn(12.0, .8, .8), dmg)}, 14, 2, (0, .4))
    m.bone('scarf', 'chest', (0, -1, 1.4))
    weapons(m, katana(14.5, blade_c=0xdfe1e6, hilt=0x2a2020, wrap=0xc8bca8, guard=0x8a7a5a), great=greatsword(20, 0xc8ccd4, 0x3a2420, trim=0x9a8a6a), spr=spear(blade_c=0xd0d4dc), back=greatsword(20, 0xc8ccd4, 0x3a2420, trim=0x9a8a6a))
    with res(.6): pod(m, None, (-9.5, -4, 3.5), .8)
    return m
def joint_line(c): q = np.abs(fbm(c.P * (.42, .30, .42) + 7.7, 9, 2) - .5); return line(q, .03)

if __name__ == '__main__':
    todo = sys.argv[1:] or ['2b', '9s', 'a2']; cp = dict(hairc=0xb8bcc4, dress=0x2a2c34, gold=0x9a2430, podc=dict(stone=0x2c312c, lamp=0x9a1f1c))
    if '2b' in todo: build(y2b, variants=(('yorha_2b_overload', {}, 1), ('yorha_2b_copy', cp), ('yorha_2b_copy_overload', cp, 1)))
    if '9s' in todo: build(y9s)
    if 'a2' in todo: build(a2, variants=(('a2_berserk', dict(berserk=True)),))
