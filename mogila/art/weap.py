# Оружие. Локальные оси: x вдоль клинка, z к лезвию, рукоять у нуля. Метры
from rel import *
def wrap(m1, m2, p=.030, sl=.9):
    def f(u, v, d, I): I[((u + v * sl) / p % 1) < .5] = ID[m2]; return I
    return f
def runes(m, x0, x1, w=.012, sd=1, per=.055, y=0.):
    rg = np.random.RandomState(sd); n = int((x1 - x0) / per); G = rg.rand(n, 5, 3) > .42
    def f(u, v, d, I):
        i = np.floor((u - x0) / per).astype(int); a = ((u - x0) / per - i) * 7; b = (v - y + w) / (2 * w) * 5; ok = (i >= 0) & (i < n) & (a >= 1) & (a < 5.5) & (b >= 0) & (b < 5) & (d > .004); ii = np.clip(i, 0, n - 1); aa = np.clip(((a - 1) / 1.5).astype(int), 0, 2); bb = np.clip(b.astype(int), 0, 4); I[ok & G[ii, bb, aa]] = ID[m]; return I
    return f
def crack(m, sd=1, x0=0, x1=1, n=5, w=.006):
    rg = np.random.RandomState(sd); S = []
    for _ in range(n):
        p = np.array([rg.uniform(x0, x1), rg.uniform(-.01, .01)]); a = rg.uniform(0, 6.28)
        for _ in range(rg.randint(3, 6)): a += rg.uniform(-.9, .9); q = p + np.array([math.cos(a) * .05, math.sin(a) * .025]); S.append((p, q)); p = q
    def f(u, v, d, I):
        for p, q in S: e = q - p; L2 = e @ e; t = np.clip(((u - p[0]) * e[0] + (v - p[1]) * e[1]) / L2, 0, 1); I[np.hypot(u - p[0] - e[0] * t, v - p[1] - e[1] * t) < w * (1 - .4 * t)] = ID[m]
        return I
    return f
def both(*fs):
    def f(u, v, d, I):
        for g in fs: I = g(u, v, d, I)
        return I
    return f
def edge(m, w=.010, lo=True):
    def f(u, v, d, I): I[(d < w) & ((v > 0) if lo else (v < 9))] = ID[m]; return I
    return f
def grip(r, x0=-.17, x1=.06, w=.034, m='leather', m2='red', p=.032): r.add(strip([(x0, 0), (x1, 0)], w), m, .016, 'round', z=.0, pat=wrap(m, m2, p)); return r
def tassel(r, x, z, m='red', ln=.20, sd=0, bead='jade'):
    rg = np.random.RandomState(sd); r.add(strip(bez((x, z), (x - .03, z - .05), (x - .02, z - .09)), .007), m, .004, 'round', z=-.02); r.add(circ((x - .02, z - .10), .014), bead, .012, 'round', z=-.015)
    for i in range(5): a = (i - 2) * .011; r.add(strip(bez((x - .02 + a * .4, z - .11), (x - .015 + a * 1.2, z - .11 - ln * .5), (x - .02 + a * 2 + rg.uniform(-.01, .01), z - .11 - ln * rg.uniform(.85, 1.05))), (.012, .010, .003)), m, .005, 'round', z=-.02)
    return r
def ring(r, c, R0, w=.012, m='gold', z=.0): r.add(circ(c, R0 + w / 2), m, .010, 'round', bev=w / 2, z=z, hole=[circ(c, R0 - w / 2)]); return r
def gem(r, c, R0, m='gred', rimm='gold', z=.012): r.add(circ(c, R0 * 1.45), rimm, .012, 'round', bev=R0 * .5, z=z - .004); r.add(circ(c, R0), m, .016, 'round', z=z + .004); return r
def jian(L=.92, w=.056, m='steel', tip=.10, pat=None, h=.012, taper=.72): return bez((.075, w / 2, 1), (L - tip, w / 2 * taper, 1), (L, 0, 1), (L - tip, -w / 2 * taper, 1), (.075, -w / 2, 1), n=8), m, h, 'ridge', None, 0., pat
W = {}
def weapon(k):
    def d(f): W[k] = f; return f
    return d
@weapon('sw_iron')
def _(r):
    r.add(*jian(.90, .050)); grip(r, m='leather', m2='wood'); r.add(bez((.05, .055, 1), (.085, .045, 1), (.085, -.045, 1), (.05, -.055, 1), n=3), 'bronze', .02, 'round', z=.01); r.add(circ((-.185, 0), .022), 'bronze', .02, 'round', z=.005)
@weapon('sw_dawn')
def _(r):
    r.add(*jian(1.0, .062, pat=both(edge('ggold', .007, False), runes('gred', .16, .74, .013, 5))), ); r.add(bez((.06, .0, 1), (.10, .055), (.06, .115), (.02, .13), (.045, .085), (.03, .03), (.03, -.03), (.045, -.085), (.02, -.13), (.06, -.115), (.10, -.055), (.06, 0, 1)), 'gold', .022, 'smooth', bev=.018, z=.012); grip(r, m='red', m2='gold', p=.026); gem(r, (.055, 0), .017, 'gred'); ring(r, (-.20, 0), .024, .014); tassel(r, -.22, -.02, 'red', .20, 1, 'gold')
