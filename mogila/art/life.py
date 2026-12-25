# Живность земель: вороны, журавли, зайцы, коты, карпы, летучие мыши, крысы, крабы, грифы
from rel import *; from pack import *
import sys, pets
TAU = 2 * math.pi; S = math.sin; C = math.cos
ext('hareb', '#1c1018 #3c2620 #6a4632 #9c7250 #cfa67c #f4dcb8'); ext('greyc', '#0c0c14 #22222e #3e3e4e #626274 #9090a2 #ccccdc'); ext('batw', '#07040c #150c1e #291832 #44284e #6a4274 #a878ac')
L_ = lambda r, P, w, m, z, h=.05, f='round': r.add(strip(P, w), m, h, f, None, z)
# ── журавль ──
def crane(p, k):
    r = Rel(); t = p * TAU
    if k == 'stand' or k == 'preen':
        b = .006 * S(t); q = 1 if k == 'preen' else 0
        for x, z in ((-.06, -.04), (.03, .02)): L_(r, [(x, -.02), (x + .015, -.30), (x - .02, -.62)], (.045, .030, .026), 'ink', z, .02); L_(r, [(x - .07, -.622), (x + .06, -.622)], .022, 'ink', z, .01)
        r.add(bez((-.30, .03 + b), (-.46, -.05 + b), (-.55, -.24 + b), (-.44, -.22 + b), (-.38, -.12 + b), (-.24, -.06 + b), n=5), 'ink', .05, 'ridge', None, .03)
        r.add(bez((-.40, .0 + b), (-.24, .12 + b), (.04, .14 + b), (.20, .06 + b), (.10, -.07 + b), (-.16, -.09 + b), (-.40, .0 + b), n=6), 'milk', .12, 'round', None, .04); [L_(r, bez((.02 - i * .09, .07 + b), (-.16 - i * .08, .02 + b), (-.34 - i * .05, -.05 + b - i * .01), n=5), (.05, .05, .01), 'milk', .13 + i * .01, .03, 'ridge') for i in range(3)]
        N = bez((.14, .07 + b), (.27, .22 + b), (.20, .40 + b), (.27, .56 + b), n=7) if not q else bez((.14, .07 + b), (.30, .22 + b), (.20, .36 + b), (-.02, .27 + b + .02 * S(t * 2)), n=7); L_(r, N, (.10, .062, .055, .05), 'ink', .08); L_(r, N[-5:], (.02, .052, .056), 'milk', .10); h = N[-1]; d = -1 if q else 1; bd = (-.16, -.12) if q else (.20, -.03)
        r.add(np.array([(h[0] + d * .02, h[1] + .024), (h[0] + bd[0], h[1] + bd[1]), (h[0] + d * .02, h[1] - .022)]), 'ochre', .03, 'ridge', None, .09); r.add(circ(h, (.052, .046), 12), 'milk', .05, 'round', None, .12); L_(r, [(h[0] - .03, h[1] + .038), (h[0] + .025, h[1] + .036)], .026, 'gred', .18, .02); r.add(circ((h[0] + d * .018, h[1] + .006), .011, 6), 'ink', .0, 'flat', None, .22)
    else:
        w = S(t); b = -.05 * w
        for z in (-.02, .0): L_(r, [(-.24, .0 + b), (-.62, -.03 + b + z), (-.80, -.02 + b + z)], (.035, .022, .02), 'ink', -.03, .02)
        def wing(z, k2, far):
            a = math.radians(12 + 56 * w) * k2; e1 = np.array([-.02 - .05, .05 + b + .34 * S(a)]); e2 = e1 + np.array([-.20 - .12 * C(a), .36 * S(a * 1.15) - .05]); q0 = np.array([.02, .06 + b])
            for i in range(6): u = i / 5; A = q0 + (e1 - q0) * min(1, u * 2) if u < .5 else e1 + (e2 - e1) * (u - .5) * 2; L_(r, [A, A + np.array([-.20 - .06 * u, -.05 - .06 * (1 - u)])], (.10, .08, .02), 'ink' if u > .35 else ('silver' if far else 'milk'), z + .004 * i, .03, 'ridge')
            L_(r, bez(q0, e1, e2, n=7), (.13, .11, .04), 'silver' if far else 'milk', z + .03)
        wing(-.05, .9, 1); r.add(bez((-.34, .0 + b), (-.16, .09 + b), (.08, .10 + b), (.20, .04 + b), (.06, -.06 + b), (-.14, -.06 + b), (-.34, .0 + b), n=6), 'milk', .10, 'round', None, .04); N = bez((.14, .04 + b), (.34, .05 + b * .6), (.56, .07 + b * .3), n=6); L_(r, N, (.085, .055, .045), 'ink', .05); h = N[-1]; r.add(np.array([(h[0], h[1] + .024), (h[0] + .22, h[1] - .012), (h[0], h[1] - .024)]), 'ochre', .03, 'ridge', None, .06); r.add(circ(h, (.05, .044), 12), 'milk', .05, 'round', None, .09); L_(r, [(h[0] - .03, h[1] + .036), (h[0] + .02, h[1] + .036)], .024, 'gred', .15, .02); wing(.10, 1., 0)
    return r
