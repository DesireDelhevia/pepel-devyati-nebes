# Талисманы: кольца, амулеты, печати. Крупная картинка для сумки и малая для мира
from rel import *; from pack import *
import sys
TAU = 2 * math.pi; S_ = math.sin; C_ = math.cos
def ring(c, r, w, n=40, sy=1.): t = np.linspace(0, TAU, n); o = np.column_stack([c[0] + np.cos(t) * r, c[1] + np.sin(t) * r * sy]); i = np.column_stack([c[0] + np.cos(t) * (r - w), c[1] + np.sin(t) * (r - w) * sy]); return o, i
def hoop(r, c, R, w, m, z=.0, h=.08, sy=.86): o, i = ring(c, R, w, sy=sy); r.add(o, m, h, 'round', None, z, None, [i])
def gem(r, c, a, b, m, z=.2): r.add(np.array([(c[0], c[1] + b), (c[0] + a, c[1] + b * .25), (c[0] + a * .7, c[1] - b * .7), (c[0], c[1] - b), (c[0] - a * .7, c[1] - b * .7), (c[0] - a, c[1] + b * .25)]), m, .10, 'ridge', None, z)
def cord(r, m='crim', top=.98, y=.30, x=.0, w=.045): r.add(strip(bez((x - .02, y), (x - .34, .62), (x - .20, top), n=12), w), m, .03, 'round', None, .0); r.add(strip(bez((x + .02, y), (x + .34, .62), (x + .20, top), n=12), w), m, .03, 'round', None, .0)
def tassel(r, x, y, l, m='crim'): r.add(circ((x, y), .055, 12), 'goldb', .05, 'round', None, .12); [r.add(strip(bez((x, y - .04), (x + d * .4, y - l * .5), (x + d, y - l), n=6), (.05, .045, .015)), m, .03, 'ridge', None, .05 + .01 * i) for i, d in enumerate((-.09, .09, -.03, .03))]
K = {}
def Q(n):
    def d(f): K[n] = f; return f
    return d
# ── кольца ──
@Q('nail')
def _(r):
    hoop(r, (0, -.12), .52, .15, 'steelr'); r.add(np.array([(-.24, .40), (.24, .40), (.17, .56), (-.17, .56)]), 'steel', .08, 'ridge', None, .14); r.add(np.array([(-.10, .56), (.10, .56), (.05, .80), (-.05, .80)]), 'steelr', .06, 'ridge', None, .12); r.add(np.array([(.36, -.42), (.66, -.60), (.42, -.28)]), 'steel', .06, 'ridge', None, .1)
@Q('bone')
def _(r):
    hoop(r, (0, -.14), .52, .19, 'bone'); [r.add(strip([(C_(a) * .44, -.14 + S_(a) * .38), (C_(a) * .54, -.14 + S_(a) * .46)], .025), 'bark', .02, 'flat', None, .1) for a in np.linspace(.3, 6., 13)]; r.add(bez((-.22, .30), (-.24, .56), (0, .70), (.24, .56), (.22, .30), (.10, .22), (-.10, .22), (-.22, .30), n=7), 'bone', .14, 'round', None, .16); [r.add(circ((x, .48), (.062, .075), 10), 'ink', .02, 'flat', None, .34) for x in (-.09, .09)]; [r.add(circ((x, .48), .022, 8), 'gred', .02, 'flat', None, .38) for x in (-.09, .09)]; r.add(np.array([(-.02, .38), (.02, .38), (0, .43)]), 'ink', .01, 'flat', None, .34); [r.add(strip([(x, .24), (x, .33)], .018), 'ink', .01, 'flat', None, .34) for x in (-.07, -.02, .03, .08)]
@Q('jadr')
def _(r):
    def pat(u, v, d, I): a = np.arctan2(v + .1, u); I[(np.abs(((a * 3 + np.hypot(u, v + .1) * 9) % 1) - .5) < .07)] = ID['jade']; return I
    o, i = ring((0, -.10), .58, .26, sy=.92); r.add(o, 'jadec', .13, 'round', None, .0, pat, [i]); [r.add(strip([(C_(a) * .30, -.10 + S_(a) * .27), (C_(a) * .60, -.10 + S_(a) * .55)], .06), 'goldb', .05, 'round', None, .14) for a in (.9, 2.24, 4.71)]; r.add(circ((0, .50), .10, 14), 'goldb', .08, 'round', None, .16); r.add(circ((0, .50), .05, 10), 'gred', .05, 'round', None, .25)