@weapon('sw_night')
def _(r):
    P = bez((.07, .045, 1), (.30, .050), (.62, .038), (.86, .060), (1.02, .115, 1), (.94, .005), (.70, -.035), (.36, -.022), (.07, -.030, 1)); r.add(P, 'night', .018, 'ridge', pat=both(edge('gviol', .008), crack('gviol', 3, .15, .85, 6, .005))); r.add(bez((.03, .10, 1), (.09, .06), (.10, 0), (.085, -.05), (.03, -.075, 1), (.055, -.03), (.055, .04)), 'steel', .02, 'smooth', bev=.014, z=.012); grip(r, m='night', m2='violet'); r.add(bez((-.17, .02, 1), (-.21, .045), (-.25, .02, 1), (-.21, -.005), (-.17, -.02, 1)), 'steel', .016, 'ridge', z=.004); gem(r, (.065, .012), .013, 'gviol', 'steel')
@weapon('hv_moon')
def _(r):
    P = bez((.10, .055, 1), (.36, .085), (.80, .115), (1.16, .16), (1.34, .10, 1), (1.24, -.01), (1.02, -.075, 1), (.94, -.040), (.86, -.070, 1), (.40, -.058), (.10, -.050, 1)); r.add(P, 'steel', .024, 'smooth', bev=.045, pat=both(edge('ice', .016), runes('gblue', .26, .92, .020, 9, .085, .006))); r.add(bez((.05, .10, 1), (.12, .09), (.13, 0), (.12, -.085), (.05, -.10, 1), (.075, 0)), 'gold', .024, 'smooth', bev=.02, z=.014); grip(r, -.36, .07, .040, 'leather', 'blue', .036); gem(r, (.095, 0), .020, 'gblue'); r.add(circ((-.385, 0), .032), 'gold', .02, 'round'); tassel(r, -.40, -.03, 'blue', .24, 2)
@weapon('sp_ember')
def _(r):
    r.add(strip([(-.78, 0), (1.02, 0)], .030), 'wood', .014, 'round', pat=lambda u, v, d, I: np.where((np.abs(u) < .10) & ((u / .026 % 1) < .5), ID['red'], np.where((np.abs(u - .55) < .012) | (np.abs(u - .60) < .008) | (np.abs(u + .5) < .012), ID['gold'], I))); r.add(bez((1.06, 0, 1), (1.12, .055), (1.24, .030), (1.46, 0, 1), (1.24, -.030), (1.12, -.055), (1.06, 0, 1)), 'steel', .018, 'ridge', z=.006, pat=edge('flame', .008, False)); r.add(bez((1.00, .03, 1), (1.05, .10), (1.13, .115, 1), (1.09, .05), (1.09, -.05), (1.13, -.115, 1), (1.05, -.10), (1.00, -.03, 1)), 'gold', .018, 'smooth', bev=.014, z=.004)
    for i in range(7): a = (i - 3) * .3; r.add(strip(bez((1.0, .0), (.95 - .02 * abs(i - 3), a * .13), (.87 - .02 * (i % 2), a * .20 - .015)), (.018, .014, .003)), 'red', .008, 'round', z=.008)
    r.add(bez((-.78, .018, 1), (-.90, 0, 1), (-.78, -.018, 1), n=4), 'gold', .012, 'ridge')

# ── весь арсенал ─────────────────────────────────────────────────────
def B_(r, P, m='steel', h=.014, pat=None, prof='ridge', bev=None, z=0.): r.add(P if isinstance(P, np.ndarray) else bez(*P), m, h, prof, bev, z, pat); return r
def cross(r, w=.075, m='bronze', x=.055, t=.028): r.add(np.array([(x - t / 2, w), (x + t, w * .8), (x + t, -w * .8), (x - t / 2, -w)]), m, .02, 'round', None, .01); return r
def disc(r, R0=.07, m='bronze', x=.06): r.add(circ((x, 0), (R0 * .34, R0)), m, .02, 'round', None, .012); return r
def pom(r, x=-.19, R0=.024, m='bronze'): r.add(circ((x, 0), R0), m, .018, 'round', None, .006); return r
def wing(r, m='white', k=1., x=.05):
    for s in (1, -1):
        for j, (a, l) in enumerate(((.9, .16), (.55, .14), (.2, .11))): r.add(np.array([(x, s * .015), (x - .02 + math.cos(a) * l * .5 * k, s * (math.sin(a) * l * k + .03)), (x - .06 + math.cos(a) * l * .25 * k, s * (math.sin(a) * l * k + .045)), (x - .03, s * .02)]), m, .012, 'smooth', .012, .010 + j * .002)
    return r