# ── заяц ──
def hare(p, k, m='milk'):
    r = Rel(); t = p * TAU
    if k == 'sit':
        b = .008 * S(t); e = .05 * S(t) if p < .5 else 0
        r.add(bez((-.22, -.20), (-.24, .02 + b), (-.08, .12 + b), (.08, .06 + b), (.12, -.10), (.10, -.21), (-.22, -.20), n=6), m, .12, 'round', None, .02); r.add(bez((-.22, -.21), (-.20, -.02), (-.06, .0), (.02, -.12), (-.02, -.215), (-.22, -.21), n=5), m, .08, 'round', None, .12); r.add(circ((-.24, -.10), .055, 10), m, .05, 'round', None, .05); L_(r, [(.06, -.06), (.09, -.20), (.14, -.21)], (.06, .045, .04), m, .10)
        for x, z in ((.06, .02), (.12, .16)): L_(r, bez((x, .16 + b), (x - .03 - e, .30 + b), (x - .08 - e * 1.6, .43 + b), n=5), (.035, .06, .018), m, z, .03); L_(r, [(x - .01, .20 + b), (x - .05 - e, .36 + b)], (.012, .02, .006), 'rose', z + .03, .005) if z > .1 else 0
        hx, hy = .13, .11 + b
    else:
        a = S(t); b = .10 * max(0, S(t + .6)) + .02; s = .07 * a; ang = .10 * C(t)
        r.add(bez((-.26 - s, -.02 + b - ang), (-.14, .10 + b), (.06, .09 + b), (.20 + s, .02 + b + ang), (.08, -.08 + b), (-.12, -.09 + b), (-.26 - s, -.02 + b - ang), n=6), m, .11, 'round', None, .02); r.add(circ((-.27 - s, .03 + b - ang), .05, 10), m, .05, 'round', None, .04)
        for x0, d, z in ((-.16, -1, .10), (-.20, -1, -.02), (.12, 1, .09), (.16, 1, -.02)): L_(r, [(x0, -.03 + b), (x0 + d * (.06 + .16 * a), -.12 + b), (x0 + d * (.05 + .26 * a) + .02, -.20 + b * .7 + .02 * abs(a))], (.12 if d < 0 else .07, .055, .035), m, z)
        hx, hy = .25 + s, .10 + b + ang
        for x, z in ((hx - .05, .02), (hx - .01, .16)): L_(r, bez((x, hy + .03), (x - .12, hy + .10 + .03 * a), (x - .25, hy + .08 + .05 * a), n=5), (.03, .055, .015), m, z, .03)
    r.add(bez((hx - .08, hy), (hx - .02, hy + .07), (hx + .07, hy + .04), (hx + .11, hy - .02), (hx + .03, hy - .06), (hx - .08, hy), n=5), m, .07, 'round', None, .14); r.add(circ((hx + .035, hy + .015), .017, 7), 'ink', .0, 'flat', None, .24); r.add(circ((hx + .105, hy - .01), .012, 6), 'rose', .0, 'flat', None, .24)
    return r
