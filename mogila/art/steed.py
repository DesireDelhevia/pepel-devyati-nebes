# Вороной: конь Генерала. Профиль рельефом, ноги по двум суставам, грива и хвост по ветру; седло записано в каждый кадр
from anim import *; from rel import *; from pack import *
import sys
ext('raven', '#040406 #0a0a12 #141622 #232739 #414a68 #8593b8'); ext('mane', '#030305 #08080f #11111c #1d1f30 #383e5a #6a769c'); ext('hoof', '#0a0808 #1c1614 #3a2c26 #6a5344 #a08a74 #d8c8b0')
FORE = [(0, .46, .0, -14), (.13, .04, .0, 0), (.27, -.42, .02, 44), (.39, -.34, .30, 104), (.54, .06, .46, 116), (.69, .44, .42, 66), (.86, .60, .17, 4), (1, .46, .0, -14)]
HIND = [(0, .42, .0, -8), (.13, .0, .0, 0), (.27, -.50, .03, 48), (.41, -.52, .28, 92), (.56, -.14, .36, 84), (.71, .28, .28, 44), (.87, .50, .09, 4), (1, .42, .0, -8)]
def ik(a, b, l1, l2, s):
    d = b - a; L = min(np.hypot(*d), (l1 + l2) * .999); u = d / (np.hypot(*d) + 1e-9); c = (l1 * l1 + L * L - l2 * l2) / (2 * l1 * L); h = math.sqrt(max(0, 1 - c * c)) * l1; return a + u * c * l1 + np.array([-u[1], u[0]]) * h * s, a + u * L
