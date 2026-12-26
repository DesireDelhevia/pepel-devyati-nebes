# Спутники: фонарь рыбака, ворон, лисёнок, черепаха со стелой
from rel import *; from pack import *
import sys
ext('crowb', '#04040a #0b0b14 #171726 #2a2a40 #474866 #8c90b4'); ext('lampy', '#8a3a10 #d87820 #ffb03c #ffd878 #fff0b8 #ffffe8'); ext('koi', '#3c0810 #7c1016 #bc2018 #e83c20 #ff6a34 #ffb468'); ext('koif', '#4c0a1c #8c1428 #c82a30 #ee4c3c #ff7c54 #ffc890'); TAU = 2 * math.pi; S = math.sin; C = math.cos
P = lambda x, y, a, l: (x + C(a) * l, y + S(a) * l)
def limb(r, a, b, c, w, m, z, f='ink'):
    r.add(strip(bez(a, b, c, n=5), w), m, .05, 'round', None, z)
def kit(p, run=1, look=0.):
    """лисёнок: бег или сидя-стоя"""
    r = Rel(); t = p * TAU; b = .03 * S(t * 2) if run else .008 * S(t); hz = b
    # хвост: пышный, кончик горит синим
    sw = .10 * S(t + 1.2) if run else .07 * S(t); Tl = bez((-.30, .04 + hz), (-.52, .10 + sw * .4 + hz), (-.70, .20 + sw + hz), (-.90, .22 + sw * 1.6 + hz), n=8); r.add(strip(Tl, (.07, .20, .24, .02)), 'foxo', .09, 'round', None, .02); T2 = bez((-.74, .20 + sw * 1.15 + hz), (-.86, .23 + sw * 1.5 + hz), (-1.02, .30 + sw * 2.0 + hz), n=6); r.add(strip(T2, (.17, .15, .01)), 'gblue', .07, 'round', None, .06)
    # лапы: дальняя пара, ближняя пара
    for k, (x0, ph, far) in enumerate(((-.24, .0, 1), (.22, .5, 1), (-.30, .12, 0), (.16, .62, 0))):
        if run: a = S(t + ph * TAU); up = max(0, C(t + ph * TAU)); kx = x0 + a * .07; fx = x0 + a * .21; fz = -.36 + up * .13; kz = -.18 + up * .05 + hz
        else: kx = x0 + (.02 if x0 > 0 else -.03); fx = x0 + .01; fz = -.36; kz = -.18
        limb(r, (x0, -.02 + hz), (kx, kz), (fx, fz), (.13, .07, .05) if x0 < 0 else (.10, .065, .05), 'foxo', -.04 if far else .10); r.add(strip([(kx * .4 + fx * .6, kz * .4 + fz * .6), (fx, fz), (fx + .05, fz - .005)], (.055, .055, .04)), 'ink', .05, 'round', None, -.03 if far else .115)
    # тело, грудь
    r.add(bez((-.36, .03 + hz, 0), (-.28, .13 + hz), (-.02, .115 + hz), (.22, .15 + hz), (.32, .06 + hz), (.22, -.08 + hz), (-.02, -.07 + hz), (-.26, -.09 + hz), (-.36, .03 + hz), n=6), 'foxo', .13, 'round', None, .05); r.add(bez((.20, .12 + hz, 1), (.33, .08 + hz), (.27, -.08 + hz), (.10, -.085 + hz, 1), (.18, .02 + hz), n=5), 'milk', .05, 'round', None, .14)
    # голова
    hx, hy = .34, .20 + hz * .6 + look * .02; e = .02 * S(t * 2) if run else 0
    for dx, z, m in ((-.075, .10, 'foxo'), (.02, .20, 'foxo')): r.add(np.array([(hx + dx - .055, hy + .07), (hx + dx + .055, hy + .085), (hx + dx - .04 - e, hy + .26)]), m, .03, 'ridge', None, z); r.add(np.array([(hx + dx - .025, hy + .09), (hx + dx + .03, hy + .10), (hx + dx - .028 - e, hy + .20)]), 'ink', .01, 'ridge', None, z + .03)
    r.add(bez((hx - .15, hy + .02), (hx - .08, hy + .11), (hx + .05, hy + .11), (hx + .13, hy + .03), (hx + .27, hy - .035), (hx + .13, hy - .085), (hx - .05, hy - .11), (hx - .15, hy + .02), n=5), 'foxo', .11, 'round', None, .15); r.add(bez((hx + .02, hy - .02, 1), (hx + .14, hy - .005), (hx + .265, hy - .04), (hx + .13, hy - .09), (hx - .06, hy - .11, 1), n=5), 'milk', .04, 'round', None, .245); r.add(circ((hx + .262, hy - .03), .026, 8), 'ink', .02, 'round', None, .30); r.add(circ((hx + .075, hy + .035), (.026, .030), 8), 'gblue', .01, 'flat', None, .32)
    return r
