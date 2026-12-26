# Ночной рынок: ворота, лапша, стойка с фонарями-загадками, театр теней, маски, сладости. Атлас p_mkt
from props2 import *
import props2, sys
ext('paper', '#3a2418 #7a5430 #b88a50 #e2bc7c #f8e2ac #fff8dc'); ext('scr', '#6a3410 #b8641c #f0a040 #ffcc70 #ffe8a8 #fff8d8')
P2.clear()
def tas(r, x, z, L=.16, m='red', z0=.12): r.add(strip([(x, z), (x, z - L)], (.05, .07)), m, .02, 'round', None, z0)
def awning(r, x0, x1, z0, z1, m, m2, n=8, d=.10, z=.12):
    r.add(np.vstack([[(x0 + d, z1), (x1 - d, z1)], [(x1, z0)], np.array([(x1 - (x1 - x0) * i / (n * 2), z0 - (.09 if i % 2 else 0.)) for i in range(n * 2 + 1)]), [(x0, z0)]]), m, .08, 'smooth', .05, z, lambda u, v, dd, I: np.where((np.floor((u - x0) / (x1 - x0) * n) % 2) == 0, ID[m2], I))
def board(r, x, z, w, h, m='wood', t='goldb', z0=.16): box(r, x - w / 2 - .05, z - .05, x + w / 2 + .05, z + h + .05, 'goldb', .05, .03, z0); box(r, x - w / 2, z, x + w / 2, z + h, m, .04, .02, z0 + .04); return r
def glyph(r, x, z, s, sd, m='goldb', z0=.24):
    """знаки, похожие на письмо"""
    rg = np.random.RandomState(sd); [r.add(strip([(x + a * s, z + b * s), (x + c * s, z + d * s)], s * .11), m, .01, 'flat', None, z0) for a, b, c, d in [(-.40, .34, .40, .36), (0, .48, 0, -.46), (-.34, .04, .34, .02)][:rg.randint(2, 4)] + [((-.38, -.10, -.14, -.46), (.38, -.10, .14, -.46))[i] for i in range(2)] + [(-.42, -.46 + rg.uniform(0, .1), .42, -.46)][:rg.randint(0, 2)]]
@Q('arch', 330, 250)
def _(r):
    for x in (-2.35, 2.35): box(r, x - .24, -.06, x + .24, .26, 'stone', .10, .05, .02); col(r, x, .2, 3.25, .24, 'crim', .04); [r.add(strip([(x - .13, z), (x + .13, z)], .07), 'goldb', .04, 'round', None, .16) for z in (.42, 2.92)]
    box(r, -2.75, 2.98, 2.75, 3.20, 'crim', .08, .04, .06); box(r, -2.55, 3.32, 2.55, 3.46, 'teal', .06, .04, .05); roof(r, 0, 3.52, 3.9, .62, .85, 'tile', 'tile2', .12, .20); board(r, 0, 2.62, 1.75, .52, 'ink'); [glyph(r, x, 2.88, .36, 3 + i) for i, x in enumerate((-.62, -.20, .22, .64))]
    C = bez((-2.2, 2.92), (-1.1, 2.46), (0, 2.36), (1.1, 2.46), (2.2, 2.92), n=9); r.add(strip(C, .028), 'cinder', .02, 'round', None, .22); [lant(r, x, z, .135, m, .24) for x, z, m in ((-1.72, 2.42, 'lampr'), (-1.15, 2.22, 'lampy'), (1.15, 2.22, 'lampy'), (1.72, 2.42, 'lampr'))]; [lant(r, x, 2.44, .19, 'lampr', .2) for x in (-2.82, 2.82)]
