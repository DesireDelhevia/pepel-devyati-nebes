# Девять клинков учеников в спине: приметы Небесного Демона, общие для владыки (deep.py) и облика героя (skins2.py)
from skins import *
import math
ext('dead', '#17141c #2c2733 #4a4350 #6f6673 #9a909a #cfc6cb'); ext('dkarm', '#08070d #14111c #262031 #41374f #6f6080 #b3a3c0'); ext('vblade', '#020104 #06040b #0c0815 #150e24 #22173c #4a3478'); ext('voidk', '#040309 #0a0712 #150f22 #251a3a #413060 #7a5fb0')
# ── девять клинков учеников: точка на спине, направление, сколько торчит, сталь, гарда, обмотка, лента, вид
NINE9 = [((.05, .13, .17), (.05, .62, .86), .30, 'steel', 'bronze', 'orange', 'cross'),      # Печь
         ((-.09, .13, .13), (-.12, .86, .60), .36, 'frost', 'silver', 'deepb', 'round'),     # Дождь
         ((.10, .13, .08), (.12, .96, .34), .44, 'silver', 'white', 'milk', 'wing'),          # Журавль
         ((-.03, .14, .04), (-.02, 1.0, .12), .30, 'steel', 'goldb', 'ochre', 'round'),       # Тишина
         ((.08, .14, -.02), (.08, 1.0, -.10), .46, 'steelr', 'gold', 'crim', 'cross'),          # Война
         ((-.10, .13, -.06), (-.12, .95, -.30), .34, 'silver', 'violet', 'violet', 'wing'),   # Лица
         ((.03, .14, -.11), (.05, .86, -.50), .30, 'jadec', 'bronze', 'jadec', 'round'),      # Травы
         ((-.07, .13, -.16), (-.08, .74, -.70), .33, 'steel', 'ink', 'white', 'cross'),       # Кисть
         ((.0, .13, .22), (.0, .34, 1.0), .50, 'milk', 'goldb', 'milk', 'wing')]             # Меч: самый верхний и самый длинный