def crow(p, fly=1):
    r = Rel(); t = p * TAU; b = -.04 * S(t) if fly else .006 * S(t); w = S(t)
    if fly:
        r.add(np.array([(-.24, .02 + b), (-.60, .10 + b), (-.66, .0 + b), (-.58, -.06 + b), (-.24, -.06 + b)]), 'crowb', .04, 'ridge', None, .0)   # хвост
        def wing(z, k, m): A = math.radians(20 + 58 * w) * k; q = (.02, .05 + b); e = P(*q, math.pi - A * .55 - .15 if A > 0 else math.pi - A * .5, .0); a1 = (q[0] - .10, q[1] + .30 * S(A)); a2 = (q[0] - .26 - .10 * C(A), q[1] + .56 * S(A) - .06 * (1 - w)); r.add(strip(bez(q, a1, a2, n=8), (.20, .30, .10)), m, .05, 'round', None, z); [r.add(strip([(a1[0] * (1 - u) + a2[0] * u, a1[1] * (1 - u) + a2[1] * u), (a1[0] * (1 - u) + a2[0] * u - .17 - .05 * i, a1[1] * (1 - u) + a2[1] * u - .03 + .05 * S(A) * i)], (.09, .02)), m, .04, 'ridge', None, z - .003 * i) for i, u in enumerate((.35, .6, .85, 1.))]
        wing(-.05, .92, 'ink')
    else: r.add(np.array([(-.16, .02), (-.50, -.16), (-.52, -.24), (-.40, -.24), (-.14, -.10)]), 'crowb', .04, 'ridge', None, .0); [r.add(strip([(x, -.10), (x + .02, -.26), (x + .08, -.27)], (.035, .03, .02)), 'bark', .02, 'round', None, -.02) for x in (-.02, .06)]
    r.add(bez((-.28, .0 + b), (-.12, .11 + b), (.12, .12 + b), (.24, .04 + b), (.12, -.10 + b), (-.12, -.09 + b), (-.28, .0 + b), n=6), 'crowb', .12, 'round', None, .04)
    hx, hy = .26, .12 + b * .5; r.add(np.array([(hx + .08, hy + .045), (hx + .28, hy - .02), (hx + .26, hy - .04), (hx + .07, hy - .045)]), 'plate', .04, 'ridge', None, .10); r.add(circ((hx, hy), (.12, .105), 14), 'crowb', .10, 'round', None, .08); r.add(circ((hx + .045, hy + .025), .026, 8), 'gred', .01, 'flat', None, .22)
    if fly: wing(.10, 1., 'crowb')
    else: r.add(bez((.10, .08), (-.04, .10), (-.30, -.04), (-.44, -.16), (-.22, -.12), (.04, -.06), (.10, .08), n=5), 'crowb', .06, 'round', None, .14)
    return r
