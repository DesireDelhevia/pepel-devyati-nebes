# Предметы мира: имя → (рельеф, ширина, высота, плотность px/м). Начало координат: середина низа
from env import *; from pack import atlas
for n_, s_ in dict(tile='#0c0e18 #181d2c #2a3346 #435064 #66788c #96aab8', tile2='#080a12 #111522 #1e2536 #303a4e #4a5a6e #6e8294', rtile='#1c0a10 #38121a #5e1c22 #8c2c2a #bc4c38 #e88858', rtile2='#12060c #280c14 #44141a #681f22 #90342c #bc5c42', plast='#2a1f28 #4c383e #785850 #a4826a #ccac88 #ecd6ac', lampy='#8a3a10 #d87820 #ffb03c #ffd878 #fff0b8 #ffffe8', lampr='#6a0c10 #b81c18 #f04028 #ff7a48 #ffb880 #fff0d0', bam='#0a1c16 #16382a #2a5c3c #4c8a50 #86b868 #cce498', moss='#0c1a14 #1a3422 #2e5430 #4e7c40 #7ea854 #b8d47c', snowm='#5478a0 #84a8cc #b4d0e6 #dcebf6 #f4fafd #ffffff', maple='#2a0810 #5a1018 #96201c #d04024 #f47834 #ffc060', crys='#1c0c4a #34187c #5a2ec0 #7c4ae8 #a87cff #e4d4ff', redst='#240e12 #44181a #6c2a22 #98442c #c46c42 #eca468', marb='#4a4468 #746c94 #a49cbc #d0c8d8 #f0eaea #ffffff', sword='#1a1828 #302e44 #4e4c66 #747490 #a4a6bc #d4d8e4', cinder='#0a0709 #160f12 #261a1c #3a2826 #523a32 #6e5244').items(): ext(n_, s_)
GLOWS |= {ID[k] for k in ('lampy', 'lampr', 'crys')}
PR = {}
def P(name, w, h, ppm=48, **kw):
    def d(f): PR[name] = (f, w, h, ppm, kw); return f
    return d
def rect(x0, z0, x1, z1): return np.array([(x0, z0), (x1, z0), (x1, z1), (x0, z1)], float)
def box(r, x0, z0, x1, z1, m, h=.04, b=.03, z=0., pat=None): r.add(rect(x0, z0, x1, z1), m, h, 'smooth', b, z, pat); return r
def col(r, x, z0, z1, w, m, z=.05): r.add(strip([(x, z0), (x, z1)], w), m, w * .5, 'round', None, z); return r
def tiles(a, b, p=.085, q=.16):
    def f(u, v, d, I): s = (u / p % 1); I[(s < .30)] = ID[b]; I[(v / q % 1) < .13] = ID[b]; return I
    return f
def roof(r, x, z, w, h, ov=.35, m='tile', m2='tile2', z0=.12, up=.14, ridge='tile2'):
    a = w / 2 + ov; b = w * .30; r.add(np.vstack([bez((x - a, z + up, 1), (x - a * .82, z + .02), (x - b * 1.25, z + h * .52), (x - b, z + h, 1), n=8), bez((x + b, z + h, 1), (x + b * 1.25, z + h * .52), (x + a * .82, z + .02), (x + a, z + up, 1), (x + a * .8, z - .06), (x, z - .07), (x - a * .8, z - .06), (x - a, z + up, 1), n=8)]), m, .10, 'smooth', .10, z0, tiles(m, m2)); r.add(strip(bez((x - b - .10, z + h + .12), (x - b, z + h + .02), (x, z + h - .01), (x + b, z + h + .02), (x + b + .10, z + h + .12)), .10), ridge, .06, 'round', None, z0 + .08)
    r.add(strip([(x - a * .8, z - .07), (x + a * .8, z - .07)], .05), 'wood', .03, 'round', None, z0 + .06); return r
