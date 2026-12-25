# Трактаты (обложки, страницы), эликсиры, портреты
from mobs import *; import boss, uiart; from boss import horns; import anim2
from props import *; from pack import atlas
from uiart import U, T1
# ── обложки ──────────────────────────────────────────────────────────
def glyph(r, name, o, k, z, m=None):
    q = Rel(); U['ar_' + name][0](q) if 'ar_' + name in U else U[name][0](q)
    for (p, mm, h, pr, b, zz, pat, hole) in q.L: r.add(p * k + np.asarray(o), m or mm, h * k * .6, pr if pr != 'flat' else 'smooth', b, z + zz * k, None, [a * k + np.asarray(o) for a in hole] if hole else None)
def cover(kind, m1, m2, g, sd=0, gm='gold'):
    r = Rel(); rg = np.random.RandomState(sd)
    if kind == 'book':
        r.add(rect(-.74, -.98, .74, .98), m1, .07, 'smooth', .05, 0, lambda u, v, d, I: np.where((np.sin(u * 60 + np.sin(v * 40)) * np.sin(v * 57) > .86) & (d > .10), ID[m2], I)); r.add(rect(.68, -.93, .80, .93), 'paper', .04, 'smooth', .02, -.02, lambda u, v, d, I: np.where((u / .022 % 1) < .4, ID['ochre'], I)); r.add(rect(-.40, .10, .30, .82) * 1., 'paper', .03, 'smooth', .03, .05); glyph(r, g, (-.05, .46), .66, .07); r.add(rect(-.16, -.78, .12, -.04), 'paper', .02, 'smooth', .02, .05, lambda u, v, d, I: np.where((np.abs(u + .02) < .08) & ((v / .18 % 1) > .28) & (np.sin(np.floor(u * 40) * 3 + np.floor(v * 30) * 5) > -.25), ID['black'], I)); [r.add(strip([(-.76, z), (-.52, z)], .035), 'wrap', .03, 'round', None, .06) for z in (-.8, -.4, 0, .4, .8)]; r.add(strip([(-.54, -.84), (-.54, .84)], .03), 'wrap', .03, 'round', None, .06)
    if kind == 'scroll':
        r.add(rect(-.66, -.70, .66, .70), 'paper', .03, 'smooth', .05, 0, lambda u, v, d, I: np.where((np.abs(u) > .50) & (np.abs(u) < .54), ID[m2], I)); glyph(r, g, (0, .06), .84, .04); [r.add(strip([(-.78, z), (.78, z)], .22), m1, .09, 'round', None, .05, lambda u, v, d, I: np.where((np.abs(u) > .60) & (np.abs(u) < .66), ID['gold'], I)) for z in (.80, -.80)]; [r.add(circ((s * .84, z), (.07, .10)), 'gold', .06, 'round', None, .07) for s in (1, -1) for z in (.80, -.80)]; tassel(r, .62, -.86, m2, .22, sd, 'gold')
    if kind == 'slips':
        for i in range(8): x = -.70 + i * .20; r.add(rect(x - .088, -.86 + rg.uniform(-.04, .04), x + .088, .86 + rg.uniform(-.04, .04)), 'bam' if m1 == 'bam' else 'straw', .05, 'round', None, 0, lambda u, v, d, I, x=x: np.where((np.abs(u - x) < .035) & ((v / .15 % 1) > .4) & (np.abs(v) < .66) & (np.sin(np.floor(v / .15) * 7 + x * 31) > -.4), ID['black'], I))
        [r.add(strip([(-.80, z), (.80, z)], .055), m2, .03, 'round', None, .05) for z in (.52, -.52)]; r.add(circ((0, 0), .36), 'paper', .03, 'smooth', .04, .06); glyph(r, g, (0, 0), .56, .09)
    if kind == 'slab':
        r.add(np.array([(-.66, -.94), (.62, -.98), (.72, .50), (.52, .92), (-.10, .99), (-.60, .80), (-.74, .1)]), m1, .16, 'smooth', .12, 0, crack(m2, sd + 3, -.5, .5, 7, .016)); r.add(circ((0, .16), .46), m1, .05, 'smooth', .05, .14); glyph(r, g, (0, .16), .80, .18, gm); r.add(rect(-.40, -.76, .40, -.50), m1, .02, 'smooth', .02, .15, lambda u, v, d, I: np.where((np.abs(v + .63) < .08) & (((u + .4) / .2 % 1) > .3) & (np.sin(np.floor(u * 34) * 3 + np.floor(v * 30) * 5) > -.3), ID[gm], I))
    if kind == 'bone':
        r.add(bez((-.60, -.70, 1), (-.74, 0), (-.50, .78), (0, .96), (.50, .78), (.74, 0), (.60, -.70, 1), (.2, -.92), (-.2, -.92), n=8), 'bone', .20, 'smooth', .30, 0, crack('blood', sd + 5, -.5, .5, 9, .014)); glyph(r, g, (0, .06), .90, .20, 'blood')
    return r.draw(92, 112, 48, (46, 56), 0, 5)