def turt(p):
    r = Rel(); t = p * TAU; b = .03 * S(t)
    r.add(np.array([(-.20, .16 + b), (.12, .16 + b), (.12, .70 + b), (-.04, .80 + b), (-.20, .70 + b)]), 'steel', .05, 'round', .05, -.02); [r.add(np.array([(-.13, z + b), (.05, z + b), (.05, z + .035 + b), (-.13, z + .035 + b)]), 'ggreen', .01, 'flat', None, .05) for z in (.60, .50, .40, .30)]; r.add(strip([(-.10, .73 + b), (.02, .73 + b)], .03), 'ggold', .01, 'flat', None, .05)   # стела со знаками
    for x, ph, z in ((-.26, .3, -.06), (.22, .8, -.06), (-.32, .0, .10), (.16, .5, .10)): a = S(t + ph * TAU); r.add(strip(bez((x, -.06 + b), (x - .02 + a * .06, -.17 + b), (x - .08 + a * .14, -.24 + b + .03 * a), n=5), (.13, .12, .07)), 'teal', .05, 'round', None, z)
    r.add(strip(bez((-.42, .0 + b), (-.54, -.03 + b), (-.62, .02 + b + .03 * S(t + 1)), n=4), (.06, .04, .01)), 'teal', .03, 'round', None, .0)
    def pat(u, v, d, I): g = np.abs(((u * 5 + v * 2.2) % 1) - .5); q = np.abs(((v * 6 - u * 1.2) % 1) - .5); I[(g > .43) & (d > .03)] = ID['teal']; I[(q > .45) & (d > .05) & (g < .4)] = ID['ggreen']; return I
    r.add(bez((-.44, -.04 + b, 1), (-.38, .13 + b), (-.16, .25 + b), (.10, .24 + b), (.30, .11 + b), (.36, -.04 + b, 1), (.0, -.08 + b), n=6), 'jade', .16, 'round', None, .05, pat); r.add(strip([(-.45, -.045 + b), (-.05, -.085 + b), (.37, -.045 + b)], (.05, .07, .05)), 'goldb', .04, 'round', None, .16)
    e = .02 * S(t + .6); r.add(strip(bez((.28, .02 + b), (.42, .06 + b + e), (.48, .16 + b + e), n=5), (.16, .13, .12)), 'teal', .06, 'round', None, .04); r.add(bez((.38, .17 + b + e), (.44, .27 + b + e), (.56, .27 + b + e), (.70, .18 + b + e), (.68, .11 + b + e), (.50, .08 + b + e), (.38, .17 + b + e), n=5), 'teal', .09, 'round', None, .08); [r.add(strip([(.46, .26 + b + e), (.36 - i * .04, .36 + i * .03 + b + e)], (.05, .01)), 'goldb', .03, 'ridge', None, .07 + i * .05) for i in (0, 1)]; r.add(circ((.55, .20 + b + e), .028, 8), 'ggold', .01, 'flat', None, .20)
    return r
def lamp(p):
    r = Rel(); t = p * TAU; s = .05 * S(t); f = 1 + .10 * S(t * 3) + .06 * S(t * 5 + 1)
    r.add(strip(bez((-.09, .30), (-.05, .44), (.05, .44), (.09, .30), n=8), (.03, .03)), 'goldb', .03, 'round', None, .0)
    r.add(np.array([(-.18, .20), (.18, .20), (.10, .32), (-.10, .32)]), 'bronze', .06, 'ridge', None, .10); r.add(np.array([(-.22, .17), (.22, .17), (.22, .21), (-.22, .21)]), 'goldb', .04, 'round', None, .12)
    r.add(np.array([(-.17, -.20), (.17, -.20), (.18, .17), (-.18, .17)]), 'ochre', .02, 'round', .06, .0); r.add(bez((0, -.17), (-.10, -.06 * f), (-.03, .03), (0, .15 * f), (.05, .03), (.10, -.06), (0, -.17), n=5), 'ggold', .04, 'round', None, .05); r.add(bez((0, -.15), (-.045, -.06), (0, .05 * f), (.045, -.06), (0, -.15), n=5), 'gblue', .03, 'round', None, .10)
    [r.add(strip([(x, -.20), (x, .17)], .028), 'bronze', .04, 'round', None, .14) for x in (-.17, -.06, .06, .17)]
    r.add(np.array([(-.21, -.24), (.21, -.24), (.21, -.20), (-.21, -.20)]), 'goldb', .04, 'round', None, .16); r.add(np.array([(-.14, -.31), (.14, -.31), (.18, -.24), (-.18, -.24)]), 'bronze', .05, 'ridge', None, .12)
    r.add(strip(bez((0, -.30), (s * .5, -.42), (s * 1.6, -.56), n=6), (.035, .06, .03)), 'crim', .03, 'round', None, .05); r.add(circ((s * .3, -.35), .035, 8), 'jadec', .03, 'round', None, .09); return r