def planks(p=.16, m2='cinder', vert=True): return lambda u, v, d, I: np.where(((u if vert else v) / p % 1) < .10, ID[m2], I)
def lattice(m='wood', p=.13): return lambda u, v, d, I: np.where(((u / p % 1) < .20) | ((v / p % 1) < .20), ID[m], I)
def window(r, x, z, w, h, z0=.06, lit=True): box(r, x - w / 2 - .04, z - .04, x + w / 2 + .04, z + h + .04, 'wood', .03, .02, z0); r.add(rect(x - w / 2, z, x + w / 2, z + h), 'lampy' if lit else 'cinder', .0, 'flat', None, z0 + .035, lattice()); return r
def lant(r, x, z, R0=.13, m='lampr', z0=.10): r.add(strip([(x, z + R0 * 1.1), (x, z + R0 * 2.2)], .02), 'cinder', .01, 'round', None, z0); r.add(circ((x, z), (R0, R0 * 1.12)), m, .08, 'round', None, z0, lambda u, v, d, I: np.where((np.abs((u - x) / R0) * 3.2 % 1) < .16, ID['red' if m == 'lampr' else 'gold'], I)); box(r, x - R0 * .5, z + R0 * 1.0, x + R0 * .5, z + R0 * 1.22, 'gold', .02, .02, z0 + .06); box(r, x - R0 * .5, z - R0 * 1.22, x + R0 * .5, z - R0, 'gold', .02, .02, z0 + .06); r.add(strip([(x, z - R0 * 1.2), (x, z - R0 * 2.4)], (.03, .012)), 'red', .01, 'round', None, z0); return r
def rock(r, x, w, h, m='stone', sd=1, z=.0, cap=None):
    rg = np.random.RandomState(sd); n = 11; a = np.linspace(math.pi, 0, n); p = np.column_stack([x + np.cos(a) * w / 2 * rg.uniform(.86, 1.08, n), np.maximum(-.05, np.sin(a) * h * rg.uniform(.82, 1.1, n))]); p[0, 1] = p[-1, 1] = -.12; r.add(p, m, min(w, h) * .22, 'smooth', min(w, h) * .32, z)
    for _ in range(3): c = (x + rg.uniform(-.28, .28) * w, h * rg.uniform(.25, .65)); q = rg.uniform(.14, .26) * w; r.add(circ(c, (q, q * .7), 7, rg.uniform(0, 1), 6.28 + rg.uniform(0, 1)), m, q * .3, 'smooth', q * .5, z + min(w, h) * .10)
    if cap: r.add(np.vstack([p[1:-1], (p[1:-1] - [0, h * .26])[::-1] * [1, 1]]), cap, .06, 'smooth', .06, z + min(w, h) * .24)
    return r
def stuck(k, dirt=True, L=None):
    def f(r):
        q = Rel(); W[k](q); q.L = [a for a in q.L if a[5] > -.013]; mp = {'steel': 'sword', 'night': 'sword', 'gblue': 'sword', 'gviol': 'sword', 'gred': 'sword', 'ggold': 'bronze', 'gold': 'bronze', 'ice': 'sword', 'flame': 'sword', 'violet': 'wood', 'blue': 'wood', 'red': 'leather'}
        for (p, m, h, pr, b, z, pat, hole) in q.L: v = p * 1.; o = np.column_stack([v[:, 1], -v[:, 0]]); r.add(o + [0, .78 if L is None else L], mp.get(m, m), h, pr, b, z, None, [np.column_stack([a[:, 1], -a[:, 0]]) + [0, .78 if L is None else L] for a in hole] if hole else None)
        if dirt: r.add(circ((0, -.01), (.16, .07)), 'dirt', .04, 'round', None, .05)
    return f
for i, (k, a) in enumerate((('sw_iron', 5), ('sw_dawn', -8), ('sw_night', 11), ('hv_moon', -5), ('sp_ember', 7), ('sw_iron', -14))): PR['sw%d' % (i + 1)] = (stuck(k, L=.72 if k[:2] != 'sp' else .5), 60, 110, 48, dict(ang=a))
PR['bigsword'] = (stuck('hv_moon', False, .80), 220, 420, 215, dict(ang=-9))
@P('stele1', 60, 80)
def _(r): box(r, -.42, -.1, .42, .16, 'stone', .10, .06, .02); r.add(np.vstack([[(-.30, .1), (.30, .1)], bez((.30, 1.15, 1), (.22, 1.34), (0, 1.40), (-.22, 1.34), (-.30, 1.15, 1), n=5)]), 'stone', .08, 'smooth', .06, .0, lambda u, v, d, I: np.where((np.abs(u) < .11) & (v > .35) & (v < 1.15) & ((v / .15 % 1) > .3) & (((u + .11) / .073 % 1) > .3) & (np.sin(np.floor(u * 40) * 7 + np.floor(v * 30) * 3) > -.3), ID['cinder'], I))
@P('stele2', 56, 64, ang=9)
def _(r): r.add(np.array([(-.28, -.1), (.30, -.1), (.27, .72), (.10, .86), (-.02, .74), (-.16, .92), (-.29, .80)]), 'stone', .08, 'smooth', .05, .0, crack('cinder', 4, -.2, .2, 4, .012)); rock(r, .34, .26, .16, 'stone', 3, .05)
@P('lamp0', 44, 74)
def _(r): box(r, -.22, -.05, .22, .10, 'stone', .08, .04); col(r, 0, .1, .74, .15, 'stone', .02); box(r, -.20, .72, .20, .80, 'stone', .08, .03, .04); box(r, -.14, .80, .14, 1.04, 'stone', .05, .03, .03); r.add(rect(-.08, .83, .08, 1.01), 'cinder', 0, 'flat', None, .10); r.add(bez((-.32, 1.02, 1), (-.16, 1.12), (0, 1.32, 1), (.16, 1.12), (.32, 1.02, 1), n=5), 'stone', .08, 'smooth', .06, .06)
@P('lantern', 60, 110)
def _(r): col(r, 0, -.05, 1.95, .09, 'wood', .02); r.add(strip(bez((0, 1.82), (.14, 1.92), (.34, 1.88)), .06), 'wood', .03, 'round', None, .03); lant(r, .34, 1.52, .155, 'lampr', .06)
@P('bones', 70, 34)
def _(r):
    r.add(circ((-.30, .13), (.14, .13)), 'bone', .08, 'round', None, .06); r.add(circ((-.34, .13), .03), 'black', 0, 'flat', None, .15); r.add(circ((-.25, .13), .03), 'black', 0, 'flat', None, .15)
    for x, a, l in ((.02, .2, .42), (.18, -.25, .38), (.34, .5, .30)): r.add(strip([(x, .05), (x + math.cos(a) * l, .06 + math.sin(a) * l * .5)], (.06, .035, .06)), 'bone', .03, 'round', None, .03)
    for i in range(4): r.add(strip(bez((-.08 + i * .09, -.02), (-.10 + i * .09, .18), (-.02 + i * .09, .28 - i * .03)), (.035, .02)), 'bone', .02, 'round', None, .02)
