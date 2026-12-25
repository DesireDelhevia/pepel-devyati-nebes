# Предметы обновления: лавка портнихи, новогодняя деревня, Драконье море
from props import *
import props, sys
GLOWS |= {ID['gcyan']}
P2 = {}
def Q(name, w, h, ppm=48, **kw):
    def d(f): P2[name] = (f, w, h, ppm, kw); return f
    return d
def tri(r, a, b, c, m, h=.04, z=0.): r.add(np.array([a, b, c], float), m, h, 'ridge', None, z)
# ── портниха ──
@Q('dummy', 70, 110)
def _(r):
    col(r, 0, -.05, .62, .08, 'wood', .0); r.add(strip([(-.28, -.02), (.28, -.02)], .08), 'wood', .04, 'round', None, .02); r.add(np.array([(-.15, 1.62), (.15, 1.62), (.52, 1.30), (.60, .86), (.42, .80), (.30, 1.10), (.36, .30), (-.36, .30), (-.30, 1.10), (-.42, .80), (-.60, .86), (-.52, 1.30)]), 'crim', .10, 'smooth', .10, .02); r.add(np.array([(-.13, 1.63), (.13, 1.63), (.02, 1.18), (-.02, 1.18)]), 'milk', .02, 'flat', None, .12); r.add(strip([(-.15, 1.62), (.04, 1.14), (.02, .32)], .055), 'goldb', .03, 'round', None, .13); r.add(strip([(.15, 1.62), (-.02, 1.18)], .055), 'goldb', .03, 'round', None, .13); r.add(rect(-.29, 1.02, .29, 1.13), 'goldb', .03, 'round', None, .13); r.add(rect(-.37, .28, .37, .37), 'goldb', .03, 'round', None, .11); r.add(circ((0, 1.74), .07), 'wood', .05, 'round', None, .02)
@Q('rolls', 110, 70)
def _(r):
    box(r, -.95, -.03, .95, .10, 'wood', .05, .03, .0); [box(r, x - .05, -.03, x + .05, .95, 'wood', .04, .03, .0) for x in (-.92, .92)]; box(r, -.95, .52, .95, .58, 'wood', .04, .02, .02)
    for i, (x, z, m) in enumerate(((-.62, .22, 'violet'), (-.20, .22, 'jadec'), (.22, .22, 'deepb'), (.62, .22, 'crim'), (-.55, .71, 'goldb'), (-.12, .71, 'rose'), (.32, .71, 'frost'), (.70, .70, 'milk'))): r.add(circ((x, z), (.19, .13)), m, .08, 'round', None, .05); r.add(circ((x, z), (.055, .045)), 'wood', .02, 'flat', None, .13)
