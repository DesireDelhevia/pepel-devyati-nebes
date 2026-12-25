# Пепельная гора: угольщик, меховщик, плавленый и Тысячеголосый. ashm.py [mobs|boss|look имя]
from boss import *; import boss, mobs, sys, time
ext('sword', '#1a1828 #302e44 #4e4c66 #747490 #a4a6bc #d4d8e4'); ext('lampy', '#8a3a10 #d87820 #ffb03c #ffd878 #fff0b8 #ffffe8'); ext('lampr', '#6a0c10 #b81c18 #f04028 #ff7a48 #ffb880 #fff0d0'); ext('iron', '#0c0a0f #1b181f #302b34 #4b444f #6f6670 #a0969c'); ext('lava', '#5a1008 #a82a0a #e85a10 #ff9a20 #ffd850 #fff6c8'); ext('hotst', '#3a1a1a #6a2a1c #a8441c #ee7a24 #ffc050 #fff0b0'); ext('irnb', '#121018 #28242f #474150 #6e6574 #9a8f9c #d0c6cc'); ext('slag', '#0a080b #19141a #2c2429 #433840 #5f5159 #87777c'); ext('soot', '#120d0e #221a1b #382c2b #54443f #75625a #a08c80')
def veins(mats=('iron', 'slag'), k=1., thr=.86, hot_=('lava', 'lampy')):
    """жилы жара по телу: тонкие линии по координатам кожи"""
    ids = [ID[m] for m in mats]
    def f(s, c, fg, M):
        a = np.sin(c[:, 0] * 31 * k + np.sin(c[:, 2] * 17 * k) * 2.1) + .55 * np.sin(c[:, 2] * 43 * k + c[:, 1] * 27 * k + np.sin(c[:, 0] * 23) * 1.4); q = np.isin(M, ids) & (np.abs(a) < .16) & (np.sin(c[:, 2] * 9 * k + c[:, 0] * 5) > -.25); M[q] = ID[hot_[0]]; M[q & (np.abs(a) < .06)] = ID[hot_[1]]
    return f
def both_(*F):
    def f(s, c, fg, M): [g(s, c, fg, M) for g in F]
    return f
def bladesat(bone, L):
    """клинки, торчащие из тела: (точка, направление, длина, полуширина, материал)"""
    def b(h, s):
        k = h.k; o = []; c = h.H[bone]
        for p, d, ln, w, m in L:
            d = nz(np.array(d, float)); q = nz(np.cross(d, (0, 1, .15))); n = nz(np.cross(d, q)); P = np.array(p, float) * k + c
            if bone == 'head': P = s.hc + (P - s.hc) * s.hs
            T_ = P + d * ln * k; M_ = P + d * ln * .82 * k; V = np.array([P + q * w * k, P + n * w * .35 * k, P - q * w * k, P - n * w * .35 * k, M_ + q * w * .8 * k, M_ + n * w * .28 * k, M_ - q * w * .8 * k, M_ - n * w * .28 * k, T_]); F = []
            for i in range(4): j = (i + 1) % 4; F += [(i, j, 4 + j), (i, 4 + j, 4 + i), (4 + i, 4 + j, 8)]
            o.append((V, np.array(F), m, True)); g = P - d * .02 * k; G_ = np.array([g - q * w * 2.6 * k, g + q * w * 2.6 * k, g + q * w * 2.6 * k + d * .045 * k, g - q * w * 2.6 * k + d * .045 * k]); o.append((G_, np.array([(0, 1, 2), (0, 2, 3)]), 'bronze', True))
        return o
    return at_bone(bone, b)