@P('candle', 34, 40)
def _(r):
    for x, h in ((-.12, .22), (.02, .36), (.15, .16)): col(r, x, -.03, h, .075, 'bone', .02); r.add(bez((x, h + .16, 1), (x + .035, h + .07), (x, h, 1), (x - .035, h + .07), n=5), 'lampy', .02, 'round', None, .05)
@P('altar', 130, 96)
def _(r): box(r, -1.1, -.05, 1.1, .22, 'stone', .10, .06); box(r, -.9, .2, .9, .42, 'stone', .10, .05, .03); box(r, -.7, .4, .7, .72, 'stone', .10, .05, .05, crack('gred', 7, -.5, .5, 6, .018)); r.add(np.vstack([[(-.12, .7), (.12, .7)], [(.10, 1.5), (0, 1.72), (-.10, 1.5)]]), 'night', .06, 'ridge', None, .04, crack('gred', 3, -.05, .05, 3, .015))
@P('dead1', 200, 210, 50)
def _(r): r.L = pine(3, 3.9, 'cinder', dead=True, lean=.5).L
@P('dead2', 180, 190, 50)
def _(r): r.L = pine(8, 3.4, 'cinder', dead=True, lean=-.6).L
@P('dead3', 210, 230, 50)
def _(r): r.L = pine(14, 4.3, 'cinder', dead=True, lean=.35).L
def house(r, w, h, lit=(1, 1), m='plast', st=1, tile=('tile', 'tile2'), sd=0, door=True):
    z = 0
    for s in range(st):
        q = w * (1 - .16 * s); box(r, -q / 2, z - .05, q / 2, z + h, m, .03, .03, .0, lambda u, v, d, I: np.where(v < .28, ID['wood'], I) if s == 0 else I)
        for x in np.linspace(-q / 2 + .06, q / 2 - .06, 4): col(r, x, z - .05, z + h, .11, 'wood', .05)
        box(r, -q / 2, z + h * .86, q / 2, z + h, 'wood', .05, .03, .06); n = 3; cx = np.linspace(-q / 2 + .06, q / 2 - .06, 4)
        for i in range(n):
            x = (cx[i] + cx[i + 1]) / 2; ww = (cx[1] - cx[0]) * .68
            if s == 0 and door and i == 1: r.add(rect(x - ww / 2, -.05, x + ww / 2, h * .80), 'wood', .02, 'smooth', .02, .03, planks(.12)); r.add(rect(x - ww / 2 + .05, h * .42, x + ww / 2 - .05, h * .74), 'lampy' if lit[0] else 'cinder', 0, 'flat', None, .055, lattice(p=.10))
            else: window(r, x, z + h * .34, ww, h * .42, .05, lit[(i + s) % len(lit)])
        z += h; roof(r, 0, z, q, .62 + .10 * (st == 1), .42, *tile); z += .50
@P('houseA', 220, 170)
def _(r): box(r, -1.75, -.05, 1.75, .12, 'stone', .08, .04, .04); house(r, 3.0, 1.75, (1, 0)); lant(r, -1.5, 1.42, .12); lant(r, 1.5, 1.42, .12)
@P('houseB', 240, 250)
def _(r): box(r, -1.9, -.05, 1.9, .12, 'stone', .08, .04, .04); house(r, 3.2, 1.7, (1, 0, 1), st=2); lant(r, -1.72, 1.40, .13); lant(r, 1.72, 1.40, .13)
@P('hut', 190, 150)
def _(r):
    house(r, 2.5, 1.55, (1,), 'wood', tile=('straw', 'ochre'))
    for i, x in enumerate((-1.30, -1.06, 1.16)): r.add(circ((x, .22 + .02 * i), (.16, .22)), ('jade', 'ochre', 'bronze')[i], .10, 'round', None, .10); box(r, x - .07, .42, x + .07, .52, 'wood', .03, .02, .14)
    for x in (-.9, -.6, .7, .95): r.add(strip(bez((x, 1.62), (x + .03, 1.45), (x - .02, 1.28)), (.05, .10, .03)), 'moss', .03, 'round', None, .16)