TOMES = dict(  # id: (вид, цвет1, цвет2, знак, [кадры (клип, кадр)])
 breath=('slab', 'stone', 'gblue', 'years', [('com', 'sit', 0), ('com', 'rise', 2), ('sw', 'idle', 0)]), double=('scroll', 'jade', 'moss', 'jump', [('com', 'jump', 1), ('com', 'fall', 2), ('com', 'land', 0)]), wall=('slips', 'straw', 'red', 'jump', [('com', 'dash', 1), ('com', 'jump', 0), ('com', 'fall', 1)]), shadow=('book', 'night', 'violet', 'dash', [('com', 'dash', 0), ('com', 'dash', 2), ('sw', 'a3', 2)]), water=('scroll', 'blue', 'ice', 'dash', [('com', 'run', 0), ('com', 'run', 3), ('com', 'run', 6)]),
 pillars=('slab', 'redst', 'flame', 'pillars', [('com', 'plunge', 2), ('com', 'plland', 0), ('hv', 'a1', 3)]), rain=('book', 'violet', 'gold', 'rain', [('com', 'rise', 1), ('com', 'rise', 3), ('com', 'cast', 3)]), burst=('bone', 'bone', 'blood', 'burst', [('com', 'sit', 2), ('com', 'rise', 0), ('com', 'rise', 3)]), freeze=('slab', 'ice', 'white', 'freeze', [('com', 'palm', 1), ('com', 'palm', 2), ('com', 'palm', 4)]), rush=('scroll', 'red', 'gold', 'rush', [('sw', 'a3', 0), ('sw', 'a3', 2), ('sw', 'a3', 3)]), fan=('slips', 'bam', 'jade', 'fan', [('com', 'palm', 0), ('com', 'palm', 3), ('com', 'cast', 2)]), drain=('bone', 'bone', 'red', 'drain', [('com', 'palm', 1), ('com', 'palm', 3), ('com', 'sit', 0)]), leap=('scroll', 'night', 'blue', 'leap', [('com', 'jump', 0), ('com', 'plunge', 0), ('com', 'plland', 0)]), storm=('book', 'green', 'gold', 'storm', [('com', 'spin', 0), ('com', 'spin', 3), ('com', 'spin', 5)]), wave=('book', 'blue', 'white', 'wave', [('sw', 'a1', 1), ('sw', 'a1', 3), ('com', 'cast', 2)]),
 iron=('slab', 'steel', 'gold', 'forge', [('sw', 'idle', 0), ('com', 'land', 0), ('com', 'sit', 3)]), eye=('book', 'ochre', 'black', 'star', [('sp', 'a1', 1), ('sp', 'a1', 3), ('sp', 'a2', 3)]), blood=('bone', 'bone', 'blood', 'tear', [('du', 'a1', 1), ('du', 'a2', 2), ('du', 'a3', 3)]), count=('slips', 'straw', 'blue', 'atk', [('sw', 'a1', 3), ('sw', 'a2', 2), ('sw', 'a4', 4)]), last=('book', 'black', 'red', 'demon', [('com', 'die', 5), ('com', 'rise', 3), ('sw', 'a4', 2)]),
 forge=('slab', 'cinder', 'flame', 'forge', [('hv', 'a1', 1), ('hv', 'a1', 3), ('com', 'plland', 0)]), fly=('slips', 'straw', 'deepb', 'swap', [('com', 'jump', 1), ('com', 'fly', 0), ('com', 'fly', 3)]), tide=('slab', 'dusk', 'gcyan', 'ar_wave', [('com', 'palm', 1), ('com', 'palm', 3), ('com', 'cast', 3)]), dragon=('book', 'crim', 'goldb', 'pet', [('com', 'dem', 3), ('com', 'dem', 6), ('com', 'cast', 3)]))