def rotp(P, a, o=(0, 0)): P = np.asarray(P, float); c, s = math.cos(a), math.sin(a); o = np.asarray(o, float); return (P - o) @ np.array([[c, s], [-s, c]]) + o
class Steed:
    """поза: центр тела (x,z), наклон, шея, голова, четыре стопы (x, z, путо)"""
    def __init__(s, C, pitch, neck, head, feet, t, wind=1., rein=0.): s.C, s.pitch, s.neck, s.head, s.feet, s.t, s.wind, s.rein = np.array(C, float), math.radians(pitch), neck, head, feet, t, wind, rein
    def T(s, P): return rotp(np.asarray(P, float), s.pitch) + s.C
    def leg(s, r, joint, foot, l1, l2, bend, z, far, hind):
        J = s.T([joint])[0]; fx, fz, pa = foot; a = math.radians(-62 + pa * .0) ; pas = .15; an = math.radians(-58 - pa); F = np.array([fx, fz + .02]); fet = F + np.array([-math.cos(math.radians(58 + pa)), math.sin(math.radians(58 + pa))]) * pas; K, fet = ik(J, fet, l1, l2, bend); F = fet + np.array([math.cos(math.radians(58 + pa)), -math.sin(math.radians(58 + pa))]) * pas
        m = 'mane' if far else 'raven'; w1, w2 = ((.30, .15) if hind else (.24, .13)); r.add(strip(bez(J, J * .45 + K * .55 + (np.array([-.03, 0]) if hind else 0), K, n=8), (w1, w1 * .72, w2)), m, .09, 'round', None, z); r.add(circ(K, .075 if hind else .070, 14), m, .07, 'round', None, z + .02); r.add(strip(bez(K, (K + fet) / 2, fet, n=6), (.115, .080, .085)), m, .06, 'round', None, z + .01); r.add(circ(fet, .054, 12), m, .05, 'round', None, z + .02)
        d = (F - fet) / (np.hypot(*(F - fet)) + 1e-9); q = np.array([-d[1], d[0]]); r.add(strip([fet, fet + d * pas * .62], (.085, .095)), m, .05, 'round', None, z + .015); h0 = fet + d * pas * .55; r.add(np.array([h0 + q * .055, h0 - q * .055, h0 + d * .10 - q * .085, h0 + d * .10 + q * .075]), 'hoof', .05, 'round', None, z + .03)
        if not far: r.add(strip([h0 + q * .058, h0 - q * .058], .022), 'goldb', .02, 'round', None, z + .06)
        # щётка над копытом
        r.add(strip(bez(fet - d * .02, fet - q * .03 * 1 + d * .05 - np.array([.05, 0]), fet + d * .10 - np.array([.10, 0]), n=5), (.09, .07, .01)), 'mane', .04, 'ridge', None, z + .04)
    def draw(s, W, H, ppm, org, ang=0.):
        r = Rel(); t = s.t; T = s.T; LF, RF, LH, RH = s.feet; w = s.wind
        # хвост
        q0 = T([(-.74, .22)])[0]; W1 = min(1, w * 1.05)
        for i in range(7):
            e = i - 3; L = (.94 - abs(e) * .08); go = rotp([(-1, .10)], e * .16)[0]; dn = rotp([(-.16, -1)], -e * .055)[0]; d = go * W1 + dn * (1 - W1); d /= np.hypot(*d)
            f = lambda u: q0 + d * L * u + np.array([-.17 * (1 - W1) * math.sin(min(1, u * 1.6) * math.pi / 2), .10 * (1 - W1) * math.sin(math.pi * min(1, u * 1.5))]) + np.array([.05 * (1 - W1) * math.sin(t * TAU + e * .5) * u, .10 * W1 * math.sin(t * TAU + i * .7 - u * 4) * u + .10 * W1 * math.sin(math.pi * u * .9)])
            r.add(strip([f(u) for u in np.linspace(0, 1, 9)], (.07, .13, .11, .01)), 'crim' if i in (1, 5) else 'mane', .05, 'ridge', None, -.02 + .003 * i)
        # дальние ноги
        s.leg(r, (-.44, -.06), RH, .46, .42, 1, -.12, 1, 1); s.leg(r, (.46, -.14), RF, .42, .38, -1, -.10, 1, 0)
        # тело
        B = T(bez((.66, -.06), (.62, .18), (.38, .37), (.06, .28), (-.26, .30), (-.52, .33), (-.74, .20), (-.78, -.02), (-.58, -.20), (-.24, -.27), (.10, -.33), (.42, -.33), (.60, -.22), (.66, -.06), n=6)); r.add(B, 'raven', .26, 'round', None, .0)
        # шея и голова
        n0, pl = T([(.44, .12)])[0], None; na, nl = math.radians(s.neck) + s.pitch, .82; N1 = n0 + np.array([math.cos(na), math.sin(na)]) * nl; mid = (n0 + N1) / 2 + np.array([-math.sin(na), math.cos(na)]) * .09; nk = bez(n0, mid, N1, n=10); r.add(strip(nk, (.58, .44, .33, .26)), 'raven', .17, 'round', None, .04)
        ha = math.radians(s.head) + s.pitch * .5; hd = lambda P: rotp(P, ha) + N1
        # грива: пряди от гребня шеи назад
        for i in range(10):
            u = i / 9; k = u * (len(nk) - 1); j = int(min(k, len(nk) - 2)); p = nk[j] + (nk[j + 1] - nk[j]) * (k - j); wd = np.interp(u, [0, .33, .66, 1], [.58, .44, .33, .26]) / 2; p = p + np.array([-math.sin(na), math.cos(na)]) * wd * .82; L = .46 + .10 * math.sin(i * 2.1); d = np.array([-math.cos(.35 * (1 - w)), .22 * w - .85 * (1 - w)]); d /= np.hypot(*d); f = lambda v: p + d * L * v + np.array([0, .07 * w * math.sin(t * TAU * 1 - v * 5 + i * .9) * v + .07 * math.sin(math.pi * v)]); r.add(strip([f(v) for v in np.linspace(0, 1, 7)], (.10, .12, .08, .01)), 'crim' if i in (2, 6) else 'mane', .05, 'ridge', None, .15 + .006 * (i % 3) - (.17 if i % 3 == 2 else 0))
        # уши
        for x, z in ((-.045, .10), (.03, .24)): r.add(hd([(x - .05, .05), (x + .045, .07), (x - .035, .25)]), 'raven', .04, 'ridge', None, z)
        r.add(hd(bez((-.13, .03), (-.02, .11), (.18, .085), (.40, .055), (.55, .035), (.60, -.045), (.545, -.115), (.40, -.10), (.22, -.145), (.02, -.205), (-.12, -.16), (-.13, .03), n=6)), 'raven', .13, 'round', None, .13)
        r.add(hd(bez((.02, -.18), (.12, -.165), (.18, -.10), (.08, -.05), (-.03, -.08), (.02, -.18), n=5)), 'raven', .05, 'round', None, .24)
        # налобник с рогом, уздечка, глаз
        r.add(hd(bez((-.03, .105, 1), (.14, .10), (.36, .066), (.44, .05, 1), (.34, .012), (.14, .02), (.0, .035), n=5)), 'steelr', .05, 'round', .04, .25); r.add(hd(strip([(.0, .085), (.40, .045)], .022)), 'goldb', .02, 'round', None, .31); r.add(hd([(.06, .09), (.16, .085), (.17, .245)]), 'goldb', .05, 'ridge', None, .27)
        r.add(hd(strip([(.42, .055), (.40, -.105)], .032)), 'goldb', .03, 'round', None, .27); r.add(hd(strip([(-.02, .06), (.03, -.18)], .030)), 'goldb', .03, 'round', None, .29); r.add(hd(strip([(.01, -.04), (.41, -.05)], .024)), 'crim', .02, 'round', None, .28)
        r.add(hd(circ((.125, .012), (.040, .028), 12)), 'ink', .01, 'flat', None, .30); r.add(hd(circ((.130, .013), (.026, .018), 10)), 'gred', .01, 'flat', None, .34); r.add(hd(circ((.535, .0), (.020, .016), 8)), 'ink', .0, 'flat', None, .29); r.add(hd(strip([(.60, -.07), (.47, -.075)], .014)), 'ink', .0, 'flat', None, .29)
        # поводья к седлу
        P0, P1 = hd([(.41, -.09)])[0], T([(.20, .46)])[0]; r.add(strip(bez(P0, (P0 + P1) / 2 + np.array([0, -.10 + s.rein]), P1, n=9), .022), 'crim', .02, 'round', None, .30)
        # плечо и круп поверх
        r.add(T(bez((.34, .22), (.56, .10), (.58, -.14), (.42, -.28), (.24, -.14), (.24, .10), (.34, .22), n=6)), 'raven', .12, 'round', None, .16); r.add(T(bez((-.40, .28), (-.64, .24), (-.76, .02), (-.60, -.18), (-.36, -.14), (-.26, .08), (-.40, .28), n=6)), 'raven', .13, 'round', None, .15)
        # ближние ноги
        s.leg(r, (-.46, -.06), LH, .46, .42, 1, .14, 0, 1); s.leg(r, (.44, -.14), LF, .42, .38, -1, .16, 0, 0)
        # попона, нагрудник, кисть
        CL = [(.24, .345), (.02, .30), (-.40, .325), (-.52, .02), (-.30, -.10), (.02, -.16), (.18, -.04)]; r.add(T(np.array(CL)), 'crim', .05, 'round', .05, .27); r.add(T(strip(CL[2:7], .045)), 'goldb', .03, 'round', None, .31); [r.add(T(circ((x, z), .035, 10)), 'goldb', .03, 'round', None, .31) for x, z in ((-.30, .10), (-.12, .04), (.04, .06))]
        r.add(T(strip(bez((.62, .02), (.46, .10), (.22, .16), n=6), .055)), 'crim', .04, 'round', None, .30); r.add(T(strip(bez((-.50, .14), (-.66, .10), (-.79, .06), n=6), .045)), 'crim', .04, 'round', None, .30); k = T([(.60, -.02)])[0]; r.add(circ(k, .05, 12), 'goldb', .05, 'round', None, .33); [r.add(strip(bez(k, k + np.array([-.06 * w + d, -.12]), k + np.array([-.13 * w + d * 1.6, -.26]), n=6), (.05, .05, .01)), 'crim', .03, 'ridge', None, .32 + .004 * i) for i, d in enumerate((-.05, .05, 0))]
        # седло
        r.add(T(bez((.24, .44, 1), (.15, .37), (-.06, .35), (-.26, .38), (-.36, .50, 1), (-.33, .33), (-.05, .24), (.17, .28), (.24, .44), n=5)), 'leather', .08, 'round', None, .34); r.add(T(circ((.225, .45), .045, 10)), 'goldb', .05, 'round', None, .40); r.add(T(strip([(-.36, .50), (-.31, .39)], .05)), 'goldb', .04, 'round', None, .40)
        im = r.draw(W, H, ppm, org, ang, 4); st = rotp(T([(-.05, .37)]), ang)[0]; return im, (org[0] + st[0] * ppm, org[1] - st[1] * ppm)