@Q('snake')
def _(r):
    P = [(C_(a) * .46, -.10 + S_(a) * .42) for a in np.linspace(1.9, 1.9 + TAU * .92, 26)]
    def sc_(u, v, d, I): I[(np.abs(((u * 13 + v * 5) % 1) - .5) < .10) & (d > .02)] = ID['dscale'] if 'dscale' in ID else ID['bronze']; return I
    r.add(strip(P, (.05, .13, .16, .17, .17, .16)), 'gold', .11, 'round', None, .0, sc_); P2 = [(C_(a) * .38, -.06 + S_(a) * .36) for a in np.linspace(1.1, 1.1 - TAU * .9, 24)]; r.add(strip(P2, (.04, .10, .12, .12)), 'jadec', .10, 'round', None, .06); 
    for x, y, f, m, e in ((-.02, .40, 1, 'gold', 'gred'), (.14, .24, -1, 'jadec', 'ggold')): r.add(np.array([(x - .12 * f, y - .08), (x - .10 * f, y + .10), (x + .10 * f, y + .15), (x + .30 * f, y + .04), (x + .26 * f, y - .06), (x + .05 * f, y - .10)]), m, .10, 'ridge', None, .16); r.add(circ((x + .10 * f, y + .055), .030, 8), e, .02, 'flat', None, .30)
@Q('eyer')
def _(r):
    hoop(r, (0, -.18), .50, .15, 'bronze'); [r.add(strip(bez((.40 * s, .02), (.42 * s, .30), (.22 * s, .46), n=7), (.12, .10, .05)), 'bronze', .08, 'round', None, .10) for s in (-1, 1)]; r.add(bez((-.40, .40, 1), (-.16, .66), (.16, .66), (.40, .40, 1), (.16, .16), (-.16, .16), (-.40, .40), n=8), 'goldb', .08, 'round', .06, .14); r.add(bez((-.31, .40, 1), (-.13, .58), (.13, .58), (.31, .40, 1), (.13, .23), (-.13, .23), (-.31, .40), n=8), 'milk', .10, 'round', None, .22); r.add(circ((0, .405), .135, 20), 'gviol', .08, 'round', None, .30); r.add(np.array([(0, .53), (.035, .405), (0, .28), (-.035, .405)]), 'ink', .02, 'flat', None, .42); r.add(circ((-.05, .455), .026, 8), 'milk', .01, 'flat', None, .45)
# ── амулеты ──
@Q('tusk')
def _(r):
    cord(r, 'bark', y=.34); r.add(np.array([(-.20, .22), (.20, .22), (.17, .42), (-.17, .42)]), 'bronze', .10, 'round', None, .14); r.add(strip([(-.19, .32), (.19, .32)], .04), 'goldb', .04, 'round', None, .24); r.add(strip(bez((.0, .24), (.02, -.14), (-.10, -.52), (-.34, -.80), n=12), (.32, .30, .20, .02)), 'bone', .14, 'round', None, .06, lambda u, v, d, I: np.where((np.abs(((v * 7 + u * 2) % 1) - .5) < .05) & (d > .02), ID['bark'], I)); r.add(circ((.24, .16), .05, 10), 'gred', .05, 'round', None, .18); r.add(strip([(.22, .30), (.24, .18)], .025), 'bark', .02, 'round', None, .16)
@Q('coin')
def _(r):
    cord(r, 'crim', y=.40); o, i = ring((0, -.10), .50, .33, sy=1.); q = np.array([(-.13, -.23), (.13, -.23), (.13, .03), (-.13, .03)]); r.add(o, 'gold', .08, 'round', .07, .08, None, [q]); o2, i2 = ring((0, -.10), .42, .03); r.add(o2, 'bronze', .03, 'flat', None, .16, None, [i2])
    for a in (.785, 2.356, 3.927, 5.498): x, y = C_(a) * .30, -.10 + S_(a) * .30; [r.add(strip([(x + dx - .05, y + dy), (x + dx + .05, y + dy)], .022), 'bronze', .02, 'flat', None, .175) for dx, dy in ((0, .04), (0, -.04), (0, 0))]; r.add(strip([(x, y - .07), (x, y + .07)], .022), 'bronze', .02, 'flat', None, .175)
    tassel(r, 0, -.64, .30)