def hilts(L=NINE9, bone='spine02', sc=1.22):
    """клинки, вошедшие в спину: наружу торчат сталь, гарда и рукоять"""
    def b(h, s):
        k = h.k * sc; o = []; c = h.H[bone]
        for p, d, ln, mb, mg, mw, kind in L:
            d = nz(np.array(d, float)); q = nz(np.cross(d, (1, .12, 0))); n = nz(np.cross(d, q)); P = np.array(p, float) * h.k + c; A = P - d * .06 * k; B_ = P + d * ln * k; w = .025 * k
            V = np.array([A + q * w, A + n * w * .4, A - q * w, A - n * w * .4, B_ + q * w * 1.12, B_ + n * w * .45, B_ - q * w * 1.12, B_ - n * w * .45]); F = []
            for i in range(4): j = (i + 1) % 4; F += [(i, j, 4 + j), (i, 4 + j, 4 + i)]
            o.append((V, np.array(F), mb, True))
            gw = {'cross': .085, 'round': .058, 'wing': .075}[kind] * k; gt_ = {'cross': .020, 'round': .026, 'wing': .022}[kind] * k; up = {'cross': 0, 'round': 0, 'wing': -.045}[kind] * k
            G_ = np.array([B_ - q * gw + d * up, B_ - q * gw * .3 - n * gt_, B_ + q * gw * .3 - n * gt_, B_ + q * gw + d * up, B_ + q * gw + d * (up + gt_ * 1.3), B_ + d * gt_ * 1.6 + n * gt_, B_ - q * gw + d * (up + gt_ * 1.3)]); o.append((G_, np.array([(0, 1, 6), (1, 2, 5), (1, 5, 6), (2, 3, 4), (2, 4, 5)]), mg, True))
            T0 = B_ + d * gt_ * 1.2; T1 = T0 + d * .185 * k; V, T = tube(np.array([T0, T0 + d * .09 * k, T1]), np.array([.018, .0155, .018]) * k, 6, up=(1, 0, 0)); m = np.where((np.arange(len(T)) // 3) % 3 == 0, ID[mg], ID[mw]); o.append((V, T, m, True))
            V, T = lathe([(.004, .030), (.026, .014), (.028, -.008), (.006, -.026)], T1 + d * .012 * k, 7, k=k); o.append((V, T[:, ::-1], mg, True))
        return o
    return at_bone(bone, b)
def tails9(L=NINE9, which=((0, .55), (2, .70), (4, .85), (5, .62), (8, .95)), bone='spine02', sc=1.22):
    """ленты на рукоятях"""
    o = {}
    for i, ln in which: p, d, l, mb, mg, mw, kind = L[i]; d = nz(np.array(d, float)); e = np.array(p) + d * (l + .20) * sc; o[f'tl{i}'] = dict(bone=bone, at=tuple(e), dir=(d[0] * .4, d[1] * .9, -.7), w=.05, len=ln, n=9, m=mw, tip=.5)
    return o
def horn1(m='dkarm', k_=1.12):
    """рога: левый обломан"""
    def b(h, s):
        k = h.k; o = []; c = h.H['head']
        for sd, cut in ((1, 9), (-1, 3)):
            P = np.array([(sd * .06, .0, .165), (sd * .115, -.005, .235), (sd * .165, .005, .33), (sd * .155, .03, .44), (sd * .12, .06, .52)])[:cut] * [k_, 1, k_] * k + c; P = s.hc + (P - s.hc) * s.hs; r = np.array([.034, .031, .023, .013, .003])[:cut] * k; V, T = tube(P, r, 7, up=(0, 1, .1)); o.append((V, T, m, True))
            for j in (0, 1): V, T = lathe([(.036 - .004 * j, .008), (.040 - .004 * j, .0), (.036 - .004 * j, -.008)], P[0] * (1 - .35 * j) + P[1] * .35 * j + (P[1] - P[0]) * .22, 8, k=k); o.append((V, T, 'goldb', True))
        return o
    return at_bone('head', b)
def chains9(bone, ln=.34):
    """обрывок цепи на запястье"""
    def b(h, s):
        k = h.k; o = []; c = h.H[bone] + np.array([0, 0, -.12]) * k; V, T = lathe([(.060, .030), (.066, .0), (.060, -.030)], c, 10, k=k); o.append((V, T, 'steel', True)); return o
    return at_bone(bone, b)
def hole9(z=.05, r=.052):
    """дыра в груди: туда вошёл девятый клинок. Из неё светит"""
    def f(s, c, fg, M):
        k = s.h.k; zc = s.h.H['spine01'][2] + z * k; q = np.hypot(c[:, 0] - .02 * k, (c[:, 2] - zc) * .8); u = (fg == 2) & (c[:, 1] < .02 * k); M[u & (q < r * 1.55 * k)] = ID['crim']; M[u & (q < r * k)] = ID['gviol']; M[u & (q < r * .55 * k)] = ID['fur' if 'fur' in ID else 'white']
        a = np.arctan2(c[:, 2] - zc, c[:, 0]); M[u & (q < r * 3.4 * k) & (np.abs(np.sin(a * 3.5 + np.sin(q * 60 / k) * .5)) < .10 + .10 * (1 - q / (r * 3.4 * k)))] = ID['gviol']
    return f
# облик героя: учитель, каким он был бы сейчас
TEACH = (REC, 1.92, dict(hair='white', eye='gviol', lapel='crim', inner='voidk', belt='crim', beltz='goldb', beltw=.05, collar='voidk', cuff='goldb', boot='plate', bootz=.42, glove='plate', mat=dict(torso='voidk', hip='voidk', uarm='voidk', larm='plate', thigh='voidk', shin='plate', foot='plate'), paint=seq(cracks('gviol', .95, (4, 7, 8)), hole9(.05, .040)),
    coat=dict(len=.92, m='voidk', mb='crim', trim='goldb', tw=.05, te=.03, flare=.24, open=.30, rag=.38, seed=21), locks=back_locks(15, .92, .021, 4, 'white') + bangs(1.0), gear=[horn1('dkarm', 1.0), hilts(NINE9, 'spine02', 1.02)] + shoulders('plate', 'goldb', 1.18), strips=tails9(NINE9, ((2, .60), (4, .75), (8, .85)), 'spine02', 1.02)))