def shaft(r, x0=-.80, x1=1.0, w=.030, m='wood', m2='gold', b=(-.5, .55, .62), wr='red'): r.add(strip([(x0, 0), (x1, 0)], w), m, .014, 'round', None, 0, lambda u, v, d, I: np.where((np.abs(u) < .10) & ((u / .026 % 1) < .5), ID[wr], np.where(np.min([np.abs(u - q) for q in b], 0) < .010, ID[m2], I))); r.add(bez((x0, .018, 1), (x0 - .10, 0, 1), (x0, -.018, 1), n=4), m2, .012, 'ridge'); return r
def plume(r, x, m='red', n=6, L=.13): [r.add(strip(bez((x, 0), (x - .05 - .012 * abs(i - n / 2 + .5), (i - n / 2 + .5) * .030), (x - L + .01 * (i % 2), (i - n / 2 + .5) * .05 - .012)), (.018, .014, .003)), m, .008, 'round', None, .008) for i in range(n)]; return r
def saw(x0, x1, n, z, d): return [(x0 + (x1 - x0) * (i + (.0 if j == 0 else .75)) / n, z - (0 if j == 0 else d), 1) for i in range(n) for j in (0, 1)]
w_ = lambda k: weapon(k)
@w_('sw_reed')
def _(r): B_(r, [(.06, .020, 1), (.70, .018), (.92, 0, 1), (.70, -.018), (.06, -.020, 1)], 'steel', .010, edge('jade', .007, False)); disc(r, .045, 'jade'); r.add(strip([(-.18, 0), (.05, 0)], .034), 'moss' if 'moss' in ID else 'jade', .016, 'round', None, 0, lambda u, v, d, I: np.where((u / .06 % 1) < .14, ID['black'], I)); pom(r, m='jade')
@w_('sw_rust')
def _(r): B_(r, np.array([(.07, .03), (.30, .034), (.34, .018), (.40, .034), (.62, .032), (.66, .010), (.72, .026), (.88, 0), (.70, -.026), (.50, -.030), (.46, -.012), (.40, -.030), (.07, -.03)]), 'bronze', .012, both(crack('blood', 7, .1, .8, 9, .010), edge('steel', .006, False))); cross(r, .07, 'bronze'); grip(r, m='wrap', m2='leather'); pom(r)
@w_('sw_crane')
def _(r): r.add(*jian(1.0, .048, pat=runes('ice', .14, .40, .010, 8))); wing(r, 'white', 1.15); grip(r, m='white', m2='steel', p=.024); pom(r, -.19, .026, 'white'); tassel(r, -.21, -.02, 'white', .18, 3, 'gblue')
@w_('sw_river')
def _(r): B_(r, [(.07, .032, 1), (.5, .034), (.82, .026), (.98, 0, 1), (.82, -.026), (.5, -.034), (.07, -.032, 1)], 'steel', .013, lambda u, v, d, I: np.where((np.abs(np.sin(u * 26 + np.sin(v * 90) * 1.2)) < .22) & (d > .006), ID['blue'], I)); disc(r, .066, 'blue'); grip(r, m='blue', m2='white'); pom(r, m='steel'); tassel(r, -.21, -.02, 'blue', .18, 4, 'steel')
@w_('sw_ash')
def _(r): B_(r, [(.07, .034, 1), (.55, .040), (.86, .030), (1.0, .012, 1), (.84, -.020), (.5, -.030), (.07, -.030, 1)], 'ash', .014, both(edge('flame', .010), crack('flame', 5, .2, .9, 6, .006))); cross(r, .08, 'black'); grip(r, m='black', m2='flame'); pom(r, m='black'); gem(r, (.06, 0), .014, 'gred', 'black')
@w_('sw_snake')
def _(r):
    x = np.linspace(.07, .92, 40); o = np.sin((x - .07) * 22) * .014; w = .030 * (1 - ((x - .07) / .9) ** 3); B_(r, np.vstack([np.column_stack([x, o + w]), [(1.02, 0)], np.column_stack([x, o - w])[::-1]]), 'jade', .014, edge('ggreen', .006)); r.add(strip(bez((.05, -.02), (.10, .06), (.04, .11), (-.02, .06), (.03, .01), (.08, -.06), (.03, -.11)), (.02, .034, .030, .026, .024, .02, .006)), 'gold', .018, 'round', None, .014); gem(r, (.055, .10), .010, 'gred'); grip(r, m='jade', m2='gold', p=.024); pom(r, m='gold')
@w_('sw_thunder')
def _(r):
    B_(r, np.array([(.07, .034), (.34, .036), (.38, .050), (.62, .040), (.66, .054), (.88, .034), (1.04, 0), (.88, -.034), (.84, -.050), (.60, -.038), (.56, -.052), (.30, -.036), (.07, -.034)]), 'night', .016, lambda u, v, d, I: np.where(np.abs(v - .016 * np.sign(np.sin(u * 34)) * (1 - np.abs(np.sin(u * 34)) * 2) * .8) < .006, ID['ggold'], I)); r.add(np.array([(.02, .12), (.09, .04), (.09, -.04), (.02, -.12), (.05, -.03), (.05, .03)]), 'gold', .022, 'smooth', .016, .012); grip(r, m='violet', m2='gold'); gem(r, (.062, 0), .014, 'ggold'); pom(r, m='gold')