@Q('noodle', 200, 170)
def _(r):
    [r.add(circ((x, .30), .30), 'wood', .06, 'round', None, .02, lambda u, v, d, I, x=x: np.where((np.hypot(u - x, v - .30) > .22) | (np.abs(np.sin(np.arctan2(v - .30, u - x) * 4)) < .22), I, ID['cinder'])) for x in (-1.15, 1.15)]
    box(r, -1.50, .34, 1.50, 1.06, 'wood', .10, .04, .06, planks(.21)); box(r, -1.62, 1.04, 1.62, 1.16, 'bark', .08, .03, .12); [col(r, x, 1.1, 2.62, .075, 'wood', .02) for x in (-1.45, 1.45)]; awning(r, -1.95, 1.95, 2.42, 2.84, 'deepb', 'milk', 9)
    r.add(np.vstack([bez((-.98, 1.44, 1), (-.92, 1.18), (-.72, 1.14, 1), (-.52, 1.18), (-.46, 1.44, 1), n=5)]), 'iron' if 'iron' in ID else 'steel', .14, 'round', None, .12); r.add(circ((-.72, 1.44), (.27, .05)), 'milk', .03, 'round', None, .22); r.add(rect(-.96, .52, -.48, .90), 'cinder', .0, 'flat', None, .16); r.add(bez((-.90, .54, 1), (-.80, .80), (-.72, .66), (-.64, .84), (-.54, .54, 1), n=5), 'lampy', .02, 'round', None, .18)
    for i, x in enumerate((.02, .30, .58)): [r.add(np.vstack([[(x - .12, 1.20 + k * .085), (x + .12, 1.20 + k * .085)], [(x + .07, 1.13 + k * .085), (x - .07, 1.13 + k * .085)]]), 'milk' if (i + k) % 2 else 'deepb', .04, 'round', None, .18 + k * .01) for k in range(1, 4 - i)]
    [r.add(strip([(x, 1.18), (x + .02, 1.52)], .018), 'bam', .01, 'round', None, .16) for x in (.90, .95, 1.0)]; box(r, .84, 1.14, 1.07, 1.36, 'bark', .05, .03, .18); [lant(r, x, 2.02, .15, 'lampr', .16) for x in (-1.72, 1.72)]
    for i in range(4): x = -.66 + i * .44; r.add(np.array([(x - .19, 2.42), (x + .19, 2.42), (x + .18, 1.98), (x - .18, 1.98)]), 'crim', .03, 'smooth', .03, .10); glyph(r, x, 2.20, .24, 20 + i, 'milk', .14)
@Q('rack', 230, 175)
def _(r):
    for x in (-1.85, 0, 1.85): box(r, x - .20, -.05, x + .20, .08, 'wood', .08, .03, .02); col(r, x, .0, 2.72, .085, 'wood', .02)
    [r.add(strip([(-2.15, z), (2.15, z)], .075), 'bark', .05, 'round', None, .05) for z in (2.62, 1.52)]; r.add(strip(bez((-2.36, 2.86), (-2.1, 2.72), (0, 2.76), (2.1, 2.72), (2.36, 2.86), n=6), .11), 'crim', .06, 'round', None, .07); [tas(r, x, 2.70, .22, 'gold') for x in (-2.28, 2.28)]
    [r.add(circ((x, z - .07), .022), 'goldb', .02, 'round', None, .12) for z in (2.62, 1.52) for x in (-1.40, -.70, .70, 1.40)]
@Q('theatre', 250, 200)
def _(r, scr=1):
    box(r, -2.0, -.05, 2.0, .62, 'wood', .10, .04, .04, planks(.25)); r.add(strip([(-2.08, .64), (2.08, .64)], .10), 'goldb', .05, 'round', None, .12); [col(r, x, .5, 2.95, .13, 'crim', .06) for x in (-1.90, 1.90)]
    if scr: r.add(rect(-1.78, .72, 1.78, 2.56), 'scr', .0, 'flat', None, .02, lambda u, v, d, I: I)
    box(r, -1.95, 2.54, 1.95, 2.74, 'crim', .07, .03, .08); roof(r, 0, 2.84, 3.3, .46, .50, 'rtile', 'rtile2', .10, .16)
    for sd in (1, -1): r.add(np.vstack([[(sd * 1.84, 2.56), (sd * 1.05, 2.56)], bez((sd * 1.05, 2.56), (sd * 1.42, 2.10), (sd * 1.62, 1.40), (sd * 1.60, .68), n=7), [(sd * 1.84, .68)]]), 'wine' if 'wine' in ID else 'crim', .10, 'smooth', .05, .10, lambda u, v, d, I: np.where((np.abs(u) * 9 % 1) < .22, ID['crim'], I)); lant(r, sd * 2.22, 1.92, .16, 'lampr', .10); r.add(strip([(sd * 1.9, 2.34), (sd * 2.24, 2.34)], .05), 'wood', .03, 'round', None, .06)
    awning(r, -1.86, 1.86, 2.40, 2.58, 'goldb', 'crim', 10, .0, .14)