def gallop(p):
    f = lambda K, ph, bx: (lambda k: (bx + k[0], max(k[1], 0), k[2]))(key(K, p - ph)); b = math.sin((p + .02) * TAU); return Steed((0, 1.13 + .055 * math.cos((p - .92) * TAU)), 4.5 * math.sin((p - .10) * TAU), 38 - 7 * math.sin((p - .05) * TAU), -34 + 6 * math.sin((p - .05) * TAU), (f(FORE, .40, .42), f(FORE, .52, .42), f(HIND, .0, -.46), f(HIND, .11, -.46)), p, 1.)
def stand(p):
    b = math.sin(p * TAU); g = max(0, math.sin(p * TAU * 1 + 1.0)); return Steed((0, 1.15 + .006 * b), 0, 58 + 2.5 * b, -52 - 3 * b, ((.52 + .05 * g, .10 * g, 40 * g), (.40, 0, 0), (-.62, 0, 0), (-.46, 0, 0)), p, .12 + .05 * b)
def rear(u):
    """дыбом: u 0..1 подъём"""
    e = math.sin(min(1, u) * math.pi / 2); w = .06 * math.sin(u * 20); return Steed((-.10 - .12 * e, 1.13 + .34 * e), 4 + 40 * e, 40 + 6 * e, -44 - 8 * e, ((.62 + .10 * e + w, .52 * e + .42 * e, 110 * e), (.48 + .08 * e - w, .40 * e + .36 * e, 120 * e), (-.50 + .05 * e, 0, 0), (-.34 + .05 * e, 0, 0)), u * .7, .5)