@w_('sw_none')
def _(r):
    B_(r, np.array([(.07, .044), (.52, .050), (.60, .030), (.66, .046), (.78, .040), (.74, .010), (.86, -.012), (.70, -.030), (.60, -.046), (.07, -.044)]), 'night', .020, both(crack('gred', 9, .1, .75, 11, .007), edge('blood', .008))); [r.add(p, 'night', .012, 'ridge', None, .004, edge('gred', .006)) for p in (np.array([(.86, .03), (.94, .02), (.90, -.012)]), np.array([(.97, .012), (1.04, -.004), (.98, -.022)]), np.array([(.90, -.03), (.94, -.026), (.92, -.046)]))]
    r.add(bez((.10, .02, 1), (.06, .10), (-.04, .16, 1), (.00, .08), (.02, 0), (.00, -.08), (-.04, -.16, 1), (.06, -.10), (.10, -.02, 1)), 'black', .024, 'smooth', .018, .012, edge('blood', .006)); grip(r, m='black', m2='blood', p=.024); gem(r, (.055, 0), .018, 'gred', 'black'); r.add(bez((-.17, .02, 1), (-.22, .05), (-.28, .0, 1), (-.22, -.05), (-.17, -.02, 1)), 'black', .018, 'ridge', None, .004); r.add(strip(bez((-.02, .0), (-.04, -.05), (.0, -.12), (-.03, -.20)), (.022, .020, .016, .004)), 'red', .006, 'round', None, -.02)
@w_('sw_yin')
def _(r):   # меч Ина: девятый. На белой стали одна красная трещина
    r.add(*jian(1.16, .058, pat=both(edge('gblue', .008), runes('gold', .16, .66, .012, 9), crack('crim', 4, .72, 1.12, 21, .010)))); wing(r, 'gold', 1.15); r.add(np.array([(.03, .055), (.115, 0), (.03, -.055), (-.01, 0)]), 'gblue', .022, 'ridge', None, .034); grip(r, m='white', m2='gold', p=.026); pom(r, -.19, .028, 'gold'); r.add(strip(bez((-.21, .0), (-.30, .05), (-.36, -.03), (-.46, .02)), (.030, .026, .018, .006)), 'crim', .010, 'round', None, -.004)
@w_('hv_cleaver')
def _(r): B_(r, np.array([(.10, .05), (.92, .07), (.96, .05), (.96, -.13), (.90, -.15), (.14, -.12), (.10, -.05)]), 'steel', .018, edge('steel', .02), 'smooth', .03); r.add(circ((.86, .0), .022), 'black', .0, 'flat', None, .03); cross(r, .06, 'bronze', .06); grip(r, -.34, .06, .040, 'wood', 'leather', .05); pom(r, -.36, .028)
@w_('hv_club')
def _(r): B_(r, [(.0, .03, 1), (.4, .055), (.8, .10), (1.14, .11), (1.24, .0), (1.14, -.11), (.8, -.10), (.4, -.055), (0, -.03, 1)], 'wood', .06, None, 'round'); [r.add(strip([(x, -.10 * (.5 + x * .45)), (x, .10 * (.5 + x * .45))], .035), 'bronze', .02, 'round', None, .055) for x in (.62, .84, 1.06)]; [r.add(circ((x, z), .016), 'steel', .02, 'round', None, .075) for x in (.72, .95, 1.15) for z in (-.045, .045)]; grip(r, -.38, .10, .042, 'wrap', 'leather')
@w_('hv_axe')
def _(r): r.add(strip([(-.42, 0), (.98, 0)], .042), 'wood', .02, 'round'); B_(r, [(.70, -.02, 1), (.66, -.18), (.54, -.34, 1), (.82, -.42), (1.10, -.32, 1), (.98, -.16), (.94, -.02, 1)], 'steel', .03, edge('steel', .02), 'smooth', .05, .01); r.add(np.array([(.72, .02), (.76, .13), (.92, .13), (.94, .02)]), 'steel', .03, 'smooth', .03, .01); grip(r, -.36, .06, .046, 'leather', 'red'); pom(r, -.44, .030)
@w_('hv_scythe')
def _(r): r.add(strip(bez((-.50, .03), (0, 0), (.6, .02), (1.02, -.02)), .038), 'wood', .02, 'round'); B_(r, [(.92, .02, 1), (1.06, .0), (1.10, -.20), (.92, -.46), (.58, -.62, 1), (.84, -.40), (.94, -.20), (.90, -.03, 1)], 'steel', .02, edge('jade', .012, False), 'smooth', .04, .01); r.add(strip([(.90, .01), (1.02, .0)], .07), 'jade', .02, 'round', None, .016); grip(r, -.36, .06, .042, 'leather', 'jade')
@w_('hv_tiger')
def _(r): P = [(.10, .06, 1), (.50, .09), (.96, .13), (1.20, .02, 1), (1.10, -.05, 1)] + saw(1.04, .16, 7, -.075, .05) + [(.10, -.05, 1)]; B_(r, bez(*P, n=3), 'steel', .022, both(edge('flame', .012, False), lambda u, v, d, I: np.where((np.sin(u * 40 + v * 30) > .72) & (v > -.02) & (d > .016), ID['ochre'], I)), 'smooth', .035); r.add(bez((.03, .12, 1), (.13, .08), (.13, -.08), (.03, -.12, 1), (.06, 0)), 'ochre', .026, 'smooth', .02, .014); gem(r, (.085, .035), .012, 'gred', 'black'); grip(r, -.36, .06, .042, 'ochre', 'black', .036); pom(r, -.38, .032, 'ochre')
@w_('hv_bell')
def _(r): r.add(strip([(-.44, 0), (.90, 0)], .044), 'red', .02, 'round'); B_(r, [(.60, .20, 1), (.86, .22), (1.0, .26, 1), (1.06, .26, 1), (1.06, -.26, 1), (1.0, -.26, 1), (.86, -.22), (.60, -.20, 1), (.52, -.10), (.52, .10)], 'gold', .10, lambda u, v, d, I: np.where(np.abs(u - .70) < .012, ID['bronze'], np.where((np.abs(u - .84) < .03) & ((v / .10 % 1) < .4), ID['bronze'], I)), 'round', .20, .01); gem(r, (.80, 0), .03, 'ggold', 'bronze', .11); grip(r, -.38, .06, .046, 'leather', 'gold'); pom(r, -.46, .032, 'gold')
@w_('hv_reaper')
def _(r):
    r.add(strip([(-.62, 0), (.98, 0)], .036), 'night', .02, 'round'); B_(r, [(.88, .02, 1), (1.04, .0), (1.10, -.18), (.94, -.44), (.60, -.60, 1), (.86, -.38), (.95, -.18), (.88, -.03, 1)], 'steel', .02, edge('gviol', .014, False), 'smooth', .04, .01); B_(r, [(.80, -.02, 1), (.94, .02), (.98, .16), (.86, .34), (.60, .44, 1), (.80, .28), (.86, .14), (.80, .02, 1)], 'steel', .02, edge('gviol', .012, False), 'smooth', .04, .008); gem(r, (.90, 0), .028, 'gviol', 'black', .02); grip(r, -.36, .08, .042, 'violet', 'black'); r.add(bez((-.62, .02, 1), (-.74, 0, 1), (-.62, -.02, 1), n=4), 'steel', .014, 'ridge')