def carp(p):
    """карп-фонарь: бумага на обручах, свеча внутри, хвост и плавники из шёлка"""
    r = Rel(); t = p * TAU; wy = lambda x: .050 * (1.05 - np.asarray(x) * 1.1) * np.sin(t + np.asarray(x) * 4.6) * .8
    def sail(a, b, c, w, m, z, ph=0., d=.03): q = bez(a, b, c, n=7); k = np.linspace(0, 1, len(q)); q = np.array([(u[0], u[1] + .05 * j * j * S(t * 1 + ph - j * 2.4)) for u, j in zip(q, k)]); r.add(strip(q, w), m, d, 'round', None, z, lambda u, v, d_, I: np.where((np.abs(((u * 5 + v * 15) % 1) - .5) > .42) & (d_ > .012), ID['goldb'], I))
    y0 = float(wy(-.42)); sail((-.40, .02 + y0), (-.58, .20 + y0), (-.92, .27 + y0), (.10, .24, .26, .03), 'koif', .00, .2); sail((-.40, -.01 + y0), (-.60, -.12 + y0), (-.86, -.20 + y0), (.09, .20, .20, .02), 'koif', .02, .9)
    yd = float(wy(-.02)); sail((.14, .17 + yd), (-.02, .33 + yd), (-.32, .36 + yd), (.05, .20, .17, .02), 'koif', .03, 1.4)
    X = np.linspace(-.44, .30, 15); u_ = (X + .44) / .74; th = .055 + .165 * np.sin(np.clip(u_ * .92 + .06, 0, 1) * math.pi * .74) ** .9; top = np.column_stack([X, wy(X) + th]); bot = np.column_stack([X, wy(X) - th * .92])
    def pat(u, v, d, I):
        w = v - wy(u); k = np.floor(w * 14 + .2) % 2; a = ((u * 8.5 + k * .5) % 1) - .5; b = ((w * 14 + .2) % 1) - .5; I[(np.abs(np.hypot(a * 1.0, b * .9 + .22) - .42) < .085) & (w > -.05)] = ID['goldb']; I[(w < -.062) & (d > .012)] = ID['lampy']; I[(np.abs(((u + .03) * 5.4 % 1) - .5) > .462) & (w < -.062)] = ID['koi']; return I
    r.add(np.vstack([top, bot[::-1]]), 'koi', .15, 'round', None, .06, pat)
    yh = float(wy(.30)); r.add(bez((.20, .205 + yh, 1), (.40, .215 + yh), (.525, .115 + yh), (.545, .02 + yh, 1), (.535, -.075 + yh), (.42, -.175 + yh), (.20, -.185 + yh, 1), (.255, .01 + yh), n=6), 'koi', .12, 'round', None, .11); r.add(bez((.27, -.115 + yh, 1), (.40, -.085 + yh), (.50, -.085 + yh, 1), (.42, -.165 + yh), (.24, -.175 + yh, 1), n=5), 'lampy', .04, 'round', None, .20)
    r.add(strip(bez((.255, .15 + yh), (.205, .01 + yh), (.255, -.14 + yh), n=6), .035), 'goldb', .03, 'round', None, .20); r.add(circ((.385, .070 + yh), .082, 12), 'goldb', .03, 'round', None, .235); r.add(circ((.39, .070 + yh), .062, 10), 'milk', .02, 'flat', None, .27); r.add(circ((.402, .070 + yh), .038, 8), 'ink', .01, 'flat', None, .30); r.add(circ((.385, .092 + yh), .014, 6), 'milk', .0, 'flat', None, .34); r.add(strip(bez((.55, -.035 + yh), (.49, -.050 + yh), (.455, -.030 + yh), n=5), .024), 'ink', .0, 'flat', None, .25)
    for i, (z, l) in enumerate(((-.01, .24), (-.04, .20))): r.add(strip(bez((.53 - i * .05, z + yh), (.60, z - .07 + yh), (.545 - i * .05 + .04 * S(t + 1 + i), z - l + yh), n=7), (.030, .026, .010)), 'goldb', .01, 'round', None, .22 - i * .02)
    f = S(t + .8); sail((.14, -.05 + yd), (.05, -.16 + yd - .05 * f), (-.12, -.25 + yd - .09 * f), (.07, .13, .11, .02), 'koif', .22, 2., .04); sail((-.14, -.12 + yd), (-.22, -.20 + yd), (-.34, -.26 + yd), (.05, .09, .07, .01), 'koif', .03, 2.6)
    q = bez((.02, -.17 + yd), (.0 + .02 * S(t), -.32 + yd), (-.05 + .06 * S(t - 1), -.50 + yd), n=8); r.add(strip(q, (.105, .105, .105)), 'milk', .01, 'flat', None, .02, lambda u, v, d, I: np.where((np.abs(((v + .62) / .062 % 1) - .5) < .22) & (d > .026), ID['ink'], I))
    return r