def leap(u): return Steed((0, 1.20), 10 - 22 * u, 40 - 4 * u, -34, ((.92 - .1 * u, .62 - .26 * u, 40 - 30 * u), (.78, .54 - .2 * u, 60 - 40 * u), (-1.02 + .30 * u, .34 + .10 * u, 70), (-.90 + .34 * u, .28 + .14 * u, 80)), .3 + u * .3, 1.)
Z = 46; W, H = 236, 170; OX, OY = 112, 150
def build():
    A = {}
    def clip(k, L, d, loop=0, ang=0.):
        F, M = [], []
        for s in L: im, st = s.draw(W, H, Z, (OX, OY), math.radians(ang)); F.append(im); M.append(dict(g=st, a=ang, l=1))
        A[k] = dict(f=F, m=M, d=d, loop=loop, anchor=(OX, OY))
    for n, a in (('', 0), ('u', 9), ('U', 18), ('d', -9), ('D', -18)): clip('run' + n, [gallop(i / 8) for i in range(8)], [58] * 8, 1, a)
    clip('idle', [stand(i / 8) for i in range(8)], [170] * 8, 1); clip('rear', [rear(u) for u in (.12, .38, .68, 1., 1.06, .98, .62, .28)], [60, 60, 70, 120, 120, 90, 70, 60]); clip('leap', [leap(u) for u in (0, .5, 1)], [90, 120, 120])
    atlas('steed', A, (OX, OY), 1024); return A
if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'look': L = [gallop(i / 8).draw(W, H, Z, (OX, OY))[0] for i in range(8)] + [stand(0).draw(W, H, Z, (OX, OY))[0], stand(.4).draw(W, H, Z, (OX, OY))[0], rear(.4).draw(W, H, Z, (OX, OY))[0], rear(1).draw(W, H, Z, (OX, OY))[0]]
    else: A = build(); L = [A[k]['f'][i] for k, i in (('run', 0), ('runU', 2), ('runD', 4), ('idle', 0), ('rear', 3), ('leap', 0), ('leap', 2), ('run', 5))]
    c = 4; R = np.zeros(((len(L) + c - 1) // c * H, c * W, 3), np.uint8); R[:] = (70, 48, 66)
    for i, im in enumerate(L): y, x = divmod(i, c); a = im[..., 3] > 0; R[y * H:y * H + H, x * W:x * W + W][a] = im[..., :3][a]
    cv2.imwrite('/tmp/steed.png', cv2.resize(R[..., ::-1], None, fx=2, fy=2, interpolation=cv2.INTER_NEAREST))