@w_('hv_dragon')
def _(r):
    P = [(.10, .05, 1), (.46, .10), (.92, .14), (1.26, .20), (1.46, .10, 1), (1.28, .0), (1.0, -.06), (.5, -.06), (.10, -.05, 1)]; B_(r, P, 'bone', .034, both(crack('flame', 6, .2, 1.3, 9, .010), edge('flame', .012, False)), 'smooth', .05); [r.add(bez((x - .05, z, 1), (x + .01, z + .10), (x + .10, z + .13, 1), (x + .06, z + .03), (x + .05, z - .01, 1), n=5), 'bone', .03, 'round', None, .01) for x, z in ((.30, .07), (.52, .10), (.74, .125), (.97, .15))]
    r.add(bez((.0, .14, 1), (.12, .10), (.16, 0), (.12, -.10), (0, -.14, 1), (.05, 0)), 'bone', .034, 'smooth', .024, .014); gem(r, (.10, 0), .024, 'gred', 'gold', .03); grip(r, -.40, .06, .046, 'red', 'gold', .04); r.add(bez((-.40, .03, 1), (-.48, .07), (-.56, .02, 1), (-.48, -.03), (-.40, -.03, 1)), 'bone', .024, 'round', None, .006)
@w_('hv_abyss')
def _(r): B_(r, np.array([(.10, .10), (1.10, .15), (1.34, .06), (1.40, -.05), (1.16, -.15), (.10, -.10)]), 'night', .030, both(edge('gviol', .012), lambda u, v, d, I: np.where((((u / .22) % 1) < .06) & (np.abs(v) < .09), ID['violet'], I)), 'smooth', .035); r.add(circ((.46, 0), (.13, .062)), 'gviol', .02, 'round', None, .03); r.add(circ((.46, 0), (.022, .055)), 'black', 0, 'flat', None, .06); [r.add(circ((x, 0), .016), 'gviol', .01, 'round', None, .035) for x in (.76, .92, 1.08)]; r.add(np.array([(.02, .17), (.12, .12), (.12, -.12), (.02, -.17), (.05, 0)]), 'steel', .03, 'smooth', .02, .02); grip(r, -.40, .06, .046, 'black', 'violet'); gem(r, (-.43, 0), .022, 'gviol', 'steel', .01)
@w_('hv_roll')
def _(r):   # Перекличка: клинки, сплавленные в один, имена вдоль обуха
    B_(r, [(.10, .085, 1), (.52, .15), (1.08, .175), (1.42, .07, 1), (1.27, -.055), (.74, -.115), (.10, -.085, 1)], 'night', .030, both(crack('flame', 9, .15, 1.25, 10, .011), edge('flame', .013, False)), 'smooth', .045); rg = np.random.RandomState(6)
    for i in range(7): x = .17 + i * .165; a = rg.uniform(-.20, .20) + .04; z = rg.uniform(-.03, .06); L = rg.uniform(.30, .46); c, s = math.cos(a), math.sin(a); q = lambda u, v: (x + u * c - v * s, z + u * s + v * c); r.add(np.array([q(0, -.021), q(0, .021), q(L * .84, .017), q(L, 0), q(L * .84, -.017)]), ('steel', 'steel', 'bronze', 'steel')[i % 4], .014, 'ridge', None, .030 + .002 * i); r.add(np.array([q(-.012, -.045), q(-.012, .045), q(.010, .045), q(.010, -.045)]), 'gold', .010, 'smooth', .008, .034 + .002 * i)
    r.add(np.array([(.02, .16), (.12, .12), (.12, -.12), (.02, -.16), (.05, 0)]), 'bronze', .03, 'smooth', .02, .02); gem(r, (.075, 0), .024, 'gred', 'gold', .05); grip(r, -.40, .06, .046, 'black', 'bronze', .04); pom(r, -.42, .030, 'gold')