def bag(h, s):   # мешок мехов за спиной
    k = h.k; c = h.H['spine02'] + np.array([0, .23, .02]) * k; V, T = lathe([(.02, .30), (.12, .27), (.20, .14), (.215, -.02), (.19, -.18), (.11, -.29), (.02, -.31)], c, 14, k=k); o = [(V, T[:, ::-1], np.where((np.arange(len(T)) // 28) % 2 == 0, ID['leather'], ID['soot']), True)]
    for z in (.20, -.04, -.22): V, T = lathe([(.20 if z != -.04 else .222, z + .018), (.20 if z != -.04 else .222, z - .018)], c, 14, k=k); o.append((V, T, 'bronze', True))
    V, T = tube(np.array([c + np.array([.12, .02, .22]) * k, c + np.array([.24, -.12, .16]) * k, c + np.array([.26, -.34, -.10]) * k, c + np.array([.16, -.46, -.26]) * k]), .032 * k, 6); o.append((V, T, 'soot', True)); return o
def sack(h, s):   # короб с углём
    k = h.k; c = h.H['spine02'] + np.array([0, .19, .06]) * k; V, T = lathe([(.15, .20), (.17, .0), (.13, -.22), (.02, -.24)], c, 8, k=k); o = [(V, T[:, ::-1], 'wood', True)]; V, T = lathe([(.02, .30), (.10, .27), (.15, .20)], c, 8, k=k); return o + [(V, T[:, ::-1], np.where(np.arange(len(T)) % 5 < 2, ID['lava'], ID['soot']), True)]
def chest_oven(h, s):   # топка в груди
    k = h.k; c = h.H['spine02'] + np.array([0, -.155, .06]) * k; o = []; th = np.linspace(0, 2 * np.pi, 15)[:-1]; ring = lambda r, y: np.column_stack([np.cos(th) * r, np.full(14, y), np.sin(th) * r]) * k + c
    R0, R1, R2 = ring(.150, -.02), ring(.112, -.05), ring(.108, .0); n = 14; F = [(i, (i + 1) % n, n + (i + 1) % n) for i in range(n)] + [(i, n + (i + 1) % n, n + i) for i in range(n)]; o.append((np.vstack([R0, R1]), np.array(F), 'bronze', True)); o.append((np.vstack([R1, R2]), np.array(F), 'lampr', True)); D = np.vstack([R2, [c + np.array([0, .0, 0]) * k]]); o.append((D, np.array([(i, (i + 1) % n, n) for i in range(n)]), 'lampy', True))
    for x in (-.055, 0, .055): V, T = tube(np.array([c + np.array([x, -.055, -.105]) * k, c + np.array([x, -.055, .105]) * k]), .011 * k, 4, up=(1, 0, 0)); o.append((V, T, 'iron', True))
    return o
def crownsw(h, s):
    k = h.k; o = []; L = [((x, .02, .11), (x * 4.2, .15, 1), l, .021, m) for x, l, m in ((-.10, .20, 'steel'), (-.055, .30, 'sword'), (0, .38, 'steel'), (.055, .30, 'hotst'), (.10, .20, 'sword'))]; f = bladesat('head', L); return f
def jawmask(h, s):   # глухой шлем со щелью
    k = h.k; c = h.H['head'] + np.array([0, -.02, .055]) * k; c = s.hc + (c - s.hc) * s.hs; V, T = lathe([(.02, .135), (.095, .105), (.132, .02), (.128, -.06), (.10, -.125), (.04, -.155)], c, 14, k=k); f = V[T].mean(1); dz = f[:, 2] - c[2]; m = np.where((f[:, 1] < c[1] - .04 * k) & (np.abs(dz - .012 * k) < .030 * k), ID['lampy'], np.where((f[:, 1] < c[1] - .05 * k) & (dz < -.075 * k), ID['lampr'], ID['iron'])); return [(V, T[:, ::-1], m, True)]
# ── оружие ──
cw('c_shovel', lambda r: (r.add(strip([(-.46, 0), (.72, 0)], .040), 'wood', .018, 'round'), r.add(bez((.66, .06, 1), (.80, .17), (1.02, .17), (1.16, .05, 1), (1.16, -.05, 1), (1.02, -.17), (.80, -.17), (.66, -.06, 1), n=6), 'iron', .03, 'smooth', .05, .006), r.add(bez((.84, .07, 1), (.95, .12), (1.07, .05), (1.08, -.05), (.95, -.11), (.84, -.06, 1), n=5), 'lava', .04, 'smooth', .03, .03, lambda u, v, d, I: np.where(np.sin(u * 90) * np.sin(v * 80 + 1) > .15, ID['soot'], I)), r.add(rect_(-.52, -.07, -.44, .07), 'wood', .02, 'round')))
cw('c_nozzle', lambda r: (r.add(strip([(-.34, 0), (.62, 0)], (.075, .065, .055)), 'bronze', .03, 'round', None, 0, lambda u, v, d, I: np.where((u / .16 % 1) < .16, ID['iron'], I)), r.add(np.array([(.58, .035), (.86, .10), (.86, -.10), (.58, -.035)]), 'iron', .04, 'smooth', .03, .006), r.add(np.array([(.84, .075), (.90, .06), (.90, -.06), (.84, -.075)]), 'lava', .02, 'flat', None, .03), r.add(strip([(-.10, .0), (-.16, -.16)], .045), 'wood', .02, 'round', None, .01)))
cw('c_melt', lambda r: (r.add(np.array([(.06, .04), (.44, .052), (.60, .030), (.78, .060), (.96, .016), (1.02, -.03), (.82, -.056), (.70, -.030), (.52, -.070), (.30, -.040), (.06, -.045)]), 'slag', .022, 'ridge', None, 0., both(crack('lava', 5, .1, .95, 7, .014), edge('hotst', .010))), r.add(rect_(.03, -.10, .08, .10), 'bronze', .02, 'round', None, .01), grip(r, m='soot', m2='iron'), [r.add(strip([(x, -.03), (x + .01, -.03 - l)], (.022, .008)), 'lava', .012, 'round', None, .004) for x, l in ((.40, .10), (.66, .14), (.86, .08))]))
def fused(r):   # тесак из сплавленных клинков
    rg = np.random.RandomState(4); r.add(strip([(-.62, 0), (.30, 0)], .062), 'iron', .03, 'round', None, 0, lambda u, v, d, I: np.where((u / .12 % 1) < .3, ID['leather'], I))
    r.add(bez((.18, .10, 1), (.60, .24), (1.20, .30), (1.72, .22), (1.98, .02, 1), (1.60, -.17), (.90, -.20), (.18, -.10, 1), n=9), 'slag', .05, 'smooth', .07, 0., both(crack('lava', 9, .3, 1.8, 12, .018), edge('hotst', .020)))
    for i in range(9): x = .32 + i * .165; a = rg.uniform(-.32, .32); z = rg.uniform(-.06, .10); L = rg.uniform(.42, .66); c, s = math.cos(a), math.sin(a); q = lambda u, v: (x + u * c - v * s, z + u * s + v * c); m = ('steel', 'sword', 'hotst', 'iron')[i % 4]; r.add(np.array([q(0, -.034), q(0, .034), q(L * .85, .028), q(L, 0), q(L * .85, -.028)]), m, .02, 'ridge', None, .05 + .003 * i); r.add(np.array([q(-.02, -.08), q(-.02, .08), q(.015, .08), q(.015, -.08)]), 'bronze', .02, 'smooth', .01, .055 + .003 * i)
    r.add(rect_(.10, -.22, .20, .22), 'bronze', .05, 'smooth', .03, .03); r.add(circ((-.66, 0), .06), 'bronze', .03, 'round')
cw('b_fuse', fused)
rg = np.random.RandomState(12)
def bris(n, bx, z0, z1, y0, y1, up, l0, l1, side=0):
    o = []
    for i in range(n): x = rg.uniform(-bx, bx) if not side else side * rg.uniform(.0, bx); o.append(((x, rg.uniform(y0, y1), rg.uniform(z0, z1)), (x * 2.6 + side * .6, rg.uniform(.25, .9), up + rg.uniform(-.2, .5)), rg.uniform(l0, l1), rg.uniform(.020, .030), rg.choice(['steel', 'sword', 'iron', 'hotst', 'sword'])))
    return o
LK2 = dict(
 stoker=(MB, 1.88, dict(bald=1, eye='lampy', belt='leather', beltz='bronze', cuff='leather', boot='leather', glove='leather', mat={'torso': 'skin', 'hip': 'leather', 'uarm': 'skin', 'larm': 'leather', 'thigh': 'soot', 'shin': 'leather', 'foot': 'leather'}, paint=both_(facep('soot', -.13, -.025), lambda s, c, fg, M: (M.__setitem__((fg == 2) & (c[:, 1] < .0) & (np.abs(c[:, 0]) < .15), ID['leather']), M.__setitem__((M == ID['skin']) & (np.sin(c[:, 0] * 37 + 1) + np.sin(c[:, 2] * 29) > 1.15), ID['soot']))), coat=dict(len=.55, m='leather', mb='soot', flare=.10, open=.0, rag=.35, seed=3), locks=topknot('hair'), gear=[at_bone('spine02', sack), hat('band', 'soot')], strips=dict(n1=st((.05, .06, .0), .09, .45, 'red', dir=(.2, .9, -.8), n=7, tip=.4))), 'c_shovel', 'hv'),
 bellow=(M1, 1.80, dict(hair='hair', noeye=1, belt='bronze', beltz='iron', cuff='bronze', glove='leather', boot='leather', mat={'torso': 'soot', 'hip': 'soot', 'uarm': 'soot', 'larm': 'leather', 'thigh': 'soot', 'shin': 'leather', 'foot': 'leather', 'head': 'leather'}, paint=lambda s, c, fg, M: (M.__setitem__((fg == 0) & (np.hypot(np.abs(c[:, 0]) - .036, c[:, 2] - s.ze) < .024) & (c[:, 1] < s.yb - .01), ID['bronze']), M.__setitem__((fg == 0) & (np.hypot(np.abs(c[:, 0]) - .036, c[:, 2] - s.ze) < .015) & (c[:, 1] < s.yb - .01), ID['lampy'])), coat=dict(len=.44, m='leather', mb='soot', trim='bronze', tw=.08, flare=.12, open=.30, rag=.1), gear=[at_bone('spine02', bag), hat('hood', 'soot')]), 'c_nozzle', 'sp'),
 melted=(MB, 1.90, dict(bald=1, noeye=1, mat={'head': 'slag', 'neck': 'slag', 'hand': 'slag', 'torso': 'slag', 'hip': 'slag', 'uarm': 'slag', 'larm': 'slag', 'thigh': 'slag', 'shin': 'slag', 'foot': 'slag'}, trous=0, paint=both_(veins(('slag',), 1.15), lambda s, c, fg, M: M.__setitem__((fg == 0) & (np.abs(np.abs(c[:, 0]) - .034) < .018) & (np.abs(c[:, 2] - s.ze) < .012) & (c[:, 1] < s.yb), ID['lampy'])), gear=[bladesat('spine02', bris(5, .14, -.05, .16, .08, .14, .7, .30, .52)), bladesat('upperarm01.L', bris(2, .04, -.02, .05, -.02, .04, .8, .22, .34, 1))], coat=dict(len=.34, m='soot', mb='slag', flare=.12, open=.4, rag=.8, seed=6)), 'c_melt', 'hv'))
def barrel(h, s):   # бочка-топка вместо груди
    k = h.k; c = h.H['spine02'] + np.array([0, .0, .035]) * k; o = []; prof = [(.10, .30), (.205, .265), (.275, .16), (.300, .02), (.285, -.12), (.235, -.235), (.17, -.28)]; n = 18; V, T = lathe(prof, c, n, k=k); V = V.copy(); V[:, 1] = c[1] + (V[:, 1] - c[1]) * .82; r = np.arange(len(T)) // (2 * n); j = (np.arange(len(T)) % (2 * n)) // 2; m = np.where((j % 6 == 0) & (r > 0) & (r < 5), ID['lava'], np.where((r + j) % 5 == 0, ID['slag'], ID['irnb'])); o.append((V, T[:, ::-1], m, True))
    for z, rr in ((.265, .212), (.165, .284), (-.125, .292), (-.235, .242)): V, T = lathe([(rr, z + .020), (rr + .012, z), (rr, z - .020)], c, n, k=k); V = V.copy(); V[:, 1] = c[1] + (V[:, 1] - c[1]) * .82; o.append((V, T[:, ::-1], 'bronze', True))
    q = c + np.array([.0, -.245, .02]) * k; th = np.linspace(0, 2 * np.pi, 17)[:-1]; ring = lambda R, y: np.column_stack([np.cos(th) * R, np.full(16, y), np.sin(th) * R]) * k + q; A, B, C_ = ring(.150, -.035), ring(.115, -.055), ring(.112, .0); F = [(i, (i + 1) % 16, 16 + (i + 1) % 16) for i in range(16)] + [(i, 16 + (i + 1) % 16, 16 + i) for i in range(16)]
    o += [(np.vstack([ring(.158, .03), A]), np.array(F), 'bronze', True), (np.vstack([A, B]), np.array(F), 'bronze', True), (np.vstack([B, C_]), np.array(F), 'lampr', True), (np.vstack([C_, [q]]), np.array([(i, (i + 1) % 16, 16) for i in range(16)]), 'lampy', True)]
    for x in (-.055, 0, .055): V, T = tube(np.array([q + np.array([x, -.062, -.105]) * k, q + np.array([x, -.062, .105]) * k]), .012 * k, 4, up=(1, 0, 0)); o.append((V, T, 'irnb', True))
    return o
def plate(bone, L):   # щитки из лезвий на руках и ногах
    return bladesat(bone, L)
GOL = mh.mm('male', mus=1., wt=1., race={'asian': .5, 'caucasian': .5}, ideal=.1, tall=.4)
def legs(sd): return [((sd * .03, -.07, .0), (sd * .05, -.06, -1), .30, .060, 'irnb'), ((sd * .09, -.02, .02), (sd * .16, .0, -1), .32, .050, 'steel'), ((sd * .06, .06, .02), (sd * .10, .12, -1), .28, .050, 'sword')]
def shins(sd): return [((sd * .02, -.07, .05), (sd * .02, -.05, -1), .34, .058, 'steel'), ((sd * .07, -.01, .05), (sd * .12, .04, -1), .32, .046, 'hotst'), ((-sd * .05, .0, .05), (-sd * .06, .04, -1), .30, .044, 'irnb')]
def fore(sd): return [((sd * .02, -.03, .02), (sd * .30, -.10, -1), .24, .050, 'steel'), ((sd * .04, .03, .02), (sd * .50, .3, -.8), .30, .036, 'sword'), ((sd * .0, .05, .0), (sd * .2, .6, -.6), .28, .034, 'hotst')]
BK['melt'] = (GOL, 3.15, dict(bald=1, noeye=1, headk=.92, belt='bronze', beltz='lampy', mat={'head': 'irnb', 'neck': 'irnb', 'hand': 'irnb', 'torso': 'irnb', 'hip': 'slag', 'uarm': 'irnb', 'larm': 'irnb', 'thigh': 'irnb', 'shin': 'irnb', 'foot': 'irnb'}, trous=0, paint=veins(('slag', 'irnb'), .62, hot_=('lava', 'lampy')), gear=[at_bone('head', jawmask), bladesat('head', [((x, .03, .10), (x * 4.2, .15, 1), l, .022, m) for x, l, m in ((-.10, .22, 'steel'), (-.055, .32, 'sword'), (0, .40, 'steel'), (.055, .32, 'hotst'), (.10, .22, 'sword'))]), at_bone('spine02', barrel), bladesat('spine01', bris(13, .24, .02, .22, .12, .22, .9, .44, .80)), bladesat('upperarm01.R', bris(6, .09, -.02, .10, -.06, .08, .9, .28, .50, -1)), bladesat('upperarm01.L', bris(6, .09, -.02, .10, -.06, .08, .9, .28, .50, 1))] + [bladesat('upperleg01.L', legs(1)), bladesat('upperleg01.R', legs(-1)), bladesat('lowerleg01.L', shins(1)), bladesat('lowerleg01.R', shins(-1)), bladesat('lowerarm01.L', fore(1)), bladesat('lowerarm01.R', fore(-1))] + shoulders('irnb', 'bronze', 1.95), coat=dict(len=.46, m='slag', mb='lava', trim='bronze', tw=.07, flare=.20, open=.40, rag=.45, seed=9)), 'b_fuse', 'hv')
def mid(p): b = S_(p * TAU); q = P_(hidle(p), lean=9 + b, hr=(-.16, -.44 + .012 * b, -.30), wa=203 + 1.2 * b, er=(-.8, -.1, -.6), hl=(.26, -.34 + .012 * b, .24), el=(.0, -.8, .7), head=(8, -14), cr=1., cl=.8); q.pop('two', None); q.pop('fl_', None); return q
_bc = boss.bclips
def mbc(cls):
    C = _bc(cls); C['idle'] = ((mid, 2.4), [k * .3 for k in range(8)], dict(loop=True, wind=gust)); C['walk'] = ((walkf(mid(0), lean=8, ar=.6), 1.1), [k * .1375 for k in range(8)], dict(loop=True, vel=1.2)); return C
boss.bclips = mbc; bclips = mbc
if __name__ == '__main__':
    from multiprocessing import Pool; t = time.time(); k = sys.argv[1] if len(sys.argv) > 1 else 'look'; mobs.LK.update(LK2)
    if k == 'look':
        L = []
        for n in (sys.argv[2].split(',') if len(sys.argv) > 2 else ['stoker', 'bellow', 'melted', 'melt']):
            rec, H_, lk, wk, cls = (LK2.get(n) or BK[n]); c = Char(rec, H_, lk); wr = rel(wk); C = bclips(cls) if n in BK else clips(cls, n)
            for q, i in (('idle', 0), ('walk', 2), ('atk', 3)): cl, ts, kw = C[q]; f, m = c.clip(cl, ts[:i + 1], sc=SCB if n in BK else None, **{**dict(wind=(-1, 0, 0)), **{a: b for a, b in kw.items() if a != 'loop'}}); L.append((compb(f[i], m[i], wr, None, H_ / 1.84 * .92) if n in BK else comp(f[i], m[i], wr, None)))
        h = max(i.shape[0] for i in L); w = max(i.shape[1] for i in L); L = [np.pad(i, ((h - i.shape[0], 0), ((w - i.shape[1]) // 2, w - i.shape[1] - (w - i.shape[1]) // 2), (0, 0))) for i in L]; print(sheet(L, 6, 2), time.time() - t)
    if k == 'mobs':
        A = {}
        with Pool(2) as p: [A.update(a) for a in p.imap(build, LK2)]
        atlas('m_ash', A, (148, 188), 1024); print(sheet([A[n + '_' + q]['f'][i][56:, 48:-40] for n in LK2 for q, i in (('idle', 0), ('walk', 2), ('atk', 1), ('atk', 2), ('atk', 3), ('atk2', 3), ('hurt', 0), ('die', 5))], 8, 2), time.time() - t)
    if k == 'boss': A = bbuild('melt'); print(sheet([A[q]['f'][i][40:, 60:-60] for q, i in (('idle', 0), ('walk', 2), ('atk', 2), ('atk', 3), ('atk2', 3), ('cast', 3), ('palm', 3), ('leap', 1), ('hurt', 0), ('die', 5))], 5, 1), time.time() - t)
    if k == 'face':
        from skins import bust
        P = [bust(*BK['melt'][:3], ppm=p) for p in (196 * 1.84 / 3.15 * .92, 196 * 1.84 / 3.15 * .80)]; atlas('fash', dict(melt=dict(f=[P[1]], anchor=(0, 0))), (0, 0), 256); print(sheet(P, 2, 4))
