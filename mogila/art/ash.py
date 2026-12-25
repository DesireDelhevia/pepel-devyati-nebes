# Пепельная гора: порода с жилами, задник огромной кузни, предметы. ash.py terr | land | props [имена] | save
from props import *; from terr import *; import land0, sys
from lands import grad, monoP, ground, fogfade, line, put, blank, sun, H1, WL
from pack import savep, atlas, OUT
ext('iron', '#0c0a0f #1b181f #302b34 #4b444f #6f6670 #a0969c'); ext('lava', '#5a1008 #a82a0a #e85a10 #ff9a20 #ffd850 #fff6c8'); ext('ashd', '#1a1618 #302a2c #4c4444 #70665f #988c80 #c8bcac'); ext('hotst', '#3a1a1a #6a2a1c #a8441c #ee7a24 #ffc050 #fff0b0'); ext('coolb', '#0e1c2c #1c3850 #386880 #64a0b0 #a4d4d4 #e8fcf4')
P_ = {}
def Q(name, w, h, ppm=48, **kw):
    def d(f): P_[name] = (f, w, h, ppm, kw); return f
    return d
def hot(m='lava', k=60, thr=-.2): return lambda u, v, d, I: np.where(np.sin(u * k + v * 37) + np.sin(v * k * .7 - u * 23) > thr, ID[m], I)
def worn(m2='black', m3='rtile', k=1., s=0, f0=None):
    def f(u, v, d, I):
        a = np.sin(u * 23 * k + s) * np.sin(v * 19 * k + s * 1.7) + np.sin(u * 51 * k - v * 37 * k) * .5 + np.sin(u * 131 + v * 173) * .35; I = np.where(a > 1.12, ID[m2], np.where(a < -1.30, ID[m3], I)); return f0(u, v, d, I) if f0 else I
    return f
def rivets(m, p=.16, r=.02): return lambda u, v, d, I: np.where((np.hypot((u / p % 1 - .5) * p, (v / p % 1 - .5) * p) < r), ID[m], I)
def brokensw(r, x, z, a, L, m='sword', z0=.05, hotk=0):
    c, s = math.cos(a), math.sin(a); f = lambda u, v: (x + u * c - v * s, z + u * s + v * c); w = .045
    r.add(np.array([f(0, -w), f(0, w), f(L * .82, w), f(L * .9, w * .1), f(L, -w * .4), f(L * .86, -w)]), m, .03, 'ridge', None, z0, hot('lava', 40, .4) if hotk else None); r.add(np.array([f(-.03, -.13), f(-.03, .13), f(.03, .13), f(.03, -.13)]), 'bronze', .03, 'smooth', .02, z0 + .02); r.add(strip([f(-.24, 0), f(-.02, 0)], .05), 'leather', .025, 'round', None, z0 + .01)
def link(r, x, z, s, m='iron', z0=.0, flat=0):
    if flat: r.add(strip([(x, z - s * .62), (x, z + s * .62)], s * .26), m, s * .13, 'round', None, z0 + .03)
    else: a = np.linspace(0, 2 * np.pi, 17); r.add(strip(np.column_stack([x + np.cos(a) * s * .34, z + np.sin(a) * s * .56]), s * .20), m, s * .10, 'round', None, z0)
def chain(r, x, z0, z1, s=.30, m='iron', z=0.): n = int((z1 - z0) / (s * .82)); [link(r, x, z0 + (i + .5) * s * .82, s, m, z, i % 2) for i in range(n)]
@Q('anvB', 170, 120)
def _(r):
    box(r, -.62, -.06, .62, .26, 'iron', .12, .05, .0); r.add(np.array([(-.40, .22), (.40, .22), (.28, .62), (.34, .84), (-.34, .84), (-.28, .62)]), 'iron', .16, 'smooth', .10, .02); r.add(np.array([(-.95, .84), (.70, .84), (.80, .98), (1.46, 1.16), (1.44, 1.24), (.70, 1.26), (-.98, 1.26)]), 'iron', .18, 'smooth', .08, .06); r.add(rect(-.96, 1.19, .72, 1.27), 'steel', .06, 'smooth', .02, .20); r.add(strip([(-.62, 1.33), (.98, 1.36)], .10), 'hotst', .05, 'ridge', None, .22, hot('lava', 30, .1)); r.add(strip([(-1.02, 1.32), (-.62, 1.33)], .06), 'leather', .03, 'round', None, .22)