@w_('sp_ash')
def _(r): shaft(r, m2='bronze', b=(.9,), wr='leather'); B_(r, [(.98, .015, 1), (1.05, .045), (1.28, 0, 1), (1.05, -.045), (.98, -.015, 1)], 'steel', .016, None, 'ridge', None, .006); r.add(strip([(.92, 0), (1.0, 0)], .044), 'wrap', .016, 'round', None, .008)
@w_('sp_fork')
def _(r): shaft(r, m2='steel', b=(.8,), wr='blue'); r.add(strip(bez((1.14, .12), (1.02, .10), (.98, 0), (1.02, -.10), (1.14, -.12)), .030), 'steel', .014, 'round', None, .006); [r.add(np.array([(1.0 if z == 0 else 1.12, z + .015), (1.30 if z == 0 else 1.26, z + .018), (1.38 if z == 0 else 1.32, z), (1.30 if z == 0 else 1.26, z - .018), (1.0 if z == 0 else 1.12, z - .015)]), 'steel', .014, 'ridge', None, .008) for z in (0, .12, -.12)]
@w_('sp_hook')
def _(r): shaft(r, m2='bronze', b=(.85,), wr='ochre'); B_(r, [(.98, .02, 1), (1.14, .03), (1.36, .0, 1), (1.14, -.02), (1.06, -.10), (.94, -.16), (.84, -.10, 1), (.94, -.11), (.99, -.04, 1)], 'bronze', .016, edge('blood', .008), 'smooth', .02, .006)
@w_('sp_guard')
def _(r): shaft(r, m='red', b=(-.5, .5, .58, .66), wr='gold'); B_(r, [(.94, .03, 1), (1.02, .10), (1.10, .05), (1.30, .08), (1.52, .16, 1), (1.46, -.02), (1.26, -.12), (1.06, -.07), (.94, -.03, 1)], 'steel', .024, both(edge('ggold', .012), runes('gold', 1.08, 1.34, .018, 4, .07)), 'smooth', .04, .006); r.add(bez((.86, .04, 1), (.96, .09), (1.02, 0), (.96, -.09), (.86, -.04, 1)), 'gold', .02, 'smooth', .016, .012); plume(r, .86, 'red', 6, .16)
@w_('sp_moon')
def _(r): shaft(r, m='blue', m2='steel', b=(-.4, .6), wr='white'); B_(r, [(1.0, .015, 1), (1.10, .04), (1.36, 0, 1), (1.10, -.04), (1.0, -.015, 1)], 'steel', .016, None, 'ridge', None, .008); [B_(r, [(1.02, s * .03, 1), (1.0, s * .12), (1.12, s * .21, 1), (.98, s * .19), (.90, s * .10), (.93, s * .02, 1)], 'steel', .016, edge('ice', .010, False), 'smooth', .02, .006) for s in (1, -1)]; gem(r, (.97, 0), .020, 'gblue', 'steel'); plume(r, .90, 'white', 5)
@w_('sp_lotus')
def _(r): shaft(r, m='night', m2='gold', b=(-.55, .4, .6), wr='violet'); [r.add(bez((.92, 0, 1), (.98, s * w), (1.10 + e, s * (w + .02), 1), (1.06, s * w * .35), (.98, 0, 1), n=6), 'violet', .016, 'smooth', .02, .010 + j * .003, edge('gviol', .006)) for j, (w, e) in enumerate(((.15, -.02), (.10, .04), (.05, .08))) for s in (1, -1)]; B_(r, [(1.0, .02, 1), (1.12, .05), (1.44, 0, 1), (1.12, -.05), (1.0, -.02, 1)], 'night', .018, edge('gviol', .008), 'ridge', None, .004); gem(r, (.96, 0), .022, 'gviol', 'gold', .026)
@w_('sp_storm')
def _(r): shaft(r, m='bronze', m2='gold', b=(-.6, -.45, .45, .6), wr='blue'); B_(r, np.array([(.98, .03), (1.06, .10), (1.12, .035), (1.22, .085), (1.28, .025), (1.56, 0), (1.28, -.025), (1.22, -.085), (1.12, -.035), (1.06, -.10), (.98, -.03)]), 'steel', .020, lambda u, v, d, I: np.where(np.abs(v - .012 * np.sign(np.sin(u * 50))) < .007, ID['ggold'], I), 'ridge', None, .006); r.add(bez((.90, .05, 1), (1.0, .06), (1.0, -.06), (.90, -.05, 1)), 'gold', .02, 'smooth', .016, .012); plume(r, .90, 'blue', 6)
@w_('sp_dragon')
def _(r):
    shaft(r, m='red', b=(-.6, -.5, .4, .5), wr='gold'); x = np.linspace(1.12, 1.56, 24); o = np.sin((x - 1.12) * 26) * .020; w = .040 * (1 - ((x - 1.12) / .47) ** 2); B_(r, np.vstack([np.column_stack([x, o + w]), [(1.62, 0)], np.column_stack([x, o - w])[::-1]]), 'flame', .018, edge('ggold', .008, False), 'ridge', None, .004); r.add(bez((.86, .03, 1), (.92, .10), (1.02, .12), (1.18, .10, 1), (1.10, .045), (1.20, .03, 1), (1.20, -.03, 1), (1.10, -.05), (1.16, -.09, 1), (1.0, -.09), (.90, -.06), (.86, -.03, 1), n=5), 'gold', .03, 'smooth', .03, .012); gem(r, (1.03, .055), .012, 'gred', 'black', .034); [r.add(strip(bez((.98, s * .09), (.90, s * .16), (.78, s * .17)), (.022, .014, .003)), 'gold', .010, 'round', None, .016) for s in (1, -1)]; plume(r, .86, 'red', 7, .18)