# ── кот ──
def cat(p, k, m='crowb', ey='ggold'):
    r = Rel(); t = p * TAU
    if k == 'run':
        b = .03 * S(t * 2); L_(r, bez((-.30, .06 + b), (-.50, .10 + b), (-.66, .16 + .08 * S(t) + b), (-.80, .28 + .10 * S(t) + b), n=7), (.07, .055, .045, .03), m, .02)
        for x0, ph, z in ((-.22, .05, -.04), (.20, .55, -.04), (-.28, .15, .10), (.15, .66, .10)): a = S(t + ph * TAU); u = max(0, C(t + ph * TAU)); L_(r, [(x0, -.01 + b), (x0 + a * .08, -.15 + u * .04 + b), (x0 + a * .24, -.29 + u * .12)], (.11, .055, .04), m, z)
        r.add(bez((-.34, .04 + b), (-.20, .10 + b), (.02, .08 + b), (.22, .12 + b), (.27, .03 + b), (.14, -.07 + b), (-.10, -.05 + b), (-.26, -.07 + b), (-.34, .04 + b), n=6), m, .11, 'round', None, .05); hx, hy = .31, .14 + b
    else:
        b = .006 * S(t); w = S(t); L_(r, bez((-.14, -.24), (-.30, -.26), (-.42, -.20 + .02 * w), (-.46 + .03 * w, -.06 + .03 * w), n=7), (.07, .055, .05, .035), m, .0)
        r.add(bez((-.20, -.27), (-.22, -.10), (-.08, .10 + b), (.05, .17 + b), (.12, .08 + b), (.10, -.10), (.09, -.27), (-.20, -.27), n=6), m, .12, 'round', None, .04); r.add(bez((-.20, -.27), (-.19, -.12), (-.06, -.08), (.0, -.20), (-.02, -.275), (-.20, -.27), n=5), m, .07, 'round', None, .13); L_(r, [(.07, .02), (.09, -.15), (.10, -.265), (.14, -.27)], (.09, .055, .05, .04), m, .12); hx, hy = .09, .22 + b
        if k == 'lick': hx, hy = .13, .14 + .012 * S(t * 2); L_(r, [(.06, .0), (.18, .02), (.17, .10)], (.07, .05, .045), m, .16)
    for x, z in ((-.045, .08), (.045, .19)): r.add(np.array([(hx + x - .045, hy + .05), (hx + x + .045, hy + .055), (hx + x - .005, hy + .155)]), m, .03, 'ridge', None, z)
    r.add(bez((hx - .10, hy), (hx - .05, hy + .085), (hx + .06, hy + .08), (hx + .12, hy + .0), (hx + .09, hy - .055), (hx - .03, hy - .075), (hx - .10, hy), n=5), m, .09, 'round', None, .12); [r.add(circ((hx + x, hy + .014), (.018, .015), 7), ey, .0, 'flat', None, .24) for x in ((.02, .078) if k != 'lick' else ())]
    return r
# ── карп, краб ──
def koi(p, a='milk', c='crim'):
    r = Rel(); t = p * TAU; f = lambda x: .035 * S(t - x * 5) * (.35 - x)
    B = [(x, f(x)) for x in np.linspace(.34, -.24, 9)]; L_(r, B, (.03, .13, .17, .165, .14, .10, .06), a, .04, .08); tx, ty = B[-1]; w = .07 * S(t + .6); r.add(bez((tx + .02, ty + .02), (tx - .12, ty + .12 + w), (tx - .24, ty + .15 + w), (tx - .15, ty + w * .6), (tx - .23, ty - .12 + w), (tx - .11, ty - .09 + w), (tx + .02, ty - .02), n=4), a, .03, 'ridge', None, .02); r.add(np.array([(.10, .06 + f(.1)), (.02, .15 + f(0)), (-.10, .055 + f(-.1))]), c, .03, 'ridge', None, .01); r.add(np.array([(.12, -.05), (.02, -.13 + w * .3), (.05, -.04)]), a, .02, 'ridge', None, .10)
    for x, l in ((.17, .07), (-.02, .09), (-.17, .05)): L_(r, [(x + l, f(x) + .028), (x - l, f(x) + .03)], (.03, .075, .03), c, .13, .01)
    r.add(circ((.27, .018 + f(.27)), .014, 6), 'ink', .0, 'flat', None, .2); return r
def crab(p):
    r = Rel(); t = p * TAU
    for sd in (-1, 1):
        for i in range(3): a = .05 * S(t + i * 2 + sd); L_(r, [(sd * .10, .0), (sd * (.22 + i * .035), .07 - i * .03), (sd * (.27 + i * .05) + a, -.12)], (.045, .035, .015), 'crim', -.02 + i * .01, .03)
        L_(r, [(sd * .13, .04), (sd * .24, .13), (sd * .20, .21 + .02 * S(t))], (.05, .05, .05), 'crim', .06, .03); r.add(circ((sd * .18, .25 + .02 * S(t)), (.065, .05), 10), 'crim', .05, 'round', None, .08); L_(r, [(sd * .05, .08), (sd * .06, .155)], .02, 'crim', .08, .02); r.add(circ((sd * .06, .165), .02, 7), 'ink', .01, 'flat', None, .12)
    r.add(bez((-.19, .02), (-.12, .10), (.12, .10), (.19, .02), (.10, -.07), (-.10, -.07), (-.19, .02), n=5), 'crim', .09, 'round', None, .05); return r