@Q('ovenA', 190, 240)
def _(r):
    r.add(np.array([(-1.35, -.06), (1.35, -.06), (1.20, 2.3), (.82, 3.1), (.55, 4.4), (-.55, 4.4), (-.82, 3.1), (-1.20, 2.3)]), 'iron', .30, 'smooth', .18, .0, lambda u, v, d, I: np.where((np.abs((v / .42) % 1 - .5) > .44) | (np.abs(((u + (np.floor(v / .42) % 2) * .24) / .48) % 1 - .5) > .46), ID['black'], I)); [r.add(rect(-1.30 + abs(z - 1.2) * .06, z, 1.30 - abs(z - 1.2) * .06, z + .13), 'bronze', .06, 'smooth', .03, .22, rivets('black', .22, .025)) for z in (.10, 2.18, 3.02)]
    a = np.linspace(0, np.pi, 15); M = np.column_stack([np.cos(a) * .74, .95 + np.sin(a) * .72]); r.add(np.vstack([[(.74, .34)], M, [(-.74, .34)]]), 'bronze', .10, 'smooth', .05, .26); M2 = np.column_stack([np.cos(a) * .58, .95 + np.sin(a) * .56]); r.add(np.vstack([[(.58, .42)], M2, [(-.58, .42)]]), 'lampy', .04, 'flat', None, .38, hot('lampr', 13, .55)); [r.add(strip([(x, .36), (x, 1.42 - abs(x) * .35)], .06), 'iron', .04, 'round', None, .44) for x in (-.38, -.13, .13, .38)]; r.add(circ((0, 2.62), .22), 'lampr', .05, 'round', None, .24); r.add(strip(circ((0, 2.62), .25, 20), .06), 'bronze', .04, 'round', None, .26)
@Q('ovenB', 170, 190)
def _(r):
    [r.add(strip([(x * 1.0, -.06), (x * .62, 1.5)], .16), 'iron', .07, 'round', None, .0) for x in (-1, 1)]; box(r, -.98, .52, .98, .64, 'iron', .06, .03, .05); r.add(bez((-1.02, 2.75, 1), (-1.06, 1.7), (-.62, 1.12), (0, 1.04), (.62, 1.12), (1.06, 1.7), (1.02, 2.75, 1), n=8), 'iron', .30, 'smooth', .22, .08); r.add(strip([(-1.06, 2.74), (1.06, 2.74)], .16), 'bronze', .06, 'round', None, .22, rivets('black', .2, .03)); r.add(bez((-.95, 2.80, 1), (-.5, 2.98), (0, 2.90), (.5, 3.0), (.95, 2.80, 1), n=7), 'lampy', .10, 'smooth', .04, .14, hot('lava', 20, .3)); r.add(strip(bez((.55, 2.84), (.74, 2.5), (.70, 1.9), (.76, 1.5)), (.16, .11, .08, .04)), 'lampy', .05, 'round', None, .34); r.add(circ((-.30, 1.86), .26), 'bronze', .05, 'round', None, .30); r.add(circ((-.30, 1.86), .14), 'lampr', .04, 'round', None, .36)
@Q('mehi', 190, 130)
def _(r):
    box(r, -1.55, -.06, 1.35, .14, 'wood', .08, .03, .0); r.add(np.array([(-1.3, .20), (1.0, .46), (1.0, .62), (-1.3, .34)]), 'wood', .08, 'smooth', .04, .04); r.add(np.array([(-1.3, 1.60), (1.0, .86), (1.0, 1.02), (-1.3, 1.78)]), 'wood', .08, 'smooth', .04, .14); r.add(np.array([(-1.26, .34), (1.0, .60), (1.0, .88), (-1.26, 1.62)]), 'leather', .20, 'smooth', .14, .05, lambda u, v, d, I: np.where(np.abs((u + v * .0) / .20 % 1 - .5) < .10, ID['black'], I)); r.add(np.array([(1.0, .62), (1.0, .88), (1.72, .80), (1.72, .70)]), 'bronze', .08, 'smooth', .04, .10); r.add(strip([(-1.5, 1.72), (-1.05, 2.10)], .10), 'wood', .05, 'round', None, .18); r.add(strip([(-.9, .1), (-.9, .30)], .12), 'iron', .05, 'round', None, .02)