Z = 40
def fr(fn, n, w=96, h=84, ppm=Z, **k): return [fn(i / n, **k).draw(w, h, ppm, (w / 2, h / 2), 0, 4) for i in range(n)]
def build():
    g = 42 + round(.365 * Z)   # пол лисёнка
    A = dict(kit_run=dict(f=fr(kit, 8), d=[62] * 8, loop=1, anchor=(48, g)), kit_idle=dict(f=fr(kit, 6, run=0), d=[170] * 6, loop=1, anchor=(48, g)), crow_fly=dict(f=fr(crow, 8), d=[60] * 8, loop=1, anchor=(48, 42)), crow_sit=dict(f=fr(crow, 4, fly=0), d=[260] * 4, loop=1, anchor=(48, 42 + round(.27 * Z))), turt=dict(f=fr(turt, 8), d=[130] * 8, loop=1, anchor=(48, 42)), lamp=dict(f=fr(lamp, 8, ppm=42), d=[90] * 8, loop=1, anchor=(48, 42)), carp=dict(f=fr(carp, 8, ppm=44), d=[95] * 8, loop=1, anchor=(48, 42)))
    # портрет дракончика: завиток из колец его атласа
    from PIL import Image; J = json.load(open(OUT + '/lungj.json'))['c']; Q = np.array(Image.open(OUT + '/lungj.png').convert('RGBA')); K = np.zeros((84, 96, 4), np.uint8); N = 19
    def pos(s): a = s * .125; r = 17 + 3 * S(a * 1.4); return 46 + C(a + .5) * r + s * .55 - 6, 44 - S(a + .5) * r * .72
    for i in range(N - 1, -1, -1):
        s0 = 34 - i * 1.9; x, y = pos(s0); x2, y2 = pos(s0 + .5); an = math.atan2(-(y2 - y), x2 - x) if i else .12; k = 'h' if i == 0 else 't' if i == N - 1 else 'l' if i in (4, 11) else 's' if i > N - 6 else 'b'; F = J[k]['f']; f = F[int(round(an / TAU * len(F))) % len(F)]; X = int(round(x)) - f[4]; Y = int(round(y)) - f[5]; im = Q[f[1]:f[1] + f[3], f[0]:f[0] + f[2]]; m = im[..., 3] > 0; K[Y:Y + f[3], X:X + f[2]][m] = im[m]
    A['lungj'] = dict(f=[K], d=[100], loop=0, anchor=(48, 42))
    atlas('pets', A, (48, 42), 512); return A
if __name__ == '__main__':
    A = build(); L = []
    for k, c in A.items():
        for i in (0, 2, 4, 6):
            if i < len(c['f']): L.append(c['f'][i])
            else: L.append(np.zeros((84, 96, 4), np.uint8))
    cols = 8; rows = (len(L) + cols - 1) // cols; S_ = np.zeros((rows * 84, cols * 96, 3), np.uint8) + np.array([52, 50, 62], np.uint8)
    for i, im in enumerate(L): y, x = divmod(i, cols); a = im[..., 3:] / 255.; S_[y * 84:y * 84 + 84, x * 96:x * 96 + 96] = (S_[y * 84:y * 84 + 84, x * 96:x * 96 + 96] * (1 - a) + im[..., :3] * a).astype(np.uint8)
    cv2.imwrite('/tmp/pets.png', cv2.resize(S_[..., ::-1], None, fx=2.4, fy=2.4, interpolation=cv2.INTER_NEAREST))