# ── летучая мышь, крыса, гриф ──
def bat(p, k):
    r = Rel(); t = p * TAU
    if k == 'hang':
        r.add(bez((-.07, -.02), (-.09, -.18), (-.03, -.32), (.03, -.32), (.09, -.18), (.07, -.02), n=5), 'batw', .07, 'ridge', None, .04); r.add(circ((0, -.33), (.055, .05), 10), 'batw', .05, 'round', None, .08); [r.add(np.array([(s * .015, -.36), (s * .055, -.355), (s * .05, -.43)]), 'batw', .02, 'ridge', None, .06) for s in (-1, 1)]; [r.add(circ((s * .022, -.335), .011, 6), 'gred', .0, 'flat', None, .16) for s in (-1, 1)]; [L_(r, [(s * .03, .0), (s * .03, -.05)], .015, 'ink', .02, .01) for s in (-1, 1)]; return r
    w = S(t); b = -.04 * w
    for s, z in ((-1, -.03), (1, .06)): a = math.radians(8 + 52 * w); e1 = (s * .17, .05 + b + .17 * S(a)); e2 = (s * (.22 + .22 * C(a * 1.3)), b + .34 * S(a) - .02); r.add(np.array([(0, .05 + b), e1, e2, (e2[0] * .80, e2[1] - .11), (e2[0] * .62, e2[1] * .7 + b * .3 - .05), (s * .16, b - .10), (s * .09, b - .03), (0, -.06 + b)]), 'batw', .03, 'ridge', None, z); L_(r, [(0, .05 + b), e1, e2], (.03, .022, .012), 'crowb', z + .03, .02)
    r.add(circ((0, b), (.055, .085), 12), 'crowb', .06, 'round', None, .10); r.add(circ((.0, .09 + b), .05, 10), 'crowb', .05, 'round', None, .12); [r.add(np.array([(s * .015, .12 + b), (s * .055, .11 + b), (s * .05, .19 + b)]), 'crowb', .02, 'ridge', None, .11) for s in (-1, 1)]; [r.add(circ((s * .02, .095 + b), .011, 6), 'gred', .0, 'flat', None, .2) for s in (-1, 1)]; return r
def rat(p):
    r = Rel(); t = p * TAU; b = .015 * S(t * 2); L_(r, bez((-.18, -.02), (-.32, -.05 + .03 * S(t)), (-.46, -.02 + .05 * S(t + 1)), (-.58, -.06 + .05 * S(t + 2)), n=6), (.03, .022, .015, .008), 'rose', .0, .01)
    for x0, ph, z in ((-.12, 0, -.02), (.10, .5, -.02), (-.15, .3, .08), (.07, .8, .08)): a = S(t + ph * TAU); L_(r, [(x0, -.03 + b), (x0 + a * .07, -.12 + max(0, C(t + ph * TAU)) * .03)], (.06, .03), 'leather', z, .02)
    r.add(bez((-.21, -.02 + b), (-.12, .08 + b), (.06, .07 + b), (.18, .03 + b), (.29, -.025 + b), (.16, -.06 + b), (-.08, -.08 + b), (-.21, -.02 + b), n=5), 'leather', .09, 'round', None, .04); r.add(circ((.12, .075 + b), .035, 9), 'leather', .03, 'round', None, .10); r.add(circ((.20, .012 + b), .013, 6), 'gred', .0, 'flat', None, .16); return r
def vult(p):
    r = Rel(); w = .10 * S(p * TAU)
    for s, z in ((-1, -.02), (1, .05)):
        for i in range(5): u = .55 + i * .11; r.add(np.array([(s * u * .62, .06 + w * u), (s * (u + .06) * .66, .07 + w * u), (s * (.40 + i * .13), .02 + w * (1 + i * .1) - .13 + i * .055)]), 'ink', .02, 'ridge', None, z)
        r.add(bez((0, .05), (s * .22, .11 + w * .5), (s * .52, .09 + w), (s * .74, .04 + w * 1.4), (s * .50, .0 + w), (s * .22, -.06 + w * .4), (0, -.05), n=5), 'crowb', .05, 'ridge', None, z + .01)
    r.add(np.array([(-.05, -.02), (.05, -.02), (.10, -.24), (0, -.20), (-.10, -.24)]), 'crowb', .03, 'ridge', None, .02); r.add(circ((0, .0), (.06, .11), 12), 'crowb', .06, 'round', None, .08); r.add(circ((.0, .13), .035, 9), 'rose', .04, 'round', None, .09); return r