def page(im, sd, w=124, h=150):
    """чернильная страница: бумага, круг кистью, фигура тушью"""
    rg = np.random.RandomState(sd); P_ = pal('#8a6a44 #b8945e #d8b880 #ecd4a0 #f6e6be'); n = fbm(w, h, 5, 5, sd, 4); yy, xx = np.mgrid[0:h, 0:w]; ed = np.minimum(np.minimum(xx, w - 1 - xx), np.minimum(yy, h - 1 - yy)); v = np.clip(.88 + (n - .5) * .5 - np.exp(-ed / 7.) * .45, 0, 1); o = rgba(rampd(v, P_, .7)); cx, cy = w / 2, h * .50; R0 = 50; d = np.hypot(xx - cx, yy - cy); a = (np.arctan2(yy - cy, xx - cx) + rg.uniform(0, 6)) % (2 * np.pi); tk = 8 - 5 * a / 6.28; br = fbm(w, h, 60, 60, sd + 2, 2); m = (np.abs(d - R0) < tk / 2 + 1) & (a < 5.6) & (br > .24 + .10 * a / 6.28); o[m, :3] = (196, 60, 44)
    g = im.astype(float); lum = g[..., :3] @ [.3, .59, .11]; al = im[..., 3] > 0; H_, W_ = lum.shape; ox, oy = int(cx - W_ / 2), int(h - 16 - H_ + 14); ink = np.array([(30, 20, 28), (72, 52, 52), (132, 100, 78), (206, 176, 128)], np.uint8)
    for y, x in zip(*np.nonzero(al)):
        Y, X = y + oy, x + ox
        if 0 <= Y < h and 0 <= X < w: o[Y, X, :3] = ink[0 if lum[y, x] < 44 else 1 if lum[y, x] < 84 else 2 if lum[y, x] < 150 else 3]
    for i in range(26): x, y, r_ = rg.randint(0, w), rg.randint(0, h), rg.randint(1, 3); o[max(0, y):y + r_, max(0, x):x + r_, :3] = (60, 42, 44) if rg.rand() < .6 else (170, 60, 44)
    o[h - 20:h - 8, w - 20:w - 8, :3] = (190, 40, 34); o[h - 17:h - 11, w - 17:w - 11, :3] = (240, 214, 160); o[h - 15:h - 13, w - 15:w - 13, :3] = (190, 40, 34); e = ed < 1; o[e] = (52, 34, 28, 255); return o
# ── эликсиры ─────────────────────────────────────────────────────────
def bottle(r, m, cap='red', neck=.10, k=1.): r.add(bez((-neck, .34, 1), (-.52, -.10), (-.44, -.62), (0, -.74), (.44, -.62), (.52, -.10), (neck, .34, 1), n=8) * k, m, .28, 'round', None, 0); r.add(rect(-neck - .04, .30, neck + .04, .46) * k, 'gold', .06, 'round', None, .08); r.add(circ((0, .56 * k), .13 * k), cap, .10, 'round', None, .08); r.add(strip(bez((-.30, .02), (-.34, -.26), (-.24, -.46)), (.02, .07, .02)), 'white', .0, 'flat', None, .29)
EX = {}
def X_(n):
    def d(f): EX[n] = f; return f
    return d