@Q('tear')
def _(r):
    cord(r, 'silver', y=.44, w=.035); r.add(bez((0, .50, 1), (.10, .20), (.36, -.10), (.34, -.44), (0, -.66), (-.34, -.44), (-.36, -.10), (-.10, .20), (0, .50, 1), n=9), 'silver', .08, 'round', .07, .06); r.add(bez((0, .34, 1), (.07, .12), (.25, -.12), (.24, -.40), (0, -.55), (-.24, -.40), (-.25, -.12), (-.07, .12), (0, .34, 1), n=9), 'gred', .18, 'round', None, .14); r.add(bez((-.10, -.10), (-.17, -.24), (-.12, -.36), n=5), 'milk', .01, 'flat', None, .34); r.add(circ((0, .52), .06, 12), 'silver', .06, 'round', None, .16)
@Q('mask')
def _(r):
    cord(r, 'violet', y=.36); r.add(bez((-.34, .30, 1), (0, .40), (.34, .30, 1), (.38, -.06), (.22, -.44), (0, -.62), (-.22, -.44), (-.38, -.06), (-.34, .30), n=8), 'milk', .16, 'round', None, .08); [r.add(bez((x - .10 * s, .02, 1), (x, .10), (x + .11 * s, .04, 1), (x, -.03), n=6), 'ink', .02, 'flat', None, .28) for x, s in ((-.16, 1), (.16, -1))]; [r.add(circ((x, .035), .024, 8), 'gviol', .01, 'flat', None, .32) for x in (-.16, .16)]; r.add(bez((-.14, -.28, 1), (0, -.23), (.14, -.28, 1), (0, -.37), n=6), 'crim', .02, 'flat', None, .28); r.add(strip([(0, .30), (0, .18)], .05), 'crim', .02, 'flat', None, .28); [r.add(strip([(x, -.02), (x * .96, -.30)], .025), 'crim', .01, 'flat', None, .27) for x in (-.26, .26)]; [r.add(strip(bez((x, .28), (x * 1.5, .44), (x * 1.55, .62), n=6), (.10, .07, .01)), 'goldb', .06, 'round', None, .10) for x in (-.24, .24)]
@Q('bell')
def _(r):
    cord(r, 'crim', y=.46); r.add(circ((0, .44), .08, 14), 'bronze', .07, 'round', None, .16); r.add(bez((-.10, .38, 1), (.10, .38, 1), (.24, .24), (.30, -.10), (.42, -.40, 1), (.0, -.46), (-.42, -.40, 1), (-.30, -.10), (-.24, .24), (-.10, .38), n=8), 'gold', .20, 'round', None, .06); [r.add(strip(bez((-w, z), (0, z - .05), (w, z), n=8), .05), 'bronze', .04, 'round', None, .26) for w, z in ((.25, .16), (.40, -.32))]; r.add(circ((0, -.52), .10, 14), 'steel', .08, 'round', None, .02); [r.add(np.array([(x - .04, -.02), (x + .04, -.02), (x + .04, .06), (x - .04, .06)]), 'jadec', .03, 'round', None, .28) for x in (-.14, 0, .14)]
# ── печати ──
def block(r, m, m2, top): r.add(np.array([(-.40, -.62), (.40, -.62), (.40, -.10), (-.40, -.10)]), m, .12, 'round', .07, .04); r.add(np.array([(-.40, -.76), (.40, -.76), (.40, -.60), (-.40, -.60)]), 'crim', .08, 'round', None, .10); r.add(np.array([(-.34, -.14), (.34, -.14), (.24, .04), (-.24, .04)]), m, .08, 'ridge', None, .10); [r.add(strip(P_, .035), m2, .02, 'flat', None, .20) for P_ in top]
G1 = ([(-.24, -.22), (.24, -.22)], [(0, -.20), (0, -.54)], [(-.24, -.38), (.24, -.38)], [(-.26, -.54), (.26, -.54)]); G2 = ([(-.22, -.24), (-.22, -.54)], [(.22, -.24), (.22, -.54)], [(-.22, -.39), (.22, -.39)], [(0, -.22), (0, -.56)]); G3 = ([(-.24, -.24), (.24, -.24)], [(-.24, -.24), (-.10, -.54)], [(.24, -.24), (.10, -.54)], [(-.10, -.40), (.10, -.40)])
@Q('guard')
def _(r): block(r, 'steel', 'ink', G1); r.add(strip([(0, .0), (0, .84)], (.15, .13)), 'steel', .08, 'ridge', None, .12); r.add(np.array([(-.26, .10), (.26, .10), (.22, .20), (-.22, .20)]), 'goldb', .08, 'round', None, .18); r.add(strip([(-.08, .50), (.30, .44), (.20, .24)], (.09, .11, .06)), 'crim', .05, 'round', None, .22)
@Q('foxs')
def _(r):
    block(r, 'jadec', 'ink', G3); r.add(bez((-.26, .0), (-.24, .34), (-.02, .42), (.16, .30), (.22, .0), n=8), 'foxo', .14, 'round', None, .12); r.add(bez((-.02, .40), (.02, .62), (.18, .66), (.36, .50), (.20, .42), (.10, .34), n=7), 'foxo', .12, 'round', None, .18); [r.add(np.array([(x, .60), (x + .11, .60), (x + .03, .78)]), 'foxo', .05, 'ridge', None, .20) for x in (.02, .13)]; r.add(circ((.17, .55), .024, 8), 'gblue', .02, 'flat', None, .36); [r.add(strip(bez((-.20, .06), (-.42 - i * .03, .18 + i * .14), (-.36 + i * .06, .46 + i * .14), n=7), (.10, .12, .02)), 'foxo' if i % 2 else 'milk', .07, 'round', None, .08 - i * .02) for i in range(3)]
