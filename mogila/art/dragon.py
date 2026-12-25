# Дракон: голова, тело, лапы и хвост рельефом. Большой — владыка моря, малый — спутник и дух золотого доспеха
from rel import *; from pack import *; from env import bay
import sys
ext('dgold', '#2a1008 #64300e #a05c18 #cf8a26 #e9b544 #fbe28a'); ext('dscale', '#1c0a06 #47200a #764012 #a4681c #c48c2a #dcac48')
PAL = dict(lord=dict(s='dgold', b='bone', m='crim', h='bone', w='goldb', e='eye', d='dscale'), old=dict(s='gold', b='bone', m='crim', h='bone', w='goldb', e='eye', d='bronze'), oldb=dict(s='goldb', b='bone', m='crim', h='bone', w='goldb', e='eye', d='bronze'), gold=dict(s='goldb', b='milk', m='crim', h='bone', w='goldb', e='eye', d='scale'), jade=dict(s='jadec', b='milk', m='goldb', h='goldb', w='goldb', e='eye', d='teal'), storm=dict(s='deepb', b='frost', m='gcyan', h='bone', w='gcyan', e='ggold', d='dusk'))
def sc(m2, k=9., a=0., lo=-9):
    """чешуя: ряды дуг"""
    def f(u, v, d, I):
        r = np.floor(u * k); t = u * k - r; w = np.abs(((v * k * .9 + (r % 2) * .5) % 1) - .5) * 2; I[(t < .10 + .62 * w ** 2.2) & (t > .62 * w ** 2.2 - .14) & (d > .012) & (v > lo)] = ID[m2]; return I
    return f