@X_('tear')
def _(r): r.add(bez((0, .86, 1), (.42, .06), (.36, -.50), (0, -.78), (-.36, -.50), (-.42, .06), n=9), 'steel', .30, 'round', None, 0, crack('gblue', 4, -.2, .2, 6, .016)); r.add(strip(bez((-.20, .10), (-.24, -.24), (-.12, -.50)), (.02, .09, .02)), 'white', 0, 'flat', None, .31)
@X_('dew')
def _(r): bottle(r, 'jade', 'moss'); [r.add(strip([(.10, .5), (.10 + math.cos(a) * .5, .5 + math.sin(a) * .34)], (.02, .13, .01)), 'moss', .04, 'ridge', None, .10) for a in (.2, .9, 1.7)]
@X_('root')
def _(r): r.add(bez((-.12, .50, 1), (-.30, .16), (-.22, -.20), (-.34, -.70, 1), (-.10, -.34), (.02, -.80, 1), (.12, -.30), (.36, -.62, 1), (.24, -.14), (.30, .18), (.12, .50, 1), n=6), 'straw', .18, 'round', None, 0, lambda u, v, d, I: np.where((v / .13 % 1) < .14, ID['ochre'], I)); [r.add(strip(bez((s * .18, .1), (s * .46, .06), (s * .60, -.16)), (.09, .06, .02)), 'straw', .06, 'round', None, .02) for s in (1, -1)]; [r.add(strip([(0, .46), (math.cos(a) * .42, .5 + math.sin(a) * .42)], (.03, .15, .01)), 'moss', .04, 'ridge', None, .06) for a in (.35, 1.0, 1.6, 2.2, 2.8)]; r.add(circ((0, .52), .07), 'gred', .05, 'round', None, .12)
@X_('lotus')
def _(r): [r.add(bez((0, -.30, 1), (math.cos(a) * .40 - .10, math.sin(a) * .5 - .1), (math.cos(a) * .86, math.sin(a) * .86 - .24, 1), (math.cos(a) * .40 + .12, math.sin(a) * .5 - .2), n=7), 'ice', .10, 'smooth', .10, z) for a, z in ((.25, .0), (math.pi - .25, .0), (.75, .03), (math.pi - .75, .03), (1.2, .06), (math.pi - 1.2, .06), (math.pi / 2, .09))]; r.add(circ((0, -.10), .15), 'gblue', .08, 'round', None, .18); r.add(strip(bez((-.7, -.52), (0, -.40), (.7, -.52)), (.04, .16, .04)), 'jade', .05, 'round', None, .02)
@X_('boar')
def _(r): bottle(r, 'blood', 'bone'); r.add(bez((-.44, -.02, 1), (-.62, .30), (-.40, .66, 1), (-.46, .34), (-.32, .08, 1), n=6), 'bone', .06, 'round', None, .30)
@X_('gall')
def _(r): r.add(bez((0, .62, 1), (.34, .20), (.42, -.30), (0, -.66), (-.42, -.30), (-.30, .20), n=8), 'green', .26, 'round', None, 0); r.add(strip(bez((0, .60), (.10, .76), (.30, .74)), (.10, .06, .02)), 'leather', .05, 'round', None, .05); r.add(strip([(-.16, .46), (.20, .46)], .09), 'red', .06, 'round', None, .22); r.add(strip(bez((-.18, .12), (-.24, -.16), (-.14, -.38)), (.02, .08, .02)), 'white', 0, 'flat', None, .28)
@X_('moonp')
def _(r): r.add(circ((0, -.24), (.66, .34)), 'steel', .16, 'round', None, 0); r.add(circ((0, -.10), (.56, .20)), 'black', .0, 'flat', None, .17); r.add(circ((0, .02), (.44, .22)), 'silkw', .14, 'round', None, .18); [r.add(circ((x, z), s), 'gblue', .03, 'round', None, .30) for x, z, s in ((-.2, .30, .05), (.12, .46, .07), (.30, .24, .04), (-.05, .62, .04), (-.34, .52, .035))]
@X_('coal')
def _(r): rock(r, 0, 1.1, 1.0, 'cinder', 5, 0); r.L = [(p - [0, .5], *q[1:]) for q in r.L for p in [q[0]]]; r.L[0] = (*r.L[0][:6], crack('flame', 6, -.4, .4, 9, .035), None); [r.add(circ((x, z), s), 'flame', .03, 'round', None, .5) for x, z, s in ((-.2, .56, .05), (.16, .70, .04), (.38, .48, .035))]
@X_('peach')
def _(r): r.add(bez((0, .56, 1), (-.30, .62), (-.66, .30), (-.60, -.30), (0, -.70, 1), (.60, -.30), (.66, .30), (.30, .62), n=9), 'orange', .34, 'round', None, 0, lambda u, v, d, I: np.where((u < -.02) & (v > -.2), ID['red'], I)); r.add(strip(bez((.02, .56), (.08, .1), (.02, -.6)), (.05, .03, .02)), 'red', 0, 'flat', None, .35); [r.add(bez((0, .56, 1), (s * .30, .84), (s * .70, .70, 1), (s * .36, .56), n=7), 'moss', .06, 'smooth', .06, .30) for s in (1, -1)]
@X_('wine')
def _(r): r.add(bez((-.30, .30, 1), (-.62, -.06), (-.50, -.66), (.50, -.66), (.62, -.06), (.30, .30, 1), n=8), 'bronze', .28, 'round', None, 0); r.add(circ((0, .36), (.36, .14)), 'red', .10, 'round', None, .08); r.add(strip(bez((-.34, .26), (0, .16), (.34, .26)), .06), 'straw', .05, 'round', None, .26); r.add(np.array([(-.22, -.38), (.22, -.38), (.22, .06), (-.22, .06)]), 'paper', .02, 'flat', None, .29, lambda u, v, d, I: np.where((np.abs(u) < .13) & (np.abs(v + .16) < .13) & (np.sin(np.floor(u * 26) * 4 + np.floor(v * 24) * 3) > -.2), ID['black'], I))
@X_('venom')
def _(r): bottle(r, 'violet', 'black'); r.add(strip(bez((.44, .10), (.10, .16), (-.40, .02), (-.52, -.20), (-.10, -.26), (.42, -.20), (.50, -.44), (.10, -.52)), (.03, .08, .10, .10, .10, .09, .07, .02)), 'green', .06, 'round', None, .29); r.add(circ((.46, .12), .09), 'green', .06, 'round', None, .30); r.add(circ((.48, .14), .022), 'gred', 0, 'flat', None, .40)
@X_('heart')
def _(r): r.add(bez((0, .30, 1), (-.24, .64), (-.66, .44), (-.54, -.10), (0, -.72, 1), (.54, -.10), (.66, .44), (.24, .64), n=9), 'night', .30, 'round', None, 0, crack('gviol', 8, -.4, .4, 10, .024)); [r.add(strip([(x, .46), (x + d, .84)], (.12, .09)), 'night', .06, 'round', None, .04) for x, d in ((-.18, -.06), (.04, .05), (.24, .14))]
@X_('pearl')
def _(r): r.add(bez((-.72, -.10, 1), (-.62, -.52), (0, -.74), (.62, -.52), (.72, -.10, 1), (0, -.26), n=8), 'deepb', .18, 'smooth', .20, .0, lambda u, v, d, I: np.where(np.abs(np.sin(np.arctan2(u, v - .2) * 10)) < .25, ID['frost'], I)); r.add(circ((0, .10), .44), 'milk', .32, 'round', None, .10, lambda u, v, d, I: np.where(np.hypot(u + .16, v - .26) < .10, ID['gcyan'], I)); [r.add(strip(bez((x, z), (x + d * .5, z + .16), (x + d * .2, z + .30), (x + d, z + .44)), (.06, .04, .01)), 'gcyan', .03, 'ridge', None, .30) for x, z, d in ((-.40, .34, -.22), (.38, .36, .24), (.02, .54, .10))]
@X_('salt')
def _(r): r.add(bez((-.40, -.70, 1), (-.62, -.30), (-.46, .10), (.46, .10), (.62, -.30), (.40, -.70, 1), n=8), 'teal', .26, 'round', None, .0, lambda u, v, d, I: np.where(np.abs(v + .34) < .04, ID['goldb'], I)); r.add(rect(-.50, .06, .50, .18), 'goldb', .06, 'round', None, .12); [r.add(np.array([(x - w, .16), (x + w, .16), (x + w * .7 + t, .16 + h), (x - w * .4 + t, .16 + h * 1.15)]), 'fur', .10, 'ridge', None, .08 + .02 * i) for i, (x, w, h, t) in enumerate(((-.26, .16, .34, -.06), (.04, .18, .56, .02), (.30, .14, .30, .08)))]
@X_('coalt')
def _(r):   # угольный чай: глиняная пиала, вместо заварки жар
    r.add(bez((-.66, .10, 1), (-.60, -.42), (-.22, -.66), (.22, -.66), (.60, -.42), (.66, .10, 1), n=8), 'cinder', .26, 'round', None, 0, lambda u, v, d, I: np.where(np.abs(v + .30) < .03, ID['gold'], I)); r.add(circ((0, .10), (.66, .17)), 'bronze', .06, 'round', None, .16); r.add(circ((0, .10), (.54, .115)), 'flame', .02, 'flat', None, .24); [r.add(circ((x, z), (w, w * .5)), 'black', .02, 'round', None, .27) for x, z, w in ((-.22, .12, .13), (.16, .07, .16), (.32, .14, .08))]; [r.add(strip(bez((x, .22), (x + d, .44), (x - d, .62), (x + d * .4, .84)), (.05, .07, .05, .01)), 'silkw', .02, 'round', None, .05) for x, d in ((-.20, .10), (.14, -.10), (.36, .07))]; r.add(rect(-.24, -.74, .24, -.62), 'cinder', .08, 'round', None, .02)