@Q('gates')
def _(r): block(r, 'bronze', 'goldb', G2); [r.add(np.array([(x - .06, .0), (x + .06, .0), (x + .05, .56), (x - .05, .56)]), 'crim', .07, 'round', None, .14) for x in (-.24, .24)]; r.add(bez((-.46, .60, 1), (0, .54), (.46, .60, 1), (.38, .72), (0, .66), (-.38, .72), n=8), 'dusk', .08, 'round', None, .18); r.add(strip([(-.34, .46), (.34, .46)], .07), 'goldb', .05, 'round', None, .20); r.add(circ((0, .28), .09, 14), 'gred', .07, 'round', None, .14)
@Q('drags')
def _(r):
    import dragon; block(r, 'goldb', 'crim', G3); q = Rel(); dragon.head(q, dragon.PAL['lord'], .30); r.L += [((p * [.62, .62]) + [-.10, .28], m, h * .6, pr, (b * .6 if b else b), .14 + z * .6, None, hole) for p, m, h, pr, b, z, pat, hole in q.L[:-1]]
@Q('voids')
def _(r):
    block(r, 'void', 'gviol', G2); r.add(circ((0, .36), .34, 30), 'void', .20, 'round', None, .10); r.add(circ((0, .36), .18, 24), 'ink', .02, 'flat', None, .32); o, i = ring((0, .36), .24, .05); r.add(o, 'gviol', .04, 'round', None, .32, None, [i]); [r.add(np.array([(C_(a) * .40 - S_(a) * .05, .36 + S_(a) * .40 + C_(a) * .05), (C_(a) * .62, .36 + S_(a) * .62), (C_(a) * .40 + S_(a) * .05, .36 + S_(a) * .40 - C_(a) * .05)]), 'gviol', .05, 'ridge', None, .08) for a in np.linspace(.3, 2.84, 6)]
import dragon   # цвета чешуи
def pic(k, s, ppm, dy=0.): r = Rel(); K[k](r); return r.draw(s, s, ppm, (s / 2, s / 2 + dy * ppm), 0, 4)
def build():
    A = {k: dict(f=[pic(k, 84, 42, .02)], anchor=(0, 0)) for k in K}; A.update({'s_' + k: dict(f=[pic(k, 26, 11.5, .02)], anchor=(13, 20)) for k in K}); atlas('charm', A, (0, 0), 512); return A
if __name__ == '__main__':
    A = build(); L = [A[k]['f'][0] for k in K]; n = len(L); c = 5; R = np.zeros(((n + c - 1) // c * 84, c * 84 + 150, 3), np.uint8); R[:] = (26, 18, 34)
    for i, im in enumerate(L): y, x = divmod(i, c); a = im[..., 3] > 0; R[y * 84:y * 84 + 84, x * 84:x * 84 + 84][a] = im[..., :3][a]
    for i, k in enumerate(K): y, x = divmod(i, c); im = A['s_' + k]['f'][0]; a = im[..., 3] > 0; R[y * 40 + 10:y * 40 + 36, 424 + x * 29:424 + x * 29 + 26][a] = im[..., :3][a]
    cv2.imwrite('/tmp/charm.png', cv2.resize(R[..., ::-1], None, fx=3, fy=3, interpolation=cv2.INTER_NEAREST))