@w_('sp_heaven')
def _(r): shaft(r, m='white', m2='gold', b=(-.55, .3, .42, .54), wr='ice'); [r.add(np.array(P), 'ice', .024, 'ridge', None, z, edge('gblue', .008)) for P, z in (([(1.0, .05), (1.24, .075), (1.66, 0), (1.24, -.075), (1.0, -.05)], .006), ([(.98, .06), (1.10, .17), (1.24, .20), (1.12, .07)], .004), ([(.98, -.06), (1.10, -.17), (1.24, -.20), (1.12, -.07)], .004))]; ring(r, (.98, 0), .10, .022, 'gold', .012); gem(r, (.98, 0), .024, 'gblue', 'gold', .02)
def pair(k, L=.52, **q): pass
@w_('du_knives')
def _(r): B_(r, np.array([(.05, .012), (.40, .014), (.46, -.03), (.40, -.055), (.05, -.05)]), 'steel', .010, edge('steel', .012), 'smooth', .02); r.add(strip([(-.13, -.012), (.05, -.012)], .034), 'wood', .014, 'round', None, .004); [r.add(circ((x, -.012), .006), 'bronze', .005, 'round', None, .02) for x in (-.09, -.03)]
@w_('du_sickle')
def _(r): r.add(strip([(-.16, 0), (.18, 0)], .032), 'wood', .014, 'round'); B_(r, [(.14, .015, 1), (.30, .06), (.46, .02), (.52, -.12), (.42, -.26, 1), (.43, -.12), (.36, -.03), (.24, .0), (.14, -.015, 1)], 'steel', .012, edge('jade', .010, False), 'smooth', .02, .004); grip(r, -.15, .05, .036, 'leather', 'jade')
@w_('du_short')
def _(r): r.add(*jian(.58, .050, tip=.10)); cross(r, .06, 'bronze', .055, .022); grip(r, -.13, .05, .032, 'blue', 'white'); pom(r, -.145, .020)
@w_('du_fang')
def _(r): B_(r, [(.06, .03, 1), (.26, .045), (.44, .02), (.60, -.09, 1), (.42, -.055), (.24, -.025), (.06, -.022, 1)], 'bone', .014, edge('blood', .010, False), 'smooth', .02); r.add(bez((.02, .05, 1), (.09, .04), (.09, -.04), (.02, -.05, 1), (.045, 0)), 'leather', .02, 'smooth', .012, .01); grip(r, -.13, .05, .034, 'leather', 'bone'); pom(r, -.145, .02, 'bone')
@w_('du_fans')
def _(r): [r.add(np.array([(0, 0), (math.cos(a) * .40, math.sin(a) * .40), (math.cos(a + .10) * .44, math.sin(a + .10) * .44), (math.cos(a + .20) * .40, math.sin(a + .20) * .40)]), 'red' if i % 2 else 'black', .012, 'ridge', None, .002 * i, edge('flame', .006, False)) for i, a in enumerate(np.linspace(-.80, .62, 8))]; r.add(circ((0, 0), .026), 'gold', .02, 'round', None, .03)
@w_('du_chak')
def _(r): r.add(circ((.16, 0), .19, 36), 'steel', .014, 'smooth', .02, 0, edge('ice', .008, False), [circ((.16, 0), .13, 30)]); [r.add(np.array([(.16 + math.cos(a) * .17, math.sin(a) * .17), (.16 + math.cos(a + .25) * .27, math.sin(a + .25) * .27), (.16 + math.cos(a + .45) * .18, math.sin(a + .45) * .18)]), 'steel', .012, 'ridge', None, -.002) for a in (-2.2, -.9, .4, 1.7)]; r.add(strip(bez((.0, -.10), (-.03, 0), (.0, .10)), .040), 'red', .016, 'round', None, .008)
@w_('du_needle')
def _(r): B_(r, [(.05, .012, 1), (.46, .010), (.76, 0, 1), (.46, -.010), (.05, -.012, 1)], 'ice', .010, edge('gblue', .004)); [r.add(np.array([(.03, s * .01), (.10, s * .06), (.13, s * .055), (.07, s * .008)]), 'steel', .012, 'ridge', None, .006) for s in (1, -1)]; grip(r, -.13, .05, .026, 'blue', 'steel', .022); gem(r, (-.15, 0), .013, 'gblue', 'steel')
@w_('du_night')
def _(r): B_(r, [(.06, .034, 1), (.26, .040), (.46, .034), (.66, .080, 1), (.60, .0), (.42, -.024), (.24, -.016), (.06, -.024, 1)], 'night', .015, both(edge('gviol', .007), crack('gviol', 3, .1, .55, 4, .004)), 'ridge'); r.add(bez((.02, .075, 1), (.075, .04), (.08, 0), (.07, -.04), (.02, -.06, 1), (.045, 0)), 'steel', .018, 'smooth', .012, .01); grip(r, -.13, .05, .032, 'night', 'violet'); gem(r, (-.15, 0), .014, 'gviol', 'steel')
@w_('du_phoenix')
def _(r): [B_(r, [(.05, z, 1), (.25, z + b * .5 + .02), (L, z + b, 1), (.28, z + b * .35 - .012), (.05, z - .02, 1)], m, .012, edge('ggold', .006, False), 'smooth', .02, zz) for z, b, L, m, zz in ((.02, .16, .56, 'flame', .0), (.0, .05, .72, 'flame', .004), (-.02, -.08, .58, 'red', .002), (-.02, -.18, .42, 'red', .0))]; r.add(bez((.0, .06, 1), (.10, .05), (.12, 0), (.10, -.05), (.0, -.06, 1), (.04, 0)), 'gold', .02, 'smooth', .014, .012); gem(r, (.075, 0), .016, 'gred', 'gold', .02); grip(r, -.14, .05, .034, 'red', 'gold', .024); r.add(strip(bez((-.14, 0), (-.20, .03), (-.28, .0)), (.02, .03, .003)), 'flame', .01, 'round', None, .004)
@w_('du_mirror')
def _(r): B_(r, [(.06, .036, 1), (.40, .044), (.62, .0, 1), (.40, -.044), (.06, -.036, 1)], 'steel', .016, lambda u, v, d, I: np.where((v < -.002), ID['night'], np.where(d < .007, ID['gblue'], I))); r.add(circ((.05, 0), .058), 'steel', .018, 'round', None, .012, lambda u, v, d, I: np.where(v < 0, ID['night'], I)); r.add(circ((.05, .022), .010), 'black', 0, 'flat', None, .035); r.add(circ((.05, -.022), .010), 'white', 0, 'flat', None, .035); grip(r, -.14, .02, .032, 'white', 'black', .034); pom(r, -.155, .022, 'steel')
W['du_night'], W['sw_night'] = W['du_night'], W['sw_night']
ORDER = dict(sw='iron reed rust crane river ash snake thunder dawn none yin', hv='cleaver club axe scythe tiger moon bell reaper dragon abyss roll', sp='ash fork hook ember guard moon lotus storm dragon heaven', du='knives sickle short fang fans chak needle night phoenix mirror'); KEYS = [f'{c}_{n}' for c, l in ORDER.items() for n in l.split()]
def big(k, w=230, h=96, ppm=150, ang=.0, org=None, gl=True):
    r = Rel(); W[k](r); P = np.vstack([q[0] for q in r.L]); lo, hi = P.min(0), P.max(0); c = (lo + hi) / 2; ca, sa = math.cos(ang), math.sin(ang); C = P - c; e = np.column_stack([C[:, 0] * ca - C[:, 1] * sa, C[:, 0] * sa + C[:, 1] * ca]); m = np.abs(e).max(0); p = min(ppm, (w / 2 - 7) / m[0], (h / 2 - 7) / m[1]); o = (w / 2 - (c[0] * ca - c[1] * sa) * p, h / 2 + (c[0] * sa + c[1] * ca) * p); im = r.draw(w, h, p, o, ang, 6)
    if gl:
        g = [i for i in GLOWS if (r.oi == i).any()]
        for i in g: im = glow(im, RAMP[IDS[i]][3], 7, .55, [i], r.oi)
    return im