@Q('cartA', 130, 110)
def _(r):
    [r.add(circ((x, .24), .25), 'iron', .08, 'round', None, .12, lambda u, v, d, I: np.where(d < .06, ID['steel'], I)) for x in (-.55, .55)]; r.add(np.array([(-1.05, .42), (1.05, .42), (1.22, 1.22), (-1.22, 1.22)]), 'iron', .18, 'smooth', .08, .04, rivets('steel', .30, .03)); r.add(strip([(-1.24, 1.22), (1.24, 1.22)], .12), 'bronze', .05, 'round', None, .16); [brokensw(r, x, 1.20, a, L, m, -.02 + .01 * i, i % 3 == 1) for i, (x, a, L, m) in enumerate(((-.8, 1.9, .85, 'sword'), (-.45, 1.45, .95, 'hotst'), (-.1, 1.7, .7, 'sword'), (.2, 1.2, .9, 'sword'), (.55, 1.55, .8, 'hotst'), (.85, 1.1, .7, 'sword')))]
def heap(seed, n, w, hh, name):
    def f(r):
        rg = np.random.RandomState(seed); r.add(bez((-w, -.08, 1), (-w * .6, hh * .5), (-.1, hh * .95), (w * .55, hh * .5), (w, -.08, 1), n=8), 'ashd', .20, 'smooth', .16, .0)
        for i in range(n): x = rg.uniform(-w * .82, w * .82); z = hh * (1 - (abs(x) / w) ** 1.4) * rg.uniform(.15, .95); brokensw(r, x, z, rg.uniform(.2, 2.9), rg.uniform(.5, 1.05), rg.choice(['sword', 'steel', 'sword', 'hotst', 'iron']), .10 + i * .008, rg.rand() < .3)
    P_[name] = (f, int(w * 2 * 48) + 50, int((hh + 1.2) * 48) + 20, 48, {})
heap(3, 13, 1.4, .8, 'heapA'); heap(8, 26, 2.4, 1.5, 'heapB'); heap(5, 7, .9, .42, 'heapC')
@Q('chainA', 40, 260)
def _(r): chain(r, 0, .5, 5.0, .34); r.add(strip(bez((0, .62), (0, .38), (.24, .28), (.22, .02), (-.06, -.06), (-.16, .14)), (.10, .10, .10, .07, .02)), 'steel', .05, 'round', None, .03)
@Q('chainC', 40, 260)
def _(r): chain(r, 0, -.1, 5.0, .34)
@Q('chainB', 60, 320)
def _(r): chain(r, 0, 1.9, 6.4, .38); brokensw(r, 0, 1.66, -math.pi / 2, 1.62, 'steel', .04); link(r, 0, 1.92, .34, 'iron', .06)
def valve(m, core, name):
    def f(r):
        box(r, -.72, -.06, .72, .20, 'iron', .10, .04, .0); col(r, 0, .14, 1.05, .34, 'iron', .02); [box(r, -.26, z, .26, z + .10, 'bronze', .05, .02, .16) for z in (.22, .90)]; r.add(circ((0, 1.52), .36), 'iron', .10, 'round', None, .10); r.add(circ((0, 1.52), .25), core, .05, 'round', None, .20); [r.add(strip([(math.cos(a) * .10, 1.52 + math.sin(a) * .10), (math.cos(a) * .66, 1.52 + math.sin(a) * .66)], .07), m, .04, 'round', None, .24) for a in np.arange(6) * np.pi / 3 + .2]; r.add(strip(circ((0, 1.52), .68, 26), .12), m, .06, 'round', None, .26); r.add(circ((0, 1.52), .11), 'bronze', .05, 'round', None, .32)
    P_[name] = (f, 90, 130, 48, {})