P2['theafr'] = (lambda r: P2['theatre'][0](r, 0), 250, 200, 48, {})
@Q('masks', 170, 150)
def _(r):
    [col(r, x, -.05, 2.35, .085, 'wood', .02) for x in (-1.35, 1.35)]; box(r, -1.40, .10, 1.40, .62, 'wood', .10, .04, .04, planks(.22)); [r.add(strip([(-1.42, z), (1.42, z)], .055), 'bark', .04, 'round', None, .04) for z in (.98, 1.52, 2.06)]; awning(r, -1.72, 1.72, 2.26, 2.62, 'crim', 'goldb', 8)
    for i, (x, z, m, e, h) in enumerate(((-1.0, 1.76, 'milk', 'crim', 0), (-.34, 1.78, 'crim', 'goldb', 1), (.34, 1.76, 'foxo', 'milk', 2), (1.0, 1.78, 'jadec', 'goldb', 0), (-1.0, 1.22, 'deepb', 'milk', 1), (-.34, 1.24, 'milk', 'ink', 2), (.34, 1.22, 'goldb', 'crim', 0), (1.0, 1.24, 'violet', 'milk', 1))):
        r.add(bez((x - .19, z + .16, 1), (x, z + .22), (x + .19, z + .16, 1), (x + .17, z - .08), (x, z - .24, 1), (x - .17, z - .08), n=5), m, .07, 'round', None, .10); [r.add(bez((x + s * .04, z + .03, 1), (x + s * .10, z + .07), (x + s * .15, z + .05, 1), (x + s * .10, z + .01), n=4), 'cinder', .0, 'flat', None, .20) for s in (1, -1)]; r.add(strip([(x - .06, z - .11), (x + .06, z - .11)], .03), e, .01, 'flat', None, .20)
        if h == 1: [tri(r, (x + s * .10, z + .16), (x + s * .18, z + .13), (x + s * .20, z + .36), e, .03, .12) for s in (1, -1)]
        if h == 2: [tri(r, (x + s * .06, z + .18), (x + s * .19, z + .12), (x + s * .17, z + .32), m, .03, .09) for s in (1, -1)]
    [r.add(circ((x, .70), (.10, .09)), m, .05, 'round', None, .16) for x, m in ((-1.0, 'gred'), (-.70, 'goldb'), (-.40, 'gcyan'), (.45, 'rose'), (.75, 'jadec'), (1.05, 'foxo'))]; lant(r, -1.62, 1.90, .13, 'lampy', .12); lant(r, 1.62, 1.90, .13, 'lampy', .12)
@Q('sugar', 90, 130)
def _(r):
    box(r, -.40, -.05, .40, .07, 'wood', .08, .03, .02); col(r, 0, .0, 1.30, .08, 'wood', .02); r.add(bez((-.26, 1.18, 1), (-.31, 1.62), (-.22, 2.10, 1), (.22, 2.10, 1), (.31, 1.62), (.26, 1.18, 1), n=5), 'straw', .16, 'round', None, .04, lambda u, v, d, I: np.where((np.sin(u * 60 + v * 14) > .55), ID['bam'], I))
    rg = np.random.RandomState(6)
    for i in range(11): a = -1.9 + i * .38 + rg.uniform(-.08, .08); z = 1.34 + (i * .53 % 1) * .62; d = np.array([math.sin(a), .55 + .3 * math.cos(a)]); p = np.array([d[0] * .20, z]); q = p + d * .52; r.add(strip([p, q], .016), 'bam', .01, 'round', None, .10); [r.add(circ(p + d * (.26 + k * .085), .050), 'gred', .04, 'round', None, .14) for k in range(4)]