def rot2(P, a, o): P = np.asarray(P, float) - o; c, s = math.cos(a), math.sin(a); return np.column_stack([P[:, 0] * c - P[:, 1] * s, P[:, 0] * s + P[:, 1] * c]) + o
def head(r, P, mouth=0.):
    """голова в профиль, смотрит вправо; mouth — раствор пасти в радианах; начало координат — в шее"""
    s, b, m, h, w, e, d = (P[k] for k in 'sbmhwed'); H = np.array([.18, -.08]); J = lambda L: rot2([p[:2] for p in L], -mouth, H)
    # грива
    for i, (a, l, wd) in enumerate(((2.55, .62, .16), (2.95, .70, .17), (3.35, .66, .17), (3.75, .56, .15), (2.15, .50, .14), (4.1, .42, .12))):
        q = np.array([.02, .06]); c = bez(q + np.array([.10, .0]), q + np.array([math.cos(a), math.sin(a)]) * l * .55 + np.array([0, .03]), q + np.array([math.cos(a - .16), math.sin(a - .16)]) * l, n=9); r.add(strip(c, (wd, wd * .8, .01)), m, .06, 'ridge', None, .002 * i)
    # рога
    r.add(strip(bez((.14, .26), (-.10, .46), (-.40, .52), (-.66, .70), n=9), (.085, .075, .06, .012)), h, .07, 'round', None, .10); r.add(strip(bez((-.16, .47), (-.26, .62), (-.24, .78), n=7), (.055, .04, .008)), h, .05, 'round', None, .12)
    # нижняя челюсть
    if mouth > .05: r.add(np.vstack([[H + [-.02, .03]], [(.62, .015)], [(.86, .03)], J([(.82, -.12), (.5, -.13)])]), 'blood', .01, 'flat', None, .04); r.add(strip(rot2(bez((.22, -.12), (.50, -.10), (.74, -.09), n=8), -mouth * .62, H), (.07, .08, .02)), 'gred', .03, 'round', None, .055)
    r.add(J(bez((.08, -.10, 1), (.34, -.13), (.60, -.115), (.84, -.10, 1), (.86, -.17), (.70, -.235), (.42, -.25), (.18, -.27), (.02, -.20, 1), n=8)), b, .10, 'smooth', .09, .06)
    for x, l in ((.80, .10), (.70, .06), (.60, .06), (.50, .05)): r.add(J([(x - .022, -.115), (x + .022, -.112), (x + .004, -.115 + l)]), 'milk', .02, 'ridge', None, .13)
    for i, (x, l) in enumerate(((.30, .20), (.16, .26), (.04, .24))): r.add(J(strip(bez((x, -.23), (x - .06, -.23 - l * .5), (x - .16, -.23 - l), n=6), (.08, .06, .008))), m, .05, 'ridge', None, .05 - .004 * i)
    # череп и верхняя челюсть
    r.add(bez((-.10, .16, 1), (.06, .27), (.22, .285), (.36, .20), (.54, .165), (.72, .20), (.86, .18), (.94, .08), (.90, -.03, 1), (.74, -.045), (.52, -.06), (.30, -.07), (.10, -.13), (-.06, -.10), (-.14, .02), n=8), s, .17, 'smooth', .15, .08, sc(d, 8.5, 0, .0))
    r.add(bez((.28, .02, 1), (.52, .03), (.78, .035), (.90, -.03, 1), (.74, -.05), (.52, -.065), (.30, -.075, 1), n=7), b, .05, 'round', None, .17)
    for x, l in ((.86, .15), (.76, .08), (.66, .075), (.56, .07), (.46, .06), (.36, .05)): r.add(np.array([(x - .026, -.045), (x + .024, -.040), (x + .002, -.05 - l)]), 'milk', .025, 'ridge', None, .20)
    # нос, бровь, щека
    r.add(circ((.86, .135), (.055, .05), 14), s, .05, 'round', None, .19); r.add(circ((.875, .135), (.020, .016), 10), 'ink', 0, 'flat', None, .26)
    r.add(bez((.10, .17, 1), (.28, .245), (.46, .175, 1), (.36, .135), (.24, .155), n=6), b, .05, 'round', None, .22); r.add(np.array([(.22, .135), (.34, .160), (.40, .128), (.32, .098), (.24, .10)]), 'ink', .01, 'flat', None, .22); r.add(np.array([(.255, .130), (.335, .150), (.375, .125), (.315, .106), (.265, .11)]), e, .02, 'flat', None, .245); r.add(np.array([(.313, .148), (.328, .148), (.322, .107), (.308, .107)]), 'ink', .0, 'flat', None, .275)
    for i, (a, l) in enumerate(((3.05, .34), (3.45, .36), (3.9, .30))): q = np.array([.10, .02 - .05 * i]); r.add(strip(bez(q, q + np.array([math.cos(a), math.sin(a)]) * l * .6, q + np.array([math.cos(a - .2), math.sin(a - .2)]) * l, n=6), (.09, .07, .01)), b if i % 2 else m, .05, 'ridge', None, .19 - .004 * i)
    # усы
    r.add(strip(bez((.84, .06), (1.02, .02), (1.10, -.16), (.98, -.36), (1.04, -.54), n=9), (.040, .034, .026, .018, .006)), w, .03, 'round', None, .24)
GU = 34 / 108.   # шаг колец в единицах формы: гребень и чешуя повторяются с ним, и стыков не видно
def body(r, P, k=1., fin=1, L=.50):
    s, b, m, h, w, e, d = (P[q] for q in 'sbmhwed')
    if fin: [r.add(bez((x - .085, .13 * k, 1), (x - .13, (.17 + .10) * k), (x - .20, (.17 + .25) * k, 1), (x - .02, (.17 + .13) * k), (x + .075, .13 * k, 1), n=5), m, .05, 'ridge', None, .0) for x in (-GU / 2 + .02, .02, GU / 2 + .02)]
    R = .235 * k; c = np.vstack([circ((GU * .52, 0), (.15, R), 16, -np.pi / 2, np.pi / 2), circ((-GU * .52, 0), (.15, R), 16, np.pi / 2, np.pi * 1.5)])
    def pat(u, v, dd, I):
        q = 4 / GU; t = u * q; r_ = np.floor(t); t = t - r_; w_ = np.abs(((v / k * 7.4 + (r_ % 2) * .5) % 1) - .5) * 2; e_ = .10 + .60 * w_ ** 2; up = v > -.105 * k; I[up & (t < e_) & (t > e_ - .24)] = ID[d]; lo = ~up; I[lo] = ID[b]; I[lo & ((u * 2 / GU) % 1 < .13)] = ID['bark']; I[(v < -.085 * k) & (v > -.115 * k)] = ID[d]; return I
    r.add(c, s, .22 * k, 'cyl', None, .02, pat)