@P('forge', 230, 160)
def _(r):
    for x in (-1.6, 1.6): col(r, x, -.05, 1.8, .15, 'wood', .06)
    box(r, -1.6, -.05, 1.6, 1.7, 'cinder', .0, .02, -.05); roof(r, 0, 1.75, 3.3, .7, .40, 'tile', 'tile2'); box(r, -1.35, -.05, -.25, .75, 'stone', .12, .06, .02); r.add(np.vstack([[(-1.12, .02), (-.48, .02)], bez((-.48, .34, 1), (-.60, .56), (-.80, .62), (-1.0, .56), (-1.12, .34, 1), n=5)]), 'flame', .0, 'flat', None, .15); box(r, -1.05, .75, -.55, 1.72, 'stone', .10, .05, .0)
    r.add(np.array([(.35, .52), (1.25, .52), (1.10, .40), (.90, .36), (.90, .16), (1.05, .04), (.55, .04), (.70, .16), (.70, .36), (.50, .40)]), 'steel', .08, 'smooth', .05, .08); box(r, .55, -.05, 1.05, .06, 'wood', .06, .03, .06)
    for i, x in enumerate((-.05, .16, .38)): r.add(strip([(x, 1.5), (x + .02, .95)], (.05, .06, .01)), 'steel', .02, 'ridge', None, .04); r.add(strip([(x, 1.62), (x, 1.5)], .04), 'red', .02, 'round', None, .04)
@P('well', 100, 110)
def _(r):
    for x in (-.55, .55): col(r, x, .3, 1.5, .10, 'wood', .0)
    roof(r, 0, 1.5, 1.2, .42, .22); box(r, -.62, -.05, .62, .58, 'stone', .12, .06, .06, lambda u, v, d, I: np.where((v / .20 % 1 < .14) | (((u + (np.floor(v / .20) % 2) * .16) / .32 % 1) < .08), ID['cinder'], I)); r.add(strip([(0, 1.45), (0, .85)], .025), 'straw', .01, 'round', None, .03); box(r, -.13, .62, .13, .86, 'wood', .06, .05, .05)
@P('cart', 130, 74)
def _(r): box(r, -.95, .42, .85, .82, 'wood', .06, .04, .02, planks(.2, vert=False)); r.add(strip([(.8, .52), (1.25, .30)], .06), 'wood', .03, 'round', None, .03); [r.add(circ((x, .30), .30), 'wood', .04, 'smooth', .05, .08, None, [circ((x, .30), .21)]) or [r.add(strip([(x + math.cos(a) * .24, .30 + math.sin(a) * .24), (x - math.cos(a) * .24, .30 - math.sin(a) * .24)], .035), 'wood', .02, 'round', None, .07) for a in (0, .78, 1.57, 2.35)] for x in (-.5, .45)]; [r.add(circ((x, .92), (.24, .20)), 'straw', .08, 'round', None, .0) for x in (-.6, -.2, .25, .6)]
@P('sign', 50, 74)
def _(r): col(r, 0, -.05, 1.25, .09, 'wood', .02); r.add(np.array([(-.42, .82), (.30, .82), (.44, .98), (.30, 1.14), (-.42, 1.14)]), 'wood', .05, 'smooth', .04, .06, lambda u, v, d, I: np.where((np.abs(v - .98) < .07) & (np.abs(u + .06) < .26) & (np.sin(np.floor(u * 28) * 5.3) > -.2), ID['cinder'], I))
@P('gate', 330, 260)
def _(r):
    for x, w in ((-2.6, .28), (-1.2, .32), (1.2, .32), (2.6, .28)): col(r, x, -.1, 3.3, w, 'red', .05); box(r, x - w * .8, -.1, x + w * .8, .30, 'stone', .12, .06, .08)
    box(r, -2.9, 2.55, 2.9, 2.85, 'wood', .08, .04, .08, lambda u, v, d, I: np.where((np.abs(v - 2.70) < .05) & ((u / .22 % 1) < .55), ID['gold'], I)); box(r, -2.8, 3.10, 2.8, 3.34, 'wood', .08, .04, .06); box(r, -.75, 2.80, .75, 3.40, 'night', .06, .04, .14, lambda u, v, d, I: np.where((d < .05), ID['gold'], np.where((np.abs(v - 3.10) < .14) & (((u + .6) / .3 % 1) > .25) & (np.sin(np.floor(u * 22) * 3.1 + np.floor(v * 20) * 1.7) > -.15) & (np.abs(u) < .6), ID['gold'], I))); roof(r, -1.95, 3.30, 1.7, .55, .28, 'rtile', 'rtile2'); roof(r, 1.95, 3.30, 1.7, .55, .28, 'rtile', 'rtile2'); roof(r, 0, 3.70, 2.6, .75, .34, 'rtile', 'rtile2', .2)