@Q('bench', 90, 36)
def _(r): [r.add(strip([(x, -.05), (x * .92, .36)], .07), 'wood', .04, 'round', None, .02) for x in (-.72, .72)]; box(r, -.85, .34, .85, .44, 'bark', .06, .03, .06)
# фонари для загадок: горит и погашен
def lan_shape(k):
    def f(r, on=True):
        P_ = 'paper' if not on else None; m = lambda a: P_ or a
        r.add(strip([(0, .30), (0, .52)], .016), 'cinder', .01, 'flat', None, .02)
        if k == 0: r.add(circ((0, .08), (.24, .25)), m('lampr'), .12, 'round', None, .04, lambda u, v, d, I: np.where((np.abs(u / .24) * 2.6 % 1) < .13, ID['gold' if on else 'bark'], I))
        if k == 1: r.add(np.array([(-.19, .28), (.19, .28), (.23, -.16), (-.23, -.16)]), m('lampy'), .08, 'smooth', .05, .04, lambda u, v, d, I: np.where((np.abs(np.abs(u) - .10) < .014) | (np.abs(v - .06) < .014), ID['wood'], I))
        if k == 2: [r.add(bez((0, -.14, 1), (math.sin(a) * .16 - .02, .0), (math.sin(a) * .30, .10 + .18 * math.cos(a), 1), (math.sin(a) * .10, .12), n=5), m('rose'), .05, 'round', None, .03 + .012 * (3 - abs(i - 3))) for i, a in enumerate(np.linspace(-1.35, 1.35, 7))]; r.add(circ((0, .02), .10), m('lampy'), .05, 'round', None, .10)
        if k == 3: r.add(bez((-.28, .06, 1), (-.10, .24), (.12, .16), (.22, .06), (.12, -.06), (-.10, -.12), n=6), m('foxo'), .08, 'round', None, .04, lambda u, v, d, I: np.where(np.sin(u * 46) * np.sin(v * 46) > .45, ID['goldb' if on else 'bark'], I)); r.add(np.array([(.18, .06), (.36, .22), (.32, .06), (.36, -.10)]), m('gred'), .03, 'ridge', None, .05); r.add(circ((-.18, .09), .025), 'cinder', .0, 'flat', None, .16)
        if k == 4: a = np.linspace(math.pi / 2, math.pi * 2.5, 11)[:10]; q = np.where(np.arange(10) % 2 == 0, .28, .13); r.add(np.column_stack([np.cos(a) * q, .06 + np.sin(a) * q]), m('ggold'), .08, 'smooth', .06, .04)
        if k == 5: r.add(circ((0, .04), (.20, .22)), m('gcyan'), .10, 'round', None, .04, lambda u, v, d, I: np.where((np.abs(np.sin(v * 24 + u * 8)) < .20), ID['milk' if on else 'bark'], I)); [r.add(circ((s * .10, .28), (.05, .12)), m('gcyan'), .04, 'round', None, .03) for s in (1, -1)]
        tas(r, 0, -.16, .16, 'red' if on else 'bark', .04); r.add(rect(-.07, -.36, .07, -.62), 'milk' if on else 'paper', .01, 'flat', None, .05, lambda u, v, d, I: np.where((np.abs(((v + .62) / .055 % 1) - .5) < .22) & (np.abs(u) < .045), ID['ink'], I))
    return f
for i in range(6): P2[f'lan{i}'] = (lan_shape(i), 48, 70, 48, {}); P2[f'lof{i}'] = ((lambda g: lambda r: g(r, False))(lan_shape(i)), 48, 70, 48, {})
@Q('strand', 330, 84)
def _(r):
    C = bez((-3.32, 1.34), (-1.7, .78), (0, .64), (1.7, .78), (3.32, 1.34), n=13); r.add(strip(C, .026), 'cinder', .02, 'round', None, .02); n = 9
    for i in range(n): u = (i + .5) / n; j = u * (len(C) - 1); k = int(j); q = C[k][:2] + (C[k + 1][:2] - C[k][:2]) * (j - k); lant(r, q[0], q[1] - .18, (.105, .085, .12)[i % 3], ('lampr', 'lampy', 'lampr', 'lampy')[i % 4], .04)
@Q('skl', 30, 40)
def _(r): r.add(np.array([(-.15, .02), (.15, .02), (.20, .42), (.10, .54), (-.10, .54), (-.20, .42)]), 'lampy', .08, 'smooth', .05, .02, lambda u, v, d, I: np.where(np.abs(v - .30) < .02, ID['lampr'], I)); r.add(rect(-.12, -.03, .12, .03), 'lampr', .02, 'flat', None, .05)
def draw3(n):
    PR[n] = P2[n]; f, w, h, ppm, kw = P2[n]; r = Rel(); f(r); an = (w // 2, h - 14) if not n.startswith(('lan', 'lof')) else (w // 2, 8); an = (w // 2, 34) if n.startswith(('lan', 'lof')) else an; im = r.draw(w, h, ppm, an, 0, 4, rim=(.75, -.4, .1))
    for g in GLOWS:
        if (r.oi == g).any() and IDS[g] in ('lampy', 'lampr', 'gred', 'gcyan', 'ggold'): im = glow(im, RAMP[IDS[g]][2], 5, .45, [g], r.oi, 3)
    return im, an
if __name__ == '__main__':
    from multiprocessing import Pool; sel = sys.argv[1].split(',') if len(sys.argv) > 1 else list(P2)
    with Pool(2) as p: R_ = dict(zip(sel, p.map(draw3, sel, 1)))
    if len(sys.argv) < 2: atlas('p_mkt', {n: dict(f=[R_[n][0]], anchor=R_[n][1]) for n in P2}, (0, 0), 1024)
    print(sheet([R_[n][0] for n in sel], 8, 1))