# ── новый год ──
def nytree(r):
    q = Rel(); PR['snowpine1'][0](q); r.L = [(p * [1., 1.], m, h, pr, b, z, pat, hole) for p, m, h, pr, b, z, pat, hole in q.L]; rg = np.random.RandomState(4)
    for i in range(6):
        t = i / 5; z = 4.6 * (.17 + .66 * t); w = 4.6 * .30 * (1 - t * .80); r.add(strip(bez((-w, z + .12), (0, z - .16), (w, z + .10), n=8), .035), 'goldb', .02, 'round', None, .24)
        for x in np.linspace(-w * .82, w * .82, 5 - i // 2): lant(r, x + rg.uniform(-.06, .06), z - .10 - .08 * (1 - (x / w) ** 2), .095, 'lampr' if (i + int(x * 9)) % 2 else 'lampy', .25)
    a = np.linspace(math.pi / 2, math.pi * 2.5, 11)[:10]; k = np.where(np.arange(10) % 2 == 0, .30, .13); r.add(np.column_stack([np.cos(a) * k, 4.95 + np.sin(a) * k]), 'ggold', .06, 'smooth', .06, .28)
P2['nytree'] = (nytree, 200, 290, 48, {})
@Q('gifts', 100, 60)
def _(r):
    for x, w, h, m, t, z in ((-.52, .56, .44, 'crim', 'goldb', .0), (.10, .50, .60, 'deepb', 'silver', .02), (.62, .44, .34, 'jadec', 'goldb', .04), (-.18, .36, .26, 'violet', 'milk', .10)): box(r, x - w / 2, -.03, x + w / 2, h, m, .08, .04, z); r.add(strip([(x, -.03), (x, h)], .08), t, .02, 'round', None, z + .08); r.add(strip([(x - w / 2, h * .55), (x + w / 2, h * .55)], .07), t, .02, 'round', None, z + .08); [r.add(bez((x, h, 1), (x + s * .10, h + .12), (x + s * .18, h + .04), (x, h, 1), n=5), t, .03, 'round', None, z + .06) for s in (1, -1)]
@Q('snowm', 80, 100)
def _(r):
    r.add(circ((0, .34), (.46, .42)), 'snowm', .18, 'round', None, .0); r.add(circ((0, .94), (.33, .31)), 'snowm', .16, 'round', None, .05); r.add(circ((.02, 1.36), (.23, .22)), 'snowm', .12, 'round', None, .10); [r.add(circ((x, 1.42), .032), 'ink', .01, 'round', None, .24) for x in (.05, .17)]; tri(r, (.12, 1.37), (.12, 1.29), (.36, 1.31), 'foxo', .03, .24); r.add(strip(bez((-.20, 1.18), (.02, 1.10), (.22, 1.18)), .10), 'crim', .05, 'round', None, .22); r.add(strip(bez((-.14, 1.16), (-.30, 1.0), (-.26, .80)), (.09, .07)), 'crim', .04, 'round', None, .20); r.add(np.array([(-.42, 1.50), (.46, 1.50), (.10, 1.74), (-.06, 1.74)]), 'straw', .06, 'smooth', .08, .22); r.add(strip([(.28, .80), (.62, .98)], .05), 'cinder', .03, 'round', None, .12); r.add(np.array([(.58, .90), (.66, .90), (.66, 1.72), (.62, 1.84), (.58, 1.72)]), 'sword', .03, 'ridge', None, .13); r.add(rect(.50, 1.02, .74, 1.08), 'bronze', .03, 'round', None, .15)
@Q('garl', 190, 70)
def _(r):
    [col(r, x, -.05, 1.12, .07, 'wood', .0) for x in (-1.85, 1.85)]; C = bez((-1.85, 1.08), (-.9, .74), (0, .66), (.9, .74), (1.85, 1.08), n=8); r.add(strip(C, .03), 'cinder', .02, 'round', None, .03); [lant(r, C[i][0], C[i][1] - .17, .10, ('lampr', 'lampy', 'lampr')[j % 3], .05) for j, i in enumerate(range(2, len(C) - 1, 4))]
# ── море ──
def bone(r, C, w, z=0.): r.add(strip(C, w), 'bone', float(np.max(w)) * .5, 'round', None, z)
@Q('ribs', 420, 260)
def _(r):
    bone(r, bez((-4.1, -.2), (-2.6, .24), (0, .34), (2.8, .20), (4.1, -.25), n=9), (.24, .38, .40, .34, .18), .10); [r.add(np.array([(x - .16, .36), (x + .16, .36), (x + .04, .74)]), 'bone', .10, 'ridge', None, .16) for x in np.arange(-2.9, 3.2, .62)]
    for i, x in enumerate(np.arange(-3.0, 3.1, 1.02)): H_ = 4.5 - abs(x) * .55; bone(r, bez((x, .2), (x - .75, H_ * .42), (x - .55, H_ * .84), (x + .42, H_), (x + 1.0, H_ * .94), n=9), (.26, .30, .26, .17, .03), .05 if i % 2 else .02)
@Q('ribs2', 240, 170)
def _(r):
    for i, x in enumerate((-1.5, -.6, .35, 1.3)): H_ = 2.9 - abs(x + .3) * .5; bone(r, bez((x, -.1), (x - .45, H_ * .45), (x - .30, H_ * .85), (x + .40, H_), n=9), (.20, .22, .18, .03), .02 * (i % 2))
@Q('dskull', 270, 170)
def _(r):
    r.add(bez((-2.3, .1, 1), (-2.0, 1.25), (-1.1, 1.85), (-.1, 1.55), (.9, 1.05), (1.9, 1.10), (2.5, .74), (2.45, .30, 1), (1.6, .34), (.5, .28), (-.6, -.1, 1), n=8), 'bone', .42, 'smooth', .50, .0); r.add(bez((-.75, 1.05, 1), (-.20, 1.38), (.35, 1.02, 1), (-.05, .72), n=6), 'ink', .0, 'flat', None, .40); r.add(circ((-.12, 1.0), .10), 'gcyan', .04, 'round', None, .44); r.add(circ((2.12, .86), (.13, .10)), 'ink', .0, 'flat', None, .40); [tri(r, (x - .10, .34), (x + .10, .34), (x + .02, .34 - l), 'bone', .06, .30) for x, l in ((2.2, .62), (1.85, .40), (1.5, .38), (1.15, .36), (.8, .34), (.45, .30))]; [bone(r, bez(*P_, n=8), w, .30) for P_, w in ((((-1.2, 1.6), (-1.9, 2.4), (-2.6, 2.7)), (.26, .18, .03)), (((-1.75, 2.2), (-1.8, 2.7), (-1.6, 3.0)), (.14, .03)))]; r.add(bez((-1.7, .12, 1), (-.4, -.02), (1.2, .10), (2.2, .22, 1), (2.1, -.12), (.4, -.25), (-1.4, -.25, 1), n=7), 'bone', .16, 'smooth', .16, .10); r.add(strip(bez((-2.2, .35), (-1.9, .9), (-1.3, 1.2)), (.12, .10, .02)), 'moss', .04, 'round', None, .44)
def hullp(u, v, d, I): I = np.where((v / .19 % 1) < .13, ID['cinder'], I); return np.where(((u + (np.floor(v / .19) % 3) * .31) / .95 % 1) < .02, ID['cinder'], I)
@Q('wreckA', 400, 330)
def _(r):
    r.add(strip([(-.6, .6), (-1.0, 6.0)], (.26, .12)), 'wood', .10, 'round', None, .0); r.add(strip([(-2.2, 4.7), (.75, 4.3)], .12), 'wood', .06, 'round', None, .04); r.add(np.array([(-2.05, 4.62), (.55, 4.26), (.40, 3.4), (.62, 2.7), (.05, 2.95), (-.30, 2.2), (-.75, 2.9), (-1.2, 2.35), (-1.65, 3.2), (-1.9, 3.7)]), 'wrap', .10, 'smooth', .24, .02, lambda u, v, d, I: np.where((np.abs(np.hypot(u + .7, v - 3.7) - .38) < .06), ID['crim'], np.where((v / .5 % 1) < .05, ID['ash'], I)))
    r.add(bez((-3.7, 2.35, 1), (-3.2, .9), (-2.2, -.25, 1), (2.0, -.30, 1), (2.2, .4), (1.7, .7), (2.1, 1.1), (1.6, 1.35), (1.9, 1.7, 1), (-1.4, 1.45), (-3.0, 1.9), n=6), 'wood', .34, 'smooth', .40, .06, hullp); r.add(strip(bez((-3.85, 2.45), (-3.0, 1.92), (-1.4, 1.50), (1.8, 1.72), n=8), (.14, .16)), 'bark', .06, 'round', None, .30); [r.add(circ((x, z), .15), 'ink', .0, 'flat', None, .34) for x, z in ((-2.0, 1.0), (-1.1, .9), (-.2, .9), (.7, .95))]; [r.add(strip(bez((x, .2), (x + .15, .9), (x + .02, 1.9 - i * .2), n=6), (.16, .14, .06)), 'bark', .06, 'round', None, .12) for i, x in enumerate((2.2, 2.7, 3.2))]; [r.add(strip(bez((x, 1.5), (x + .04, 1.0), (x - .03, .6)), (.05, .08, .02)), 'moss', .03, 'round', None, .36) for x in (-2.6, -1.6, .3, 1.3)]
@Q('wreckB', 230, 190)
def _(r):
    r.add(bez((-1.9, .1, 1), (-1.0, .9), (.4, 1.9), (1.9, 3.0, 1), (1.8, 1.7), (1.3, .5), (.7, -.3, 1), (-1.7, -.3, 1), n=7), 'wood', .30, 'smooth', .36, .0, hullp); r.add(strip(bez((-1.9, .15), (.4, 1.95), (2.0, 3.1), n=8), .16), 'bark', .07, 'round', None, .20); r.add(circ((.55, 1.0), .26), 'ink', .0, 'flat', None, .26); r.add(strip([(1.1, 2.0), (2.1, 3.35)], (.12, .05)), 'wood', .05, 'round', None, .24); [r.add(strip(bez((x, z), (x + .05, z - .5), (x - .02, z - .9)), (.06, .08, .02)), 'moss', .03, 'round', None, .30) for x, z in ((.0, 1.4), (.9, 2.0), (-.8, .8))]
def stilt(w, lit, sd):
    def f(r):
        [col(r, x, -.6, 1.55, .13, 'wood', -.02) for x in np.linspace(-w / 2, w / 2, 4)]; [r.add(strip([(a, 0.1), (b, 1.3)], .06), 'wood', .03, 'round', None, -.03) for a, b in ((-w / 2, -w / 6), (w / 2, w / 6))]; box(r, -w / 2 - .35, 1.45, w / 2 + .35, 1.62, 'wood', .08, .04, .08, planks(.22)); q = Rel(); house(q, w * .88, 1.45, lit, 'wood', tile=('straw', 'ochre'), sd=sd); r.L += [(p + [0, 1.62], m, h, pr, b, z, (lambda pt: (lambda u, v, d, I: pt(u, v - 1.62, d, I)))(pat) if pat else None, [k + [0, 1.62] for k in hole] if hole else None) for p, m, h, pr, b, z, pat, hole in q.L]; lant(r, w / 2 + .18, 2.70, .13); r.add(strip([(-w / 2 - .30, 1.5), (-w / 2 - .34, -.2)], .05), 'wood', .03, 'round', None, .06); r.add(strip([(-w / 2 - .08, 1.5), (-w / 2 - .12, -.2)], .05), 'wood', .03, 'round', None, .06); [r.add(strip([(-w / 2 - .32, z), (-w / 2 - .08, z)], .04), 'wood', .02, 'round', None, .07) for z in np.arange(.0, 1.5, .24)]
    return f
P2['stiltA'] = (stilt(2.9, (1, 0), 0), 230, 240, 48, {}); P2['stiltB'] = (stilt(3.6, (1, 1, 0), 1), 260, 250, 48, {})
@Q('pierp', 50, 110)
def _(r): col(r, 0, -.6, 1.05, .16, 'wood', .02); r.add(strip([(-.11, .62), (.11, .66)], .10), 'straw', .05, 'round', None, .08); col(r, 0, 1.0, 1.7, .06, 'wood', .02); r.add(strip([(0, 1.66), (.26, 1.70)], .05), 'wood', .03, 'round', None, .03); lant(r, .26, 1.36, .12, 'lampy', .06)
@Q('ferry', 300, 150)
def _(r):
    r.add(bez((-2.5, 1.0, 1), (-1.9, .30), (-1.2, -.08), (1.2, -.08), (1.95, .34), (2.6, 1.15, 1), (1.7, .72), (0, .55), (-1.7, .62), n=8), 'wood', .20, 'smooth', .22, .06, lambda u, v, d, I: np.where((v / .17 % 1) < .14, ID['cinder'], I)); r.add(strip(bez((-2.55, 1.05), (-1.7, .64), (0, .56), (1.7, .74), (2.65, 1.2), n=8), .10), 'bark', .06, 'round', None, .22); [col(r, x, .5, 1.75, .07, 'wood', .02) for x in (-1.0, .75)]; r.add(bez((-1.35, 1.62, 1), (-1.0, 2.05), (-.1, 2.20), (.75, 2.05), (1.1, 1.62, 1), (-.1, 1.80), n=7), 'straw', .12, 'smooth', .12, .05, lambda u, v, d, I: np.where((u / .16 % 1) < .16, ID['ochre'], I)); r.add(strip([(2.35, 1.05), (2.45, 2.0)], .05), 'wood', .03, 'round', None, .0); r.add(strip([(2.45, 2.0), (2.68, 2.02)], .04), 'wood', .03, 'round', None, .0); lant(r, 2.68, 1.70, .13, 'lampy', .04); box(r, -.4, .48, .1, .90, 'wood', .05, .03, .04, planks(.12))
@Q('net', 180, 120)
def _(r):
    [col(r, x, -.05, 1.95, .08, 'wood', .0) for x in (-1.6, 1.6)]; r.add(strip([(-1.75, 1.85), (1.75, 1.85)], .06), 'wood', .03, 'round', None, .03); H_ = []; r.add(np.vstack([[(-1.5, 1.84), (1.5, 1.84)], bez((1.5, .95), (.75, .45), (0, .30), (-.75, .45), (-1.5, .95), n=6)]), 'ash', .02, 'smooth', .04, .01, lambda u, v, d, I: np.where((((u + v) / .15 % 1) < .30) | (((u - v) / .15 % 1) < .30), I, ID['cinder'])); [r.add(bez((x, z, 1), (x + .17, z + .10), (x + .36, z, 1), (x + .17, z - .10), n=6), m, .04, 'round', None, .06) or tri(r, (x + .02, z), (x - .12, z + .09), (x - .12, z - .09), m, .03, .05) for x, z, m in ((-.9, 1.25, 'silver'), (-.1, 1.0, 'frost'), (.55, 1.32, 'silver'), (-.35, .62, 'silver'))]
def coral(m, sd, H_=1.2, n=5):
    def f(r):
        rg = np.random.RandomState(sd)
        def br(o, a, l, w, k):
            q = o + np.array([math.sin(a), math.cos(a)]) * l; r.add(strip(bez(tuple(o), tuple((o + q) / 2 + rg.uniform(-.05, .05, 2)), tuple(q), n=5), (w, w * .72)), m, w * .5, 'round', None, rg.uniform(0, .06)); r.add(circ(tuple(q), w * .42), m, w * .4, 'round', None, .06)
            if k: [br(q, a + s * rg.uniform(.35, .75), l * rg.uniform(.6, .85), w * .72, k - 1) for s in (1, -1)]
        [br(np.array([(i - n / 2 + .5) * .16, -.05]), (i - n / 2 + .5) * .30, H_ * rg.uniform(.34, .5), .13, 2) for i in range(n)]
    return f
P2['corA'] = (coral('foxo', 2), 110, 90, 48, {}); P2['corB'] = (coral('rose', 7, 1.0, 4), 90, 76, 48, {}); P2['corC'] = (coral('gcyan', 11, 1.3, 3), 90, 90, 48, {})
@Q('clam', 90, 60)
def _(r): r.add(bez((-.62, .12, 1), (-.60, .60), (-.25, .86), (.25, .86), (.60, .60), (.62, .12, 1), n=6), 'frost', .10, 'smooth', .16, .0, lambda u, v, d, I: np.where((np.abs(np.sin(np.arctan2(u, v + .1) * 11)) < .25), ID['deepb'], I)); r.add(circ((0, .22), (.50, .14)), 'rose', .02, 'round', None, .06); r.add(circ((0, .33), .15), 'milk', .10, 'round', None, .12); r.add(bez((-.64, .16, 1), (-.45, -.06), (0, -.12), (.45, -.06), (.64, .16, 1), (0, .10), n=6), 'frost', .10, 'smooth', .10, .14)
@Q('anch', 120, 140)
def _(r): T3 = lambda P_: np.column_stack([np.asarray(P_)[:, 0] * .93 - np.asarray(P_)[:, 1] * .36, np.asarray(P_)[:, 0] * .36 + np.asarray(P_)[:, 1] * .93]); r.add(T3(strip([(0, .2), (0, 2.1)], .15)), 'plate', .08, 'round', None, .04); r.add(T3(strip([(-.45, 1.72), (.45, 1.72)], .11)), 'bark', .06, 'round', None, .09); r.add(T3(circ((0, 2.22), .17)), 'plate', .06, 'smooth', .05, .04, None, [T3(circ((0, 2.22), .09))]); r.add(T3(strip(bez((-.85, .75), (-.55, .20), (0, .0), (.55, .20), (.85, .75), n=8), (.05, .17, .20, .17, .05))), 'plate', .09, 'round', None, .03); [r.add(T3([(s * .72, .62), (s * 1.02, .66), (s * .84, 1.0)]), 'plate', .05, 'ridge', None, .06) for s in (1, -1)]; r.add(strip(bez((-.65, 1.5), (-.5, 1.0), (-.7, .5)), (.06, .10, .02)), 'moss', .04, 'round', None, .14); rock(r, .35, .7, .3, 'stone', 3, .12)
def basalt(L, sd):
    def f(r):
        rg = np.random.RandomState(sd)
        for x, w, h, z in L: r.add(np.array([(x - w / 2, -.2), (x + w / 2, -.2), (x + w / 2, h), (x + w * .28, h + .10), (x - w * .28, h + .10), (x - w / 2, h)]), 'dusk', .12, 'smooth', .07, z, lambda u, v, d, I, x=x, w=w, s=rg.uniform(0, 3): np.where((np.abs(u - x - w * .18) < .018) | ((v + s) / .85 % 1 < .035), ID['night'], I)); r.add(np.array([(x - w / 2, h), (x - w * .28, h + .10), (x + w * .28, h + .10), (x + w / 2, h), (x + w * .28, h - .07), (x - w * .28, h - .07)]), 'ash', .02, 'smooth', .02, z + .12)
    return f
P2['basA'] = (basalt(((-1.2, .56, 1.6, 0), (-.7, .54, 2.8, .02), (-.18, .56, 3.9, .04), (.36, .54, 3.1, .02), (.86, .54, 2.0, .05), (1.32, .50, .9, .08), (-1.62, .46, .7, .08)), 2), 190, 220, 48, {}); P2['basB'] = (basalt(((-.6, .5, 1.0, 0), (-.12, .5, 1.9, .03), (.36, .5, 1.3, .05), (.82, .46, .5, .08)), 5), 110, 120, 48, {})
@Q('light', 230, 480)
def _(r):
    rock(r, -.9, 1.6, .7, 'dusk', 3, .10); rock(r, 1.0, 1.4, .6, 'dusk', 5, .10); r.add(np.array([(-1.15, -.2), (1.15, -.2), (.72, 6.6), (-.72, 6.6)]), 'stone', .34, 'smooth', .50, .0, lambda u, v, d, I: np.where((v / .42 % 1 < .06) | (((u + (np.floor(v / .42) % 2) * .3) / .6 % 1) < .045), ID['cinder'], I)); [window(r, 0, z, .42, .62, .30, i != 1) for i, z in enumerate((1.6, 3.3, 5.0))]; r.add(rect(-.34, -.1, .34, .95), 'wood', .04, 'smooth', .03, .30, planks(.14)); box(r, -1.0, 6.5, 1.0, 6.74, 'wood', .10, .04, .20); [col(r, x, 6.7, 7.75, .08, 'wood', .10) for x in (-.72, -.25, .25, .72)]; r.add(bez((0, 7.72, 1), (.22, 7.35), (.34, 7.05), (.0, 6.80), (-.34, 7.05), (-.22, 7.35), n=6), 'lampy', .08, 'smooth', .10, .06); roof(r, 0, 7.75, 1.7, .72, .34, 'rtile', 'rtile2')
@Q('sbell', 130, 160)
def _(r): [r.add(strip([(x, -.1), (x * .82, 2.55)], .15), 'wood', .07, 'round', None, .0) for x in (-1.0, 1.0)]; r.add(strip([(-1.15, 2.5), (1.15, 2.5)], .17), 'wood', .08, 'round', None, .05); r.add(bez((-.50, .62, 1), (-.46, 1.3), (-.36, 1.9), (0, 2.14), (.36, 1.9), (.46, 1.3), (.50, .62, 1), n=7), 'bronze', .20, 'smooth', .26, .06, lambda u, v, d, I: np.where((np.abs(v - .86) < .04) | (np.abs(v - 1.62) < .04) | ((np.abs(np.abs(u) - .0) < .03) & (v > .9) & (v < 1.6)), ID['teal'], I)); r.add(rect(-.55, .54, .55, .68), 'bronze', .06, 'round', None, .12); r.add(strip([(0, 2.1), (0, 2.45)], .12), 'bronze', .05, 'round', None, .04); [r.add(strip(bez((x, 1.9), (x + .05, 1.4), (x, 1.0)), (.05, .08, .02)), 'moss', .03, 'round', None, .27) for x in (-.2, .28)]
@Q('sgate', 380, 300)
def _(r):
    for x, h in ((-2.9, 2.2), (-1.7, 3.9), (1.7, 3.9), (2.9, 3.0)): r.add(np.array([(x - .24, -.1), (x + .24, -.1), (x + .20, h), (x - .20, h)]), 'marb', .16, 'round', None, .04, lambda u, v, d, I, x=x: np.where((np.abs(((u - x) / .11) % 1) < .16), ID['ash'], I)); box(r, x - .36, -.1, x + .36, .28, 'marb', .12, .05, .10); box(r, x - .34, h - .06, x + .34, h + .20, 'marb', .10, .04, .10)
    r.add(np.array([(-2.35, 4.05), (2.3, 4.05), (2.3, 4.42), (1.2, 4.50), (.9, 4.34), (.4, 4.52), (-2.35, 4.50)]), 'marb', .14, 'smooth', .06, .12, lambda u, v, d, I: np.where((np.abs(v - 4.25) < .05) & ((u / .30 % 1) < .55), ID['teal'], I)); r.add(circ((0, 4.28), .22), 'gcyan', .08, 'round', None, .22); [r.add(strip(bez((x, 4.05), (x + .06, 3.6), (x - .04, 3.2)), (.07, .11, .02)), 'moss', .04, 'round', None, .22) for x in (-1.2, -.3, .8, 1.3)]; rock(r, -2.3, .7, .3, 'marb', 3, .16); rock(r, 2.3, .8, .34, 'marb', 6, .16)
@Q('weed', 50, 80)
def _(r): [r.add(strip(bez((x, -.05), (x + b, .45), (x - b, .9), (x + b * .6, 1.2 + .15 * i), n=7), (.09, .11, .09, .02)), 'moss' if i % 2 else 'teal', .04, 'round', None, .01 * i) for i, (x, b) in enumerate(((-.22, .10), (-.05, -.12), (.12, .10), (.26, -.08)))]
@Q('degg', 60, 70)
def _(r): [r.add(strip(bez((x, -.05), (x * 1.5, .10), (x * 1.9, .26)), (.07, .02)), 'straw', .03, 'round', None, .14) for x in (-.30, -.18, -.06, .08, .2, .32)]; r.add(bez((0, 1.10, 1), (.30, .82), (.38, .42), (.24, .06), (-.24, .06), (-.38, .42), (-.30, .82), n=7), 'jadec', .22, 'round', None, .02, lambda u, v, d, I: np.where((((v * 9) % 1) < .22 + .3 * (np.abs(((u * 9 + (np.floor(v * 9) % 2) * .5) % 1) - .5) * 2) ** 2) & (d > .03), ID['goldb'], I))
SEA = 'ribs ribs2 dskull wreckA wreckB stiltA stiltB pierp ferry net corA corB corC clam anch basA basB light sbell sgate weed degg'.split()
def draw2(n):
    PR[n] = P2[n]; f, w, h, ppm, kw = P2[n]; r = Rel(); f(r); an = (w // 2, h - 14); im = r.draw(w, h, ppm, an, math.radians(kw.get('ang', 0)), 4, rim=(.75, -.4, .1))
    for g in GLOWS:
        if (r.oi == g).any() and IDS[g] in ('lampy', 'lampr', 'gblue', 'gred', 'crys', 'gcyan'): im = glow(im, RAMP[IDS[g]][2], 5, .5, [g], r.oi, 3)
    return im, an
if __name__ == '__main__':
    from multiprocessing import Pool; sel = sys.argv[1].split(',') if len(sys.argv) > 1 else list(P2)
    with Pool(2) as p: R_ = dict(zip(sel, p.map(draw2, sel, 1)))
    if len(sys.argv) < 2: atlas('p_new', {n: dict(f=[R_[n][0]], anchor=R_[n][1]) for n in P2 if n not in SEA}, (0, 0), 512); atlas('p_sea', {n: dict(f=[R_[n][0]], anchor=R_[n][1]) for n in SEA}, (0, 0), 1024)
    print(sheet([R_[n][0] for n in sel], 8, 1))