@P('tent', 170, 110)
def _(r):
    r.add(np.array([(-1.5, -.05), (-.2, 1.75), (.2, 1.75), (1.5, -.05)]), 'straw', .30, 'smooth', .7, .0, lambda u, v, d, I: np.where((np.abs(u) < (1.75 - v) * .16) & (v < 1.5), ID['black'], np.where(((u - np.sign(u) * (1.75 - v) * .5) / .5 % 1 < .08), ID['ochre'], I))); r.add(strip([(-.34, 2.0), (.30, 1.62)], .05), 'wood', .03, 'round', None, .32); r.add(strip([(.34, 2.0), (-.30, 1.62)], .05), 'wood', .03, 'round', None, .32)
@P('fire', 60, 40)
def _(r): [r.add(strip([(-.4 * s, -.02), (.32 * s, .20)], .10), 'cinder', .05, 'round', None, .02) for s in (1, -1)]; [rock(r, x, .18, .12, 'stone', 5 + i, .05) for i, x in enumerate((-.48, -.26, .28, .5))]
@P('banner', 70, 150)
def _(r): col(r, -.4, -.05, 2.85, .07, 'wood', .02); r.add(strip([(-.44, 2.7), (.46, 2.7)], .05), 'wood', .03, 'round', None, .04); r.add(np.vstack([[(-.32, 2.68), (.42, 2.68)], bez((.42, 2.2), (.38, 1.6), (.45, 1.0, 1), (.30, 1.14, 1), (.20, .82, 1), (.06, 1.10, 1), (-.08, .74, 1), (-.20, 1.06, 1), (-.33, .92, 1), (-.28, 1.7), (-.32, 2.3), n=4)]), 'red', .08, 'smooth', .20, .02, lambda u, v, d, I: np.where((np.abs(np.hypot(u - .05, v - 1.95) - .20) < .035) | ((np.abs(u - .05) < .03) & (np.abs(v - 1.95) < .2)), ID['black'], I))
@P('chest', 60, 46)
def _(r): box(r, -.44, -.03, .44, .42, 'wood', .08, .05, .0, planks(.22)); r.add(np.vstack([[(-.46, .40), (.46, .40)], bez((.46, .56, 1), (.34, .72), (0, .77), (-.34, .72), (-.46, .56, 1), n=5)]), 'wood', .12, 'smooth', .12, .03); [box(r, x - .05, -.03, x + .05, .72, 'bronze', .04, .02, .14) for x in (-.32, .32)]; box(r, -.46, .37, .46, .43, 'bronze', .04, .02, .13); r.add(circ((0, .38), .085), 'gold', .05, 'round', None, .16)
@P('chest_o', 60, 60)
def _(r): r.add(np.vstack([[(-.44, .52), (.44, .52)], bez((.46, .80, 1), (.34, .98), (0, 1.03), (-.34, .98), (-.46, .80, 1), n=5)]), 'cinder', .06, 'smooth', .10, .0); box(r, -.44, -.03, .44, .42, 'wood', .08, .05, .02, planks(.22)); [box(r, x - .05, -.03, x + .05, .42, 'bronze', .04, .02, .12) for x in (-.32, .32)]; r.add(bez((-.38, .42, 1), (-.2, .53), (0, .50), (.2, .55), (.38, .42, 1), n=5), 'ggold', .05, 'round', None, .0)
@P('chestg', 60, 46)
def _(r): box(r, -.44, -.03, .44, .42, 'red', .08, .05, .0); r.add(np.vstack([[(-.46, .40), (.46, .40)], bez((.46, .56, 1), (.34, .72), (0, .77), (-.34, .72), (-.46, .56, 1), n=5)]), 'red', .12, 'smooth', .12, .03); [box(r, x - .05, -.03, x + .05, .72, 'gold', .04, .02, .14) for x in (-.32, 0, .32)]; box(r, -.46, .37, .46, .43, 'gold', .04, .02, .13); r.add(circ((0, .38), .10), 'ggold', .05, 'round', None, .18)
@P('shrine', 90, 130)
def _(r): rock(r, -.42, .5, .30, 'stone', 4, .04); rock(r, .44, .46, .24, 'stone', 6, .04); box(r, -.55, -.05, .55, .20, 'stone', .12, .06, .02); r.add(np.array([(-.11, .1), (.11, .1), (.12, 1.55), (0, 1.80), (-.12, 1.55)]) * [1, 1], 'sword', .06, 'ridge', None, .06, runes('gblue', 0, 9, .1, 2)); r.add(rect(-.045, .45, .045, 1.45), 'gblue', 0, 'flat', None, .125, lambda u, v, d, I: np.where((v / .13 % 1) < .3, ID['sword'], I)); r.add(strip(bez((-.30, .52), (0, .44), (.30, .52)), .07), 'straw', .04, 'round', None, .14); [r.add(np.array([(x, .46), (x + .09, .46), (x + .05, .34), (x + .10, .34), (x + .02, .18), (x + .05, .30), (x, .30)]), 'paper', .01, 'flat', None, .16) for x in (-.22, -.02, .16)]
@P('stone', 170, 190)
def _(r):
    box(r, -1.4, -.05, 1.4, .20, 'stone', .14, .07, .0); box(r, -1.1, .18, 1.1, .38, 'stone', .12, .06, .03); r.add(np.array([(-.62, .35), (.66, .35), (.72, 1.6), (.50, 2.6), (.08, 3.05), (-.40, 2.75), (-.70, 1.7)]), 'night', .22, 'smooth', .34, .02, both(crack('gred', 11, -.3, .3, 3, .02), lambda u, v, d, I: np.where((np.abs(u - .02) < .20) & (v > .8) & (v < 2.4) & (((v - .8) / .40 % 1) > .22) & (((u + .18) / .10 % 1) > .3) & (np.sin(np.floor(u * 24) * 5.1 + np.floor(v * 14) * 2.7) > -.25), ID['gred'], I)))
    for x, a, k in ((-1.15, 14, .9), (1.2, -12, 1.0), (-.92, -8, .7), (.98, 9, .75)):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); T2 = lambda P_: np.column_stack([x + P_[:, 0] * c + P_[:, 1] * s, .15 + -P_[:, 0] * s + P_[:, 1] * c]) ; r.add(T2(np.array([(-.05, 0), (.05, 0), (.05, .8 * k), (-.05, .8 * k)])), 'sword', .03, 'ridge', None, .10); r.add(T2(np.array([(-.14, .8 * k), (.14, .8 * k), (.14, .86 * k), (-.14, .86 * k)])), 'bronze', .04, 'smooth', .02, .12); r.add(T2(strip([(0, .86 * k), (0, 1.12 * k)], .05)), 'leather', .03, 'round', None, .12)