@X_('slag')
def _(r):   # слеза плавильщика: капля в корке, внутри свет
    r.add(bez((.04, .88, 1), (.44, .10), (.42, -.48), (0, -.76), (-.42, -.48), (-.40, .06), n=9), 'cinder', .32, 'round', None, 0, crack('flame', 11, -.30, .30, 13, .034)); r.add(bez((-.02, .22, 1), (.18, -.08), (.14, -.38), (-.02, -.48), (-.20, -.36), (-.18, -.06), n=8), 'flame', .10, 'round', None, .26); r.add(circ((-.03, -.24), (.075, .12)), 'gold', .05, 'round', None, .34); r.add(strip(bez((-.27, .10), (-.31, -.16), (-.24, -.38)), (.02, .05, .02)), 'white', 0, 'flat', None, .33)
# ── портреты ─────────────────────────────────────────────────────────
def bust(rec, H, look, ppm=196, w=104, h=104, yaw=38, hy=-10, lift=.055):
    L = dict(look); c = Char(rec, H, L); q = P_(idle(0), yaw=yaw, head=(0, hy), wa=None, hr=(.05, -.5, -.25)); c.warm(q, 60, (-1.2, 0, 0)); V = c.VC; z = c.hc[2] + (c.ze - .066 * c.h.k - c.hc[2]) * c.hs; m = (np.abs(V[:, 0]) < .012) & (np.abs(V[:, 2] - z) < .012); yf = V[m][:, 1].min() - .004 if m.any() else None
    for i in range(30): ps = c.advance(q, 1 / 60, (-1.2, .0, 0))
    def extra(s, ps, sc):
        if yf is None or L.get('noeye') and rec is not MB and rec is not OM: return
        RH = lambda P: np.asarray(P, float) @ ps.R['head'].T + ps.t['head']; k = s.h.k; sc.add(RH([(-.021 * k, yf + .004, z + .001), (.021 * k, yf + .004, z + .001), (.017 * k, yf, z - .0045), (-.017 * k, yf, z - .0045)]), [(0, 1, 2), (0, 2, 3)], 'leather', two=True)
    hd = ps.hd('head'); s = Scene(w=w, h=h, cx=hd[0] + .02, foot=int(h * .5 - (hd[2] + lift) * ppm), ppm=ppm, ss=4, el=.02); c.scene(ps, s, extra); return s.render(line=.03)
