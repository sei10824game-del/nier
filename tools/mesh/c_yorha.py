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
if __name__ == '__main__':
    build(y2b)