def rel(k, tas=False):
    r = Rel(); W[k](r)
    if not tas: r.L = [q for q in r.L if q[5] > -.013]
    return r
def rot(k, n=48, ppm=48, gap=2):
    """кадры вращения для боя: n углов против часовой, якорь — хват"""
    r = rel(k); P = np.vstack([q[0] for q in r.L]); R0 = int(np.hypot(P[:, 0], P[:, 1]).max() * ppm) + 5; o = []
    for i in range(n): im = r.draw(R0 * 2, R0 * 2, ppm, (R0, R0), i * 2 * np.pi / n, 4); im[R0 - gap:R0 + gap + 1, R0 - gap:R0 + gap + 1] = 0; o.append(im)
    return o, (R0, R0)
def icon(k, s=44):
    im = big(k, s, s, 200, math.radians(45), gl=False); return im
def export(keys=None):
    from pack import atlas
    for k in (keys or KEYS):
        f, an = rot(k); atlas('w_' + k, dict(r=dict(f=f)), an, 512)

def pics():
    from pack import atlas
    B = {}; I = {}
    for k in KEYS: B[k] = dict(f=[big(k, 320, 172, 250, math.radians(27))], anchor=(0, 0)); I[k] = dict(f=[big(k, 46, 46, 120, math.radians(45), gl=False)], anchor=(0, 0))
    atlas('wbig', B, (0, 0), 1024); atlas('wico', I, (0, 0), 512); return [v['f'][0] for v in B.values()]