if __name__ == '__main__':
    c = Char(REC, 1.84, HERO); wr = rel('sw_iron'); wh, ws, wd = rel('hv_moon'), rel('sp_ember'), rel('du_short'); SCP = dict(w=170, h=150, foot=14, ppm=60); C, G, E_, F = {}, {}, {}, {}; fr = {}
    for i, (k, (kind, a, b, g, ps)) in enumerate(TOMES.items()):
        C[k] = dict(f=[cover(kind, a, b, g, i)], anchor=(0, 0)); L = []
        for j, (st_, cl, fi) in enumerate(ps):
            if (st_, cl) not in fr: cc, ts, kw = CL[st_][cl]; fr[st_, cl] = c.clip(cc, ts, sc=SCP, **{**dict(wind=(-1, 0, 0)), **{q: v for q, v in kw.items() if q not in ('extra',)}})
            im, mt = fr[st_, cl][0][fi], fr[st_, cl][1][fi]; ww = None if cl == 'sit' else {'hv': wh, 'sp': ws, 'du': wd}.get(st_, wr); o = np.zeros((im.shape[0], im.shape[1], 4), np.uint8); over(o, im, 0, 0)
            if ww: s = ww.draw(300, 300, 60 * max(.35, mt['l']), (150, 150), math.radians(mt['a']), 3); s[147:154, 147:154] = 0; over(o, s, int(mt['g'][0] - 150), int(mt['g'][1] - 150))
            L.append(page(o, i * 7 + j))
        G[k] = dict(f=L, anchor=(0, 0))
    for k, f in EX.items(): r = Rel(); f(r); im = r.draw(72, 78, 40, (36, 40), 0, 6); E_[k] = dict(f=[im], anchor=(0, 0))
    HD = dict(HERO, eye='gred'); DM = dict(HERO, hair='blood', eye='ggold', lapel='flame', gear=HERO['gear'] + [horns('black', 1.0) if hasattr(boss, 'horns') else buckle()])
    for k, a in dict(hero=(REC, 1.84, HERO), demon=(REC, 1.84, DM), ran=LK['ran'][:3], gu=LK['gu'][:3], elder=LK['elder'][:3], mouse=LK['mouse'][:3], ba=boss.BK['ba'][:3], rain=boss.BK['rain'][:3], abbot=boss.BK['abbot'][:3], actor=boss.BK['actor'][:3], general=boss.BK['general'][:3], yin=boss.BK['yin'][:3], collector=LK['collector'][:3], soldier=LK['soldier'][:3]).items(): F[k] = dict(f=[bust(*a, ppm=196 * 1.84 / a[1] * (1.0 if k != 'mouse' else .9))], anchor=(0, 0))
    r = Rel(); r.add(circ((0, 0), (.9, .52)), 'black', .1, 'smooth', .2); r.add(circ((0, 0), (.80, .42)), 'gred', .1, 'smooth', .25, .05); r.add(circ((0, 0), (.13, .40)), 'black', 0, 'flat', None, .2); F['blade'] = dict(f=[r.draw(104, 104, 52, (52, 52), 0, 5)], anchor=(0, 0))
    atlas('tcov', C, (0, 0), 512); atlas('tpag', G, (0, 0), 1024); atlas('elix', E_, (0, 0), 512); atlas('face', F, (0, 0), 512)
    A = [v['f'][0] for v in C.values()] + [v['f'][1] for v in list(G.values())[:6]] + [v['f'][0] for v in E_.values()] + [v['f'][0] for v in F.values()]; from pack import shelf; pos, H_ = shelf([(i.shape[1], i.shape[0]) for i in A], 1300); o = np.zeros((H_, 1300, 3), np.uint8); o[:] = (40, 32, 46)
    for im, (x, y) in zip(A, pos): over(o, im, x, y)
    cv2.imwrite('/tmp/sheet.png', o[..., ::-1]); print(o.shape)