@P('bpost', 24, 60)
def _(r): col(r, 0, -.5, .75, .13, 'wood', .02); r.add(strip([(-.14, .5), (.14, .5)], .05), 'straw', .04, 'round', None, .08)
@P('crate', 44, 40)
def _(r): box(r, -.36, -.03, .36, .66, 'wood', .06, .04, .0, planks(.18)); r.add(strip([(-.32, .02), (.32, .62)], .07), 'wood', .03, 'round', None, .06); box(r, -.38, -.03, .38, .05, 'cinder', .03, .02, .07); box(r, -.38, .60, .38, .68, 'cinder', .03, .02, .07)
@P('jar', 30, 38)
def _(r): r.add(bez((-.10, 0, 1), (-.24, .24), (-.16, .48), (-.09, .56, 1), (.09, .56, 1), (.16, .48), (.24, .24), (.10, 0, 1), n=5), 'bronze', .14, 'round', None, .0, lambda u, v, d, I: np.where(np.abs(v - .34) < .02, ID['cinder'], I)); box(r, -.11, .54, .11, .62, 'red', .04, .03, .06)
@P('herb', 30, 34)
def _(r): [r.add(strip(bez((0, -.02), (a * .10, .18), (a * .20, .30 - abs(a) * .06)), (.03, .06, .01)), 'moss', .02, 'ridge', None, .02) for a in (-1, -.4, .5, 1)]; r.add(circ((0, .40), .075), 'gred', .05, 'round', None, .06); r.add(strip([(0, 0), (0, .36)], .025), 'moss', .02, 'round', None, .01)
# ── бамбук ──
for i, (H_, b_) in enumerate(((7.2, .7), (6.2, -.5), (8.0, .2), (5.2, -.9))): PR['bam%d' % (i + 1)] = ((lambda s, H_, b_: lambda r: setattr(r, 'L', bamboo(s, H_, .13, 'bam', 'moss', b_).L))(i + 3, H_, b_), 130, int(H_ * 44) + 20, 44, {})
def fern(sd, m='moss', n=11, L=.75):
    def f(r):
        rg = np.random.RandomState(sd)
        for i in range(n): a = -1.25 + 2.5 * i / (n - 1) + rg.uniform(-.1, .1); l = L * rg.uniform(.75, 1.1); c = bez((0, 0), (math.sin(a) * l * .5, math.cos(a) * l * .6 + .1), (math.sin(a) * l, math.cos(a) * l * .55), n=9); r.add(strip(c, (.03, .10, .07, .01)), m, .03, 'ridge', None, rg.uniform(0, .05), lambda u, v, d, I: np.where(((u * 1.3 + v) / .07 % 1) < .25, ID['black'], I))
    return f