valve('red', 'lampr', 'valveA'); valve('coolb', 'gblue', 'valveB')
@Q('vent', 80, 30)
def _(r): box(r, -.70, -.12, .70, .06, 'iron', .08, .03, .02); [box(r, x - .055, -.08, x + .055, .03, 'lampr', .03, .01, .12) for x in np.linspace(-.5, .5, 6)]
@Q('press', 110, 270)
def _(r): col(r, 0, 1.15, 5.2, .30, 'iron', .02); [r.add(rect(-.24, z, .24, z + .10), 'bronze', .05, 'smooth', .02, .14) for z in np.arange(1.5, 5.0, .7)]; r.add(np.array([(-.86, -.04), (.86, -.04), (.92, .55), (.70, 1.22), (-.70, 1.22), (-.92, .55)]), 'iron', .30, 'smooth', .12, .06, rivets('steel', .42, .04)); r.add(rect(-.86, -.05, .86, .10), 'hotst', .10, 'smooth', .03, .24, hot('lava', 20, .3)); r.add(rect(-.78, .88, .78, 1.02), 'bronze', .06, 'smooth', .02, .30)
@Q('bucket', 110, 150)
def _(r): [r.add(strip([(x, .36), (0, 2.72)], .06), 'iron', .03, 'round', None, .0) for x in (-.74, .74)]; link(r, 0, 2.62, .34, 'bronze', .05); r.add(np.array([(-.86, .24), (.86, .24), (.66, -.16), (-.66, -.16)]), 'iron', .20, 'smooth', .08, .06, rivets('steel', .30, .03)); r.add(rect(-.88, .22, .88, .34), 'bronze', .08, 'smooth', .03, .20)
@Q('winch', 170, 190)
def _(r):
    [r.add(strip([(x * 1.35, -.06), (x * .92, 3.0)], .20), 'wood', .09, 'round', None, .0) for x in (-1, 1)]; [r.add(strip([(x * 1.5, -.02), (x * 1.02, 1.1)], .10), 'wood', .05, 'round', None, -.02) for x in (-1, 1)]; box(r, -1.5, 2.86, 1.5, 3.12, 'wood', .12, .05, .06); [r.add(rect(x - .16, 2.80, x + .16, 3.18), 'iron', .06, 'smooth', .03, .16, rivets('steel', .16, .025)) for x in (-1.0, 1.0)]
    r.add(strip(circ((0, 2.52), .40, 26), .12), 'iron', .06, 'round', None, .14); r.add(circ((0, 2.52), .10), 'bronze', .05, 'round', None, .22); [r.add(strip([(math.cos(a) * .08, 2.52 + math.sin(a) * .08), (math.cos(a) * .36, 2.52 + math.sin(a) * .36)], .05), 'iron', .03, 'round', None, .16) for a in np.arange(5) * 1.2566]; [link(r, .42, 1.9 - i * .25, .30, 'iron', .10, i % 2) for i in range(7)]; r.add(strip([(-1.5, 3.12), (0, 3.62), (1.5, 3.12)], .14), 'wood', .06, 'round', None, .02); r.add(np.array([(-1.75, 3.08), (0, 3.70), (1.75, 3.08), (1.6, 3.02), (0, 3.52), (-1.6, 3.02)]), 'iron', .06, 'smooth', .03, .08); lant(r, -.62, 2.42, .14, 'lampy', .16)
@Q('shut', 60, 290)
def _(r): box(r, -.36, -.06, .36, 5.6, 'iron', .20, .10, .0, rivets('steel', .34, .04)); [box(r, -.40, z, .40, z + .20, 'bronze', .08, .03, .18) for z in (.18, 1.9, 3.6, 5.2)]; [r.add(circ((0, z), .13), 'lampr', .05, 'round', None, .26) for z in (1.15, 2.85, 4.5)]
@Q('doorF', 130, 230)
def _(r):
    box(r, -1.20, -.06, 1.20, 4.5, 'iron', .22, .10, .0, rivets('steel', .40, .035)); [box(r, -1.22, z, 1.22, z + .20, 'bronze', .08, .03, .20) for z in (.3, 2.1, 3.9)]; r.add(circ((0, 2.95), .60), 'bronze', .10, 'round', None, .22); [r.add(circ((x, 2.95 + z), .12), 'lampr', .05, 'round', None, .32) for x, z in ((-.24, .1), (.24, .1), (0, -.26))]; r.add(rect(-.04, -.06, .04, 4.5), 'black', .02, 'flat', None, .30)