def both_(*fs):
    def f(u, v, d, I):
        for g in fs: I = g(u, v, d, I)
        return I
    return f
def leg(r, P, k=1.):
    body(r, P, k); s, b, m, h, w, e, d = (P[q] for q in 'sbmhwed'); r.add(strip(bez((.04, -.06), (.10, -.30), (-.06, -.46), n=8), (.20, .16, .10)), s, .09, 'round', None, .16, sc(d, 10)); [r.add(strip(bez((-.06, -.44), (-.06 + x * .6, -.52), (-.06 + x, -.60 + abs(x) * .3), n=6), (.07, .055, .008)), h, .04, 'round', None, .2) for x in (-.16, .0, .15)]; r.add(np.array([(.12, -.18), (-.10, -.16), (-.22, .02), (.02, -.06)]), m, .03, 'ridge', None, .15)
def tail(r, P, k=.55):
    s, b, m, h, w, e, d = (P[q] for q in 'sbmhwed'); r.add(strip([(.18, 0), (-.30, .0)], (.30 * k, .10 * k)), s, .08, 'round', None, .03)
    for i, (a, l) in enumerate(((2.70, .62), (3.14, .80), (3.58, .62), (2.35, .40), (3.93, .40))): q = np.array([-.14, 0]); r.add(strip(bez(q, q + np.array([math.cos(a), math.sin(a)]) * l * .5, q + np.array([math.cos(a + (.10 if i % 2 else -.10)), math.sin(a)]) * l, n=7), (.10, .12, .008)), m, .05, 'ridge', None, .02 - .002 * i)
def spin(fn, N, ppm, s, olf=None, **k):
    o = []
    for i in range(N): a = i / N * 2 * math.pi; r = Rel(); fn(r, **k); o.append(r.draw(s, s, ppm, (s / 2, s / 2), a, 4, flip=1 if math.cos(a) > -1e-6 else -1, olf=olf))
    return o
def build(name, P, ppm, N, sizes, mouths=(0.,), hk=1.):
    P = PAL[P]; hs, bs, ls, ts = sizes; an = lambda s: (s // 2, s // 2); A = {}; OL = lambda q=1.: (lambda u, v: (np.abs(u) < GU * .56) | (v > .235 * q) | (v < -.30 * q)); OT = lambda u, v: u < GU * .5
    for i, mo in enumerate(mouths): A['h' if not i else 'h%d' % i] = dict(f=spin(lambda r: head(r, P, mo), N, ppm * hk, hs), anchor=an(hs))
    A['b'] = dict(f=spin(lambda r: body(r, P), N, ppm, bs, OL()), anchor=an(bs)); A['s'] = dict(f=spin(lambda r: body(r, P, .70), N, ppm, bs, OL(.7)), anchor=an(bs)); A['l'] = dict(f=spin(lambda r: leg(r, P), N, ppm, ls, OL()), anchor=an(ls)); A['t'] = dict(f=spin(lambda r: tail(r, P), N, ppm, ts, OT), anchor=an(ts)); atlas(name, A, (0, 0), 1024 if ppm < 60 else 2048); return A
if __name__ == '__main__':
    a = sys.argv[1] if len(sys.argv) > 1 else 'look'
    if a == 'look':
        L = []
        for mo in (0, .55): r = Rel(); head(r, PAL['gold'], mo); L.append(r.draw(260, 200, 112, (110, 112), 0, 4))
        r = Rel(); head(r, PAL['jade'], .3); L.append(r.draw(260, 200, 112, (110, 112), 0, 4))
        for f in (body, leg, tail): r = Rel(); f(r, PAL['gold']); L.append(r.draw(260, 200, 90, (130, 100), 0, 4))
        print(sheet(L, 3, 2))
    if a in ('small', 'all'): build('lungs', 'gold', 17, 24, (74, 24, 32, 36), hk=1.42); build('lungj', 'jade', 13, 24, (60, 20, 28, 30), hk=1.5)
    if a in ('big', 'all'): build('lung', 'lord', 108, 32, (300, 118, 156, 194), (0., .62))