PR['fern'] = (fern(1), 80, 50, 48, {}); PR['fern2'] = (fern(5, 'bam', 8, .55), 64, 40, 48, {})
@P('mossrock', 110, 70)
def _(r): rock(r, -.25, 1.4, .95, 'stone', 2, 0, 'moss'); rock(r, .6, .8, .5, 'stone', 7, .06, 'moss')
@P('redrock', 130, 130)
def _(r): rock(r, -.3, 1.5, 1.9, 'redst', 2); rock(r, .65, 1.0, .9, 'redst', 7, .06)
@P('snowrock', 110, 70)
def _(r): rock(r, -.25, 1.4, .95, 'stone', 3, 0, 'snowm'); rock(r, .6, .8, .5, 'stone', 8, .06, 'snowm')
def snowpine(sd, H_):
    def f(r):
        rg = np.random.RandomState(sd); r.add(strip([(0, -.05), (.05, H_)], (.26, .05)), 'cinder', .08, 'round', None, .0)
        for i in range(7):
            t = i / 6; z = H_ * (.20 + .74 * t); w = H_ * .34 * (1 - t * .82); y = H_ * .20 * (1 - t * .4)
            for q, m, dz in ((1, 'green', 0), (.94, 'snowm', .05 * H_ / 3)): P_ = [(-w * q, z - y * .35 + dz, 1)] + [(x, z - y * (.30 + .25 * rg.rand()) + dz * (1.6 if m == 'snowm' else 1), 1) for x in np.linspace(-w * .8 * q, w * .8 * q, 9)] + [(w * q, z - y * .35 + dz, 1), (.05, z + y * .9, 1)]; r.add(np.array([p[:2] for p in P_]), m, .10, 'smooth', .12, .02 + t * .05 + (.04 if m == 'snowm' else 0))
    return f
PR['snowpine1'] = (snowpine(1, 4.6), 180, 240, 48, {}); PR['snowpine2'] = (snowpine(4, 3.4), 140, 180, 48, {})
def maple(sd, H_, lean):
    def f(r): r.L = [(a if a[1] != 'leaf' else a) for a in pine(sd, H_, 'cinder', 'maple', 1.6, lean).L]
    return f
PR['maple1'] = (maple(4, 4.2, .1), 330, 250, 46, {}); PR['maple2'] = (maple(11, 3.5, -.2), 300, 220, 46, {})
def city(w, st, sd, tl, m='plast'):
    def f(r): box(r, -w / 2 - .3, -.05, w / 2 + .3, .16, 'stone', .08, .04, .04); house(r, w, 1.8, ((1, 1, 0), (1, 0, 1), (0, 1, 1))[sd % 3], m, st, tl, sd); [lant(r, x, 1.45, .15) for x in (-w / 2 - .22, w / 2 + .22)]; [lant(r, x, 2.3 * k + 1.45, .11) for k in range(1, st) for x in (-w * .42, w * .42)]
    return f
PR['cityA'] = (city(3.6, 3, 0, ('rtile', 'rtile2'), 'plast'), 270, 390, 48, {}); PR['cityB'] = (city(4.4, 2, 1, ('tile', 'tile2'), 'wood'), 310, 280, 48, {}); PR['cityC'] = (city(3.0, 4, 2, ('jade', 'green'), 'plast'), 240, 500, 48, {})
@P('stall', 140, 110)
def _(r):
    for x in (-1.15, 1.15): col(r, x, -.05, 1.75, .08, 'wood', .0)
    box(r, -1.2, .0, 1.2, .72, 'wood', .06, .04, .05, planks(.24)); r.add(np.array([(-1.4, 1.55), (1.4, 1.55), (1.1, 2.05), (-1.1, 2.05)]), 'red', .08, 'smooth', .10, .08, lambda u, v, d, I: np.where((u / .4 % 1) < .5, ID['wrap'], I)); [r.add(circ((x, .80), (.12, .10)), m, .06, 'round', None, .08) for x, m in ((-.9, 'ochre'), (-.64, 'red'), (-.36, 'ochre'), (0, 'jade'), (.3, 'red'), (.6, 'straw'), (.9, 'red'))]; lant(r, 0, 1.30, .12)
def crystal(sd, H_=1.8, n=6):
    def f(r):
        rg = np.random.RandomState(sd)
        for i in range(n): a = -.7 + 1.4 * i / (n - 1) + rg.uniform(-.1, .1); l = H_ * rg.uniform(.5, 1) * (1 - abs(a) * .4); w = .16 * H_ / 1.8 * rg.uniform(.8, 1.3); d = np.array([math.sin(a), math.cos(a)]); q = np.array([d[1], -d[0]]); b = np.array([a * .25, -.05]); r.add(np.array([b - q * w, b + q * w, b + d * l * .82 + q * w * .8, b + d * l, b + d * l * .82 - q * w * .8]), 'crys', w * .8, 'ridge', None, rg.uniform(0, .1))
    return f