@Q('molds', 150, 60)
def _(r): box(r, -1.4, -.06, 1.4, .32, 'stone', .12, .05, .0); [r.add(np.array([(x - .10, .12), (x + .10, .12), (x + .08, .26), (x - .08, .26)]), 'lampy' if i % 2 else 'hotst', .04, 'flat', None, .14) for i, x in enumerate(np.linspace(-1.1, 1.1, 6))]
@Q('ladle', 130, 130)
def _(r): r.add(strip([(.4, 1.5), (1.25, 2.35)], .10), 'iron', .05, 'round', None, .0); r.add(bez((-.75, 1.62, 1), (-.78, .9), (-.35, .52), (.1, .52), (.50, .9), (.48, 1.62, 1), n=8), 'iron', .22, 'smooth', .16, .04); r.add(rect(-.78, 1.54, .52, 1.68), 'bronze', .06, 'smooth', .03, .16); r.add(rect(-.70, 1.66, .44, 1.76), 'lampy', .05, 'flat', None, .10); r.add(strip([(-.13, .5), (-.13, -.05)], .16), 'iron', .06, 'round', None, .02); box(r, -.55, -.06, .30, .10, 'iron', .06, .03, .03)
@Q('lampF', 50, 110)
def _(r): col(r, 0, -.06, 1.35, .10, 'iron', .0); r.add(np.array([(-.30, 1.30), (.30, 1.30), (.40, 1.72), (-.40, 1.72)]), 'iron', .10, 'smooth', .04, .04); r.add(bez((-.30, 1.70, 1), (-.26, 2.0), (-.05, 2.30), (.02, 1.98), (.16, 2.16), (.30, 1.70, 1), n=6), 'lampy', .06, 'smooth', .04, .02, hot('lampr', 22, .4)); [r.add(strip([(x, 1.70), (x * .7, 2.02)], .035), 'iron', .02, 'round', None, .12) for x in (-.36, -.12, .12, .36)]
@Q('steleF', 60, 130)
def _(r): r.add(np.array([(-.42, -.06), (.42, -.06), (.36, 1.9), (.10, 2.25), (-.20, 2.1), (-.38, 1.75)]), 'iron', .16, 'smooth', .08, .0); [r.add(rect(-.18, z, .16, z + .10), 'lampr', .02, 'flat', None, .16) for z in (.5, .8, 1.1, 1.4, 1.65)]
def grain(im, oi, seed, mats=(('iron', 1.), ('ashd', 1.5), ('bronze', .7), ('leather', .8), ('wood', .7), ('stone', 1.))):
    h, w = oi.shape; n = fbm(w, h, max(2, w // 11), max(2, h // 9), seed, 4) + (fbm(w, h, max(2, w // 3), max(2, h // 3), seed + 1, 2) - .5) * .55; n = (n - n.mean()) / (n.std() + 1e-6); rg = np.random.RandomState(seed)
    for m, k in mats:
        q = (oi == ID[m]) & (im[..., 3] > 0)
        if not q.any(): continue
        R = np.asarray(RAMP[m])[:, :3].astype(int); C = im[q][:, :3].astype(int); i = ((C[:, None] - R[None]) ** 2).sum(2).argmin(1); v = n[q] * k; i = np.clip(i + (v > .95) - (v < -.80) - (v < -1.7), 0, len(R) - 1); im[q, :3] = R[i]
        if m == 'iron': e = q & (n * k < -1.75) & (rg.rand(h, w) < .55); im[e, :3] = hexc('#6a3424')
        if m == 'ashd': e = q & (rg.rand(h, w) < .028); im[e, :3] = pal('#c8400c #ff8a20 #ffd060')[rg.randint(0, 3, int(e.sum()))]
    a = im[..., 3] > 0; low = np.zeros_like(a); low[:-2] = a[:-2] & ~a[2:]; l2 = np.zeros_like(a); l2[:-3] = a[:-3] & ~a[3:]   # жар снизу
    for q, k in ((low & ~np.roll(~a, -1, 0), .55), (l2 & ~low, .28)): im[q, :3] = (im[q, :3] * (1 - k) + np.array(hexc('#ff7a24')) * k).astype(np.uint8)
    return im
def draw(n):
    f, w, h, ppm, kw = P_[n]; PR[n] = P_[n]; r = Rel(); f(r); r.L = [(p, m, hh, pr, b, z, pat, hole) for i, (p, m, hh, pr, b, z, pat, hole) in enumerate(r.L)]; an = (w // 2, h - 14); im = r.draw(w, h, ppm, an, 0, 4, rim=(.75, -.4, .1)); im = grain(im, r.oi, sum(map(ord, n)))
    for g in GLOWS:
        if (r.oi == g).any() and IDS[g] in ('lampy', 'lampr', 'gblue', 'gred'): im = glow(im, RAMP[IDS[g]][2], 6, .55, [g], r.oi, 3)
    return im, an
def props(sel):
    from multiprocessing import Pool
    with Pool(2) as p: return dict(zip(sel, p.map(draw, sel, 1)))
def plank(P):   # решётка вместо досок
    o = np.zeros((16, 64, 4), np.uint8); x = np.arange(64)[None]; y = np.arange(16)[:, None]; t = fbm(64, 16, 16, 6, 5, 3); v = np.clip(.80 - y * .09 + (t - .5) * .6, 0, 1); v = np.where((x % 32 < 1) | (y == 7), .05, v); v = np.where((x % 32 == 1) & (y < 7), .95, v); hole = (y >= 3) & (y < 6) & (x % 8 > 1) & (x % 8 < 6); v = np.where(hole, 0., v); m = np.broadcast_to(y < 8, (16, 64)); C = rampd(np.broadcast_to(v, (16, 64)), P, .3); o[m, :3] = C[m]; o[m, 3] = 255; h2 = np.broadcast_to(hole & (y == 5), (16, 64)); o[h2, :3] = hexc('#8a2c0c'); b = (y >= 8) & (y < 13) & ((x % 32 > 3) & (x % 32 < 7)); o[np.broadcast_to(b, (16, 64))] = (*P[1], 255); return o
# ── порода ──
BIO['ash'] = dict(P='#0b090d #1a161b #2e2729 #483c3b #6b5a53 #95826f', gr='ashr #17131a #2a2327 #423838 #63554f #8a786a #b8a48c', style='sand', hmax=4, soil=.80, wall='#090609 #120c0f #1d1315 #2c1b1b', n=26)
def biome_():
    T = biome('ash'); sd = sum(map(ord, 'ash')); L = pal('#8a200a #d8500e #ff9a24 #ffe070')
    for k, n, s, thr, wd in (('fill', 26, sd, .53, 1.25), ('wall', 20, sd + 40, .62, .9)):
        id_, e = vor(n, 128, s, sy=1.4); q = fbm(128, 128, 5, 5, s + 77, 4); im = T[k].astype(float); m = np.clip((q - thr) * 7, 0, 1); g = np.exp(-e / 2.6) * m; c = np.array([255, 92, 22]) * (.62 if k == 'fill' else .30); im[..., :3] = np.clip(im[..., :3] + g[..., None] * c * .8, 0, 255); core = (e < wd) & (m > .35); v = np.clip(m + (fbm(128, 128, 20, 20, s + 5, 3) - .5) * .8, 0, .99); C = L[(v * 4).astype(int)] * (1. if k == 'fill' else .55); im[core, :3] = C[core]; T[k] = im.astype(np.uint8)
    return T
# ── задник: зал великой кузни ──
def land():
    rg = np.random.RandomState(31); yy, xx = np.mgrid[0:H1, 0:WL].astype(float); W = land0.W
    L = dict(sky=grad([(0, '#070509'), (.20, '#120a0e'), (.42, '#2c1210'), (.58, '#5c2210'), (.72, '#a84414'), (.85, '#e88a28'), (1, '#ffcc68')]))
    s = 190; y, x = np.mgrid[0:s, 0:s] - s / 2 + .5; d = np.hypot(x, y); R0 = 66; o = np.zeros((s, s, 4), np.uint8); t = fbm(s, s, 7, 7, 5, 4); v = np.clip(1.12 - d / R0 * .62 + (t - .5) * .7, 0, 1); C = rampd(v, pal('#b83a0c #e8641a #ff9a2c #ffc850 #ffee9a #fffbe0'), .7); m = d < R0; o[m, :3] = C[m]; o[m, 3] = 255   # жерло вместо луны
    bars = (np.abs((x + 200) % 22 - 11) < 2.6) | (np.abs(y) < 3) ; b = m & bars; o[b, :3] = pal('#2a0e0c')[0]; ring = (d >= R0) & (d < R0 + 9); rv = np.clip(.5 - (y + x * .5) / 150 + (np.abs(np.sin(np.arctan2(y, x) * 9)) > .93) * .5, 0, 1); C = rampd(rv, pal('#1a0c0e #34181a #5a2c22 #a05a30'), .4); o[ring, :3] = C[ring]; o[ring, 3] = 255
    h = np.clip(1 - (d - R0 - 8) / 22, 0, 1) ** 2 * .55; q = (d >= R0 + 9) & (np.floor(h * 6 + bay(s, s)) / 6 > .08); o[q, :3] = hexc('#e8641a'); o[q, 3] = (h[q] * 255).astype(np.uint8); L['moon'] = o
    L['cloud'] = clouds(WL, 200, pal('#120a0e #22130f #40200f #7a3a14 #c8702a'), 95, 4, 7, .50, .22, (1, -1), 1.1, (.55, .4))
    def falls(G, X, P, y0=0, y1=H1, k=1.):
        for x0, w in X:
            n = fbm(WL, H1, 90, 5, int(x0) + 3, 4); m = (np.abs((xx - x0 + WL / 2) % WL - WL / 2) < w * (.7 + .5 * (n - .5))) & (yy >= y0) & (yy < y1); v = np.clip(.85 - np.abs((xx - x0 + WL / 2) % WL - WL / 2) / w * .5 + (n - .5) * 1.1, 0, 1); C = rampd(v, P, .6); G[m, :3] = C[m]; G[m, 3] = 255
        return G
    F = blank(); PF = pal('#2a120f #40190f #602612 #8a3a18')   # столпы и желоба вдали
    PX = [34 + 171 * i for i in range(6)]
    for i, x in enumerate(PX[:-1]): r = Rel(); [r.add(strip(bez((-2.75, z), (-1.5, 1.5 + z), (1.5, 1.5 + z), (2.75, z)), w), 'iron', .1, 'round', None, zz) for z, w, zz in ((0, .34, .0), (.42, .16, .02))]; [r.add(strip([(q, 1.12 - abs(q) ** 2 * .15), (q, 1.6 - abs(q) ** 2 * .15)], .10), 'iron', .04, 'round', None, .0) for q in (-1.6, -.8, 0, .8, 1.6)]; im = mono(r, 260, 110, 33, (130, 96), 0, PF); put(F, im, (130, 96), x + 86, 138 + (i % 3) * 20)
    r = Rel()
    for i, x in enumerate(PX):
        w = (26, 38, 24, 46, 28, 40)[i]; u = (xx - x + WL / 2) % WL - WL / 2; dd = np.abs(u); band = np.abs(yy % 118 - 59) > 50; m = dd < w * (1 + .26 * band); bh = 16; row = np.floor(yy / bh); jo = (np.abs(((u + (row % 2) * 14) / 28) % 1 - .5) > .47) | (np.abs((yy / bh) % 1 - .5) > .45)
        v = np.clip(.62 - u / w * .30 - jo * (~band) * .34 + band * (.20 - (np.abs(yy % 118 - 59) > 56) * .45) + (fbm(WL, H1, 90, 40, i + 40, 3) - .5) * .42 - np.exp(-(w * (1 + .26 * band) - dd) / 2.) * .3, 0, 1); C = rampd(v, PF, .5); F[m, :3] = C[m]; F[m, 3] = 255
    falls(F, ((120, 7), (462, 4), (806, 10)), pal('#c8480e #f07a1c #ffb03a #ffe080'), 0, 262); fogfade(F, '#9a4418', 150, 300, .75); L['far'] = F
    M = blank(); PM = pal('#180c0d #261210 #3c1b14 #6a3018'); top = line(276, 46, 5, 33)   # цепи, мечи-великаны, наковальни
    for x, a, p in ((40, 90, 104), (330, 84, 128), (620, 97, 112), (880, 90, 96)): im, w_, h_ = land0.swordy(('sw_dawn', 'hv_moon', 'sw_iron', 'sw_night')[int(x) % 4], p, math.radians(a), PM); put(M, im, (w_ // 2, 0), x, 34)
    for x, z in ((40, 36), (330, 38), (620, 34), (880, 40), (180, 120), (740, 150), (960, 96)): r = Rel(); chain(r, 0, 0, z / 30, .42, 'iron'); im = mono(r, 30, z + 6, 30, (15, z + 4), 0, PM); put(M, im, (15, 0), x, 0)
    for x, n, s_ in ((210, 'anvB', 74), (520, 'ovenA', 40), (780, 'anvB', 58), (950, 'ovenB', 46), (440, 'ovenB', 38)): im, an = monoP(n, PM, s_, lit='#ffb040'); put(M, im, an, x, top[x] + 8)
    ground(M, top, PM[:3], 34); fogfade(M, '#6a2c14', 230, 330, .7); L['mid'] = M
    Hh = blank(); PH = pal('#0f080b #190d0e #2c1512 #5a2716'); top = line(306, 34, 4, 35); q = np.random.RandomState(7)
    for i in range(150): x = q.randint(0, WL); p = q.uniform(20, 44); im, w_, h_ = land0.swordy(('sw_iron', 'sw_dawn', 'sw_night', 'hv_moon', 'sp_ember')[q.choice(5, p=[.4, .2, .16, .12, .12])], p, math.radians(-90 + q.uniform(-42, 42)), PH); put(Hh, im, (w_ // 2, h_ // 2), x, top[x] - p * q.uniform(.3, .75) + 6)
    ground(Hh, top, PH[:3], 36); r_ = (yy > 318 + 4 * np.sin(xx / 60.)) & (yy < 330 + 5 * np.sin(xx / 47. + 1)); n = fbm(WL, H1, 70, 60, 37, 4); C = rampd(np.clip(.6 + (n - .5) * 1.4, 0, 1), pal('#a83a0c #e8641a #ff9a2c #ffd860'), .6); Hh[r_, :3] = C[r_]; Hh[r_, 3] = 255; L['hill'] = Hh
    N_ = blank(); PN = pal('#060407 #0b0709 #150b0c #2c130e'); top = line(338, 22, 4, 38)
    for x, n, s_ in ((60, 'heapB', 62), (300, 'cartA', 58), (560, 'heapB', 74), (800, 'ladle', 60), (930, 'heapA', 60)): im, an = monoP(n, PN, s_, lit=None); put(N_, im, an, x, top[x] + 10)
    for x, z in ((180, 170), (430, 110), (700, 210), (1000, 140)): r = Rel(); chain(r, 0, 0, z / 46, .42, 'iron'); im = mono(r, 40, z + 6, 46, (20, z + 4), 0, PN); put(N_, im, (20, 0), x, 0)
    L['near'] = ground(N_, top, PN[:3], 39); return L
if __name__ == '__main__':
    k = sys.argv[1]
    if k == 'terr':
        T = biome_(); x = np.arange(500); ys = np.round(80 + 14 * np.sin(x / 60.) + 6 * np.sin(x / 23.)).astype(int); im = np.zeros((230, 500, 4), np.uint8); im[..., :3] = (60, 26, 16); im[..., 3] = 255; over(im, bake(T, ys, 500, 230), 0, 0); w = np.tile(T['wall'], (1, 2, 1)); over(im, w[:70, :200], 300, 0); cv2.imwrite('/tmp/m.png', cv2.resize(im[..., :3], None, fx=3, fy=3, interpolation=0)[..., ::-1])
    for n in ('anvB', 'ovenA', 'ovenB', 'heapA', 'heapB', 'cartA', 'ladle'): PR[n] = P_[n]
    if k == 'land': L = land(); np.save('/tmp/ashland.npy', L, allow_pickle=True); im = np.vstack([land0.mock(L, cam=c, par=dict(sky=0, moon=.01, cloud=.03, far=.07, mid=.14, hill=.3, near=.55)) for c in (300, 1500)]); cv2.imwrite('/tmp/m.png', cv2.resize(im, None, fx=2, fy=2, interpolation=0)[..., ::-1])
    if k == 'props': R_ = props(sys.argv[2].split(',') if len(sys.argv) > 2 else list(P_)); print(sheet([v[0] for v in R_.values()], 7, 2))
    if k == 'save':
        L = land(); [savep(f'{OUT}/l_ash_{n}.png', v) for n, v in L.items()]; T = biome_(); A = np.zeros((176, 512, 4), np.uint8); A[:128, :128] = T['fill']; A[:128, 128:256] = T['wall']; A[:128, 256:280] = T['side']; A[:16, 288:352] = plank(RAMP['iron']); A[128:176, :256] = T['top']; A[128:168, 256:512] = T['ceil']; savep(f'{OUT}/t_ash.png', A); R_ = props(list(P_)); atlas('p_ash', {n: dict(f=[R_[n][0]], anchor=R_[n][1]) for n in P_}, (0, 0), 1024)