def build():
    A = {}
    def clip(n, L, d, ppm, w, h, org, loop=1, ang=None, ft=0.): A[n] = dict(f=[r.draw(w, h, ppm, org, math.radians(ang[i]) if ang else 0., 4) for i, r in enumerate(L)], d=d, loop=loop, anchor=(org[0], org[1] + round(ft * ppm)))   # ft: ступни ниже середины, в долях роста
    cr = [pets.crow(i / 2, 0) for i in range(2)]; clip('crow_sit', cr, [900, 260], 31, 46, 34, (22, 24), ft=.27); clip('crow_peck', [pets.crow(0, 0)] * 4, [220, 90, 130, 90], 31, 46, 38, (20, 27), 1, [-10, -34, -44, -22], .27); clip('crow_fly', [pets.crow(i / 6, 1) for i in range(6)], [62] * 6, 31, 52, 56, (28, 30))
    clip('crane_stand', [crane(i / 6, 'stand') for i in range(6)], [260] * 6, 46, 56, 78, (26, 46), ft=.63); clip('crane_preen', [crane(i / 4, 'preen') for i in range(4)], [170] * 4, 46, 56, 78, (26, 46), ft=.63); clip('crane_fly', [crane(i / 8, 'fly') for i in range(8)], [84] * 8, 46, 84, 76, (42, 40))
    for n, m in (('hare', 'milk'), ('hareb', 'hareb')): clip(n + '_sit', [hare(i / 6, 'sit', m) for i in range(6)], [420, 180, 180, 420, 700, 300], 40, 36, 36, (16, 25), ft=.215); clip(n + '_run', [hare(i / 6, 'run', m) for i in range(6)], [58] * 6, 40, 40, 36, (18, 24), ft=.20)
    for n, m, e in (('cat', 'crowb', 'ggold'), ('catg', 'foxo', 'ggreen'), ('cats', 'greyc', 'gblue')): clip(n + '_sit', [cat(i / 8, 'sit', m, e) for i in range(8)], [240] * 8, 44, 44, 40, (24, 26), ft=.275); clip(n + '_lick', [cat(i / 4, 'lick', m, e) for i in range(4)], [150] * 4, 44, 44, 40, (24, 26), ft=.275); clip(n + '_run', [cat(i / 8, 'run', m, e) for i in range(8)], [52] * 8, 44, 64, 42, (36, 27), ft=.29)
    for n, a, c in (('koi', 'milk', 'crim'), ('koig', 'foxo', 'ink'), ('koik', 'greyc', 'silver')): clip(n, [koi(i / 6, a, c) for i in range(6)], [110] * 6, 44, 40, 24, (22, 12))
    clip('crab', [crab(i / 4) for i in range(4)], [90] * 4, 42, 40, 30, (20, 21), ft=.13); clip('bat_hang', [bat(0, 'hang')], [500], 44, 22, 28, (11, 3)); clip('bat_fly', [bat(i / 5, 'fly') for i in range(5)], [52] * 5, 44, 48, 44, (24, 24)); clip('rat', [rat(i / 4) for i in range(4)], [55] * 4, 40, 44, 18, (25, 11), ft=.12); clip('vultf', [vult(i / 4) for i in range(4)], [200] * 4, 17, 34, 16, (17, 8)); clip('cranef', [crane(i / 8, 'fly') for i in range(8)], [90] * 8, 17, 36, 30, (18, 16)); clip('crowf', [pets.crow(i / 6, 1) for i in range(6)], [80] * 6, 13, 26, 24, (13, 13)); return A
if __name__ == '__main__':
    A = build(); atlas('life', A, (0, 0), 512); L = []
    for k in A: L += A[k]['f'][:3 if 'fly' in k or 'run' in k else 1] if k != 'crane_fly' else [A[k]['f'][0], A[k]['f'][2], A[k]['f'][5]]
    W = 1000; x = y = h = 0; R = np.zeros((420, W, 3), np.uint8); R[:] = (74, 60, 84); s = 3
    for im in L:
        im = np.repeat(np.repeat(im, s, 0), s, 1)
        if x + im.shape[1] > W: x = 0; y += h; h = 0
        if y + im.shape[0] > R.shape[0]: R = np.vstack([R, np.full((300, W, 3), (74, 60, 84), np.uint8)])
        a = im[..., 3] > 0; R[y:y + im.shape[0], x:x + im.shape[1]][a] = im[..., :3][a]; x += im.shape[1]; h = max(h, im.shape[0])
    cv2.imwrite('/tmp/life.png', R[:y + h, :, ::-1]); print(R.shape, len(L))