PR['crys1'] = (crystal(1), 110, 100, 48, {}); PR['crys2'] = (crystal(4, 1.1, 5), 80, 64, 48, {}); PR['crys3'] = (crystal(8, 3.2, 7), 180, 170, 48, {})
SETS = dict(tomb='sw1 sw2 sw3 sw4 sw5 sw6 bigsword stele1 stele2 lamp0 lantern bones candle altar dead1 dead2 dead3 houseA houseB hut forge well cart sign gate tent fire banner chest chest_o chestg shrine stone bpost crate jar herb thorn grave star', wild='bam1 bam2 bam3 bam4 fern fern2 mossrock redrock snowrock snowpine1 snowpine2 maple1 maple2 stall crys1 crys2 crys3', city='cityA cityB cityC')
def draw(name):
    f, w, h, ppm, kw = PR[name]; r = Rel(); f(r); an = (w // 2, h - 14); im = r.draw(w, h, ppm, an, math.radians(kw.get('ang', 0)), 4, rim=(.75, -.4, .1)); 
    for g in GLOWS:
        if (r.oi == g).any() and IDS[g] in ('lampy', 'lampr', 'gblue', 'gred', 'crys'): im = glow(im, RAMP[IDS[g]][2], 5, .5, [g], r.oi, 3)
    return im, an
def thorns(seed=1, H=2.12, W_=.42):
    """чёрный терновник: стена из колючих ветвей на весь проход"""
    def f(r):
        rg = np.random.RandomState(seed)
        for i in range(9):
            x = rg.uniform(-W_, W_) * .8; P = [(x, -.10)]; n = 6
            for j in range(1, n): P.append((np.clip(P[-1][0] + rg.uniform(-.34, .34), -W_, W_), H * j / (n - 1) + rg.uniform(-.06, .06)))
            C = bez(*P, n=9); w = rg.uniform(.055, .11); z = rg.uniform(0, .10); r.add(strip(C, (w, w * .9, w * .6)), 'night' if i % 3 else 'cinder', w * .5, 'round', None, z)
            for k in range(3, len(C) - 2, 3): a = rg.uniform(0, 6.28); L = rg.uniform(.08, .17); q = C[k] + np.array([math.cos(a), math.sin(a)]) * L; r.add(strip([C[k], q], (.05, .004)), 'night', .03, 'ridge', None, z + .02)
            if i % 2 == 0: c = C[rg.randint(8, len(C) - 6)]; r.add(circ(c, .045), 'gred', .03, 'round', None, z + .05)
    return f
PR['thorn'] = (thorns(3), 70, 130, 48, {})
def star(r):
    """осколок упавшей звезды в воронке"""
    r.add(bez((-.62, -.10, 1), (-.52, .10), (-.30, .05), (0, .09), (.32, .04), (.54, .11), (.64, -.10, 1)), 'cinder', .07, 'round', None, .12); rock(r, -.50, .07, .13, 'cinder', 3, .16); rock(r, .50, .07, .11, 'cinder', 6, .16)
    for a, l, w, m in ((-.62, .62, .10, 'gold'), (.58, .56, .10, 'gold'), (-.28, .98, .12, 'ggold'), (.30, .86, .12, 'ggold'), (.02, 1.30, .15, 'ggold')):
        d = np.array([math.sin(a), math.cos(a)]); q = np.array([d[1], -d[0]]); b = np.array([a * .22, .0]); r.add(np.array([b - q * w, b + q * w, b + d * l * .80 + q * w * .8, b + d * l, b + d * l * .80 - q * w * .8]), m, w * .8, 'ridge', None, .02)
PR['star'] = (star, 84, 88, 48, {})
def grave(r):
    """плита прошлого сторожа: на ней повязан красный шарф"""
    PR['stele1'][0](r); r.add(strip(bez((-.33, .98), (-.10, .90), (.12, .93), (.34, 1.00)), (.09, .11, .11, .09)), 'red', .05, 'round', None, .10); r.add(circ((.24, .95), .07), 'red', .05, 'round', None, .16)
    r.add(strip(bez((.24, .92), (.44, .78), (.50, .56), (.66, .44)), (.08, .12, .11, .03)), 'red', .03, 'smooth', None, .14); r.add(strip(bez((.24, .92), (.36, .70), (.34, .48), (.44, .30)), (.08, .10, .09, .02)), 'blood', .03, 'smooth', None, .12); rock(r, -.46, .16, .14, 'stone', 5, .05)
PR['grave'] = (grave, 90, 84, 48, {})
if __name__ == '__main__':
    import sys
    S = {}
    for s, l in SETS.items():
        A = {}
        for n in l.split(): im, an = draw(n); A[n] = dict(f=[im], anchor=an); S[n] = im
        atlas('p_' + s, A, (0, 0), 1024)
    sel = sys.argv[1].split(',') if len(sys.argv) > 1 else list(S); L = [S[k] for k in sel]; from pack import shelf
    pos, H_ = shelf([(i.shape[1], i.shape[0]) for i in L], 1500); o = np.zeros((H_, 1500, 3), np.uint8); o[:] = (70, 54, 74)
    for im, (x, y) in zip(L, pos): over(o, im, x, y)
    cv2.imwrite('/tmp/sheet.png', o[..., ::-1]); print(o.shape)
