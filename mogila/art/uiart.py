# Значки интерфейса
from props import *
U = {}
def I_(name, s=34, ppm=30, **kw):
    def d(f): U[name] = (f, s, ppm, kw); return f
    return d
T1 = lambda P, a, o=(0, 0), k=1.: np.column_stack([o[0] + (np.asarray(P)[:, 0] * math.cos(a) - np.asarray(P)[:, 1] * math.sin(a)) * k, o[1] + (np.asarray(P)[:, 0] * math.sin(a) + np.asarray(P)[:, 1] * math.cos(a)) * k])
def sword(r, a, o=(0, 0), k=1., m='steel', g='gold', h='red'):
    r.add(T1([(-.02, .07), (.52, .065), (.68, 0), (.52, -.065), (-.02, -.07)], a, o, k), m, .05, 'ridge', None, .0); r.add(T1([(-.06, .19), (.02, .15), (.02, -.15), (-.06, -.19)], a, o, k), g, .05, 'smooth', .03, .05); r.add(T1([(-.32, .045), (-.05, .045), (-.05, -.045), (-.32, -.045)], a, o, k), h, .04, 'round', None, .03); r.add(circ(T1([(-.36, 0)], a, o, k)[0], .065 * k), g, .04, 'round', None, .05)
@I_('atk', 46, 34)
def _(r): sword(r, .80, (-.10, -.08), 1.05)
@I_('jump')
def _(r): r.add(np.array([(0, .46), (.34, .08), (.14, .08), (.14, -.12), (-.14, -.12), (-.14, .08), (-.34, .08)]), 'ice', .06, 'smooth', .06); r.add(strip(bez((-.34, -.26), (0, -.18), (.34, -.26)), (.03, .09, .03)), 'wrap', .04, 'round'); r.add(strip(bez((-.24, -.42), (0, -.36), (.24, -.42)), (.02, .07, .02)), 'wrap', .04, 'round')
@I_('dash')
def _(r): [r.add(np.array([(x - .16, .30), (x + .16, 0), (x - .16, -.30), (x - .04, 0)]), 'wrap' if x < .2 else 'white', .05, 'smooth', .06) for x in (-.22, .06, .34)]
@I_('demon', 46, 34)
def _(r):
    r.add(bez((-.34, .10, 1), (-.30, -.24), (0, -.50, 1), (.30, -.24), (.34, .10, 1), (.18, .24), (0, .18), (-.18, .24), n=6), 'red', .14, 'smooth', .20); [r.add(bez((s * .16, .20, 1), (s * .30, .40), (s * .24, .62, 1), (s * .44, .38), (s * .36, .10, 1), n=6), 'bone', .06, 'round', None, .02) for s in (1, -1)]; [r.add(np.array([(s * .07, -.02), (s * .26, .09), (s * .22, -.06), (s * .10, -.09)]), 'ggold', .02, 'flat', None, .16) for s in (1, -1)]; r.add(np.array([(-.17, -.20), (.17, -.20), (.10, -.30), (-.10, -.30)]), 'black', 0, 'flat', None, .16); [r.add(np.array([(x - .03, -.20), (x + .03, -.20), (x, -.29)]), 'bone', .01, 'flat', None, .17) for x in (-.12, -.04, .04, .12)]
@I_('swap')
def _(r): sword(r, .8, (-.12, -.06), .80); sword(r, math.pi - .8, (.12, -.06), .80, 'night', 'steel', 'violet')
@I_('gourd')
def _(r): r.add(circ((0, -.18), .27), 'ochre', .14, 'round', None, 0); r.add(circ((.01, .15), .17), 'ochre', .10, 'round', None, .02); r.add(rect(-.05, .28, .07, .42), 'wood', .04, 'round', None, .02); r.add(strip(bez((-.17, .02), (0, -.02), (.18, .02)), .07), 'red', .04, 'round', None, .14); r.add(strip(bez((.14, .0), (.30, -.10), (.26, -.32)), .04), 'red', .03, 'round', None, .12)
@I_('use')
def _(r): r.add(bez((-.20, -.40, 1), (-.26, -.02), (-.30, .16), (-.22, .20), (-.14, .02), (-.13, .36), (-.05, .38), (-.02, .06), (.02, .42), (.10, .42), (.12, .06), (.18, .34), (.26, .31), (.24, -.06), (.18, -.40, 1), n=4), 'skin', .06, 'smooth', .06)
@I_('bag')
def _(r): r.add(bez((-.22, .22, 1), (-.38, -.08), (-.28, -.40), (0, -.44), (.28, -.40), (.38, -.08), (.22, .22, 1), n=6), 'leather', .14, 'smooth', .18); r.add(bez((-.22, .22, 1), (-.28, .42), (-.08, .34), (.06, .44), (.26, .38), (.22, .22, 1), n=5), 'leather', .06, 'smooth', .08, .02); r.add(strip([(-.24, .22), (.24, .22)], .08), 'gold', .04, 'round', None, .08); r.add(circ((0, -.10), .10), 'gold', .04, 'round', None, .13)
@I_('map')
def _(r): r.add(np.array([(-.42, .30), (-.14, .38), (.14, .30), (.42, .38), (.42, -.30), (.14, -.38), (-.14, -.30), (-.42, -.38)]), 'paper', .04, 'smooth', .05, 0, lambda u, v, d, I: np.where((np.abs(u - .14) < .02) | (np.abs(u + .14) < .02), ID['ochre'], np.where(np.abs(v - .12 * np.sin(u * 9)) < .03, ID['red'], I))); r.add(circ((.22, .10), .07), 'red', .03, 'round', None, .05)
@I_('close', 30, 30)
def _(r): [r.add(strip([(-.28 * s, -.28), (.28 * s, .28)], .12), 'red', .05, 'round') for s in (1, -1)]
@I_('tear', 24, 30)
def _(r): r.add(bez((0, .34, 1), (.17, .02), (.14, -.22), (0, -.32), (-.14, -.22), (-.17, .02), n=6), 'gred', .10, 'round', None, 0, lambda u, v, d, I: np.where((np.hypot(u + .05, v + .02) < .045), ID['white'], I))
@I_('silver', 24, 30)
def _(r): r.add(circ((0, 0), .27), 'steel', .05, 'smooth', .05, 0, None, [rect(-.08, -.08, .08, .08)])
@I_('ore', 24, 30)
def _(r): r.add(np.array([(-.28, -.18), (-.20, .14), (.02, .28), (.24, .12), (.28, -.14), (.06, -.26)]), 'bronze', .12, 'smooth', .14); r.add(np.array([(-.06, -.06), (.02, .12), (.12, -.02)]), 'gold', .04, 'ridge', None, .10)
@I_('years', 24, 30)
def _(r): r.add(bez((0, .34, 1), (.10, .10), (.22, -.02), (.18, -.24), (0, -.32), (-.18, -.24), (-.22, -.02), (-.06, .06), n=6), 'ggold', .08, 'smooth', .10); r.add(bez((0, .08, 1), (.08, -.10), (0, -.24), (-.08, -.10), n=5), 'flame', .03, 'flat', None, .10)
@I_('book')
def _(r): r.add(rect(-.30, -.36, .30, .36), 'blue', .06, 'smooth', .05); r.add(rect(.24, -.32, .31, .32), 'paper', .02, 'flat', None, .02); r.add(rect(-.14, -.22, .08, .26), 'paper', .01, 'flat', None, .07, lambda u, v, d, I: np.where((np.abs(u + .03) < .05) & ((v / .10 % 1) > .35), ID['black'], I)); [r.add(rect(-.31, z - .02, -.22, z + .02), 'wrap', .02, 'flat', None, .08) for z in (-.26, -.09, .09, .26)]
@I_('elix')
def _(r): r.add(bez((-.09, .20, 1), (-.28, -.08), (-.20, -.36), (0, -.40), (.20, -.36), (.28, -.08), (.09, .20, 1), n=6), 'jade', .14, 'round', None, 0); r.add(rect(-.10, .16, .10, .28), 'gold', .04, 'round', None, .04); r.add(circ((0, .34), .09), 'red', .05, 'round', None, .05)
@I_('star', 16, 30)
def _(r): a = np.linspace(math.pi / 2, math.pi * 2.5, 11)[:10]; q = np.where(np.arange(10) % 2 == 0, .23, .10); r.add(np.column_stack([np.cos(a) * q, np.sin(a) * q]), 'ggold', .04, 'smooth', .05)
@I_('star0', 16, 30)
def _(r): a = np.linspace(math.pi / 2, math.pi * 2.5, 11)[:10]; q = np.where(np.arange(10) % 2 == 0, .23, .10); r.add(np.column_stack([np.cos(a) * q, np.sin(a) * q]), 'cinder', .03, 'smooth', .05)
@I_('lock', 26, 30)
def _(r): r.add(circ((0, .10), .17), 'steel', .04, 'round', None, 0, None, [circ((0, .10), .10)]); r.add(rect(-.24, -.30, .24, .08), 'bronze', .06, 'smooth', .05, .02); r.add(circ((0, -.10), .05), 'black', 0, 'flat', None, .10)
@I_('forge')
def _(r): r.add(np.array([(-.36, .06), (.40, .06), (.30, -.06), (.10, -.10), (.10, -.24), (.22, -.36), (-.22, -.36), (-.10, -.24), (-.10, -.10), (-.24, -.06)]), 'steel', .08, 'smooth', .06); r.add(strip([(-.10, .16), (.26, .40)], .06), 'wood', .03, 'round', None, .02); r.add(T1(rect(-.12, -.09, .12, .09), .58, (.20, .36)), 'bronze', .05, 'smooth', .04, .04)
@I_('call')
def _(r): r.add(np.array([(-.22, -.36), (.24, -.36), (.26, .10), (.14, .38), (-.10, .42), (-.26, .16)]), 'night', .10, 'smooth', .14, 0, lambda u, v, d, I: np.where((np.abs(u) < .10) & (np.abs(v - .02) < .24) & (((v + .22) / .13 % 1) > .3) & (((u + .1) / .07 % 1) > .3), ID['gred'], I))
@I_('gear')
def _(r): a = np.linspace(0, 2 * np.pi, 33)[:32]; q = np.where((np.arange(32) // 2) % 2 == 0, .36, .27); r.add(np.column_stack([np.cos(a) * q, np.sin(a) * q]), 'steel', .06, 'smooth', .06, 0, None, [circ((0, 0), .12)])
@I_('quest')
def _(r): r.add(rect(-.24, -.30, .24, .30), 'paper', .03, 'smooth', .04, 0, lambda u, v, d, I: np.where((np.abs(u) < .16) & ((v / .12 % 1) < .28), ID['cinder'], I)); [r.add(strip([(-.32, z), (.32, z)], .11), 'red', .06, 'round', None, .03) for z in (.32, -.32)]
@I_('wear')
def _(r):
    r.add(np.array([(-.14, .36), (.14, .36), (.46, .14), (.36, -.10), (.20, .02), (.26, -.42), (-.26, -.42), (-.20, .02), (-.36, -.10), (-.46, .14)]), 'crim', .08, 'smooth', .08); r.add(np.array([(-.12, .37), (.12, .37), (.02, .04), (-.02, .04)]), 'milk', .02, 'flat', None, .08); r.add(strip([(-.13, .36), (.03, .02), (.0, -.40)], .05), 'goldb', .03, 'round', None, .09); r.add(strip([(.13, .36), (-.02, .06)], .05), 'goldb', .03, 'round', None, .09); r.add(rect(-.23, -.04, .23, .04), 'goldb', .03, 'round', None, .10); r.add(rect(-.27, -.42, .27, -.35), 'goldb', .02, 'round', None, .08)
@I_('silk', 24, 30)
def _(r):
    r.add(np.array([(-.30, .16), (.20, .16), (.30, .06), (.30, -.24), (-.16, -.24), (-.30, -.12)]), 'violet', .08, 'smooth', .08); r.add(circ((.17, .05), (.15, .17)), 'milk', .04, 'smooth', .05, .05); r.add(circ((.17, .05), (.05, .06)), 'wood', .02, 'flat', None, .10); r.add(strip([(-.28, .03), (.0, .03)], .05), 'goldb', .02, 'round', None, .10); r.add(np.array([(-.16, -.24), (-.30, -.12), (-.34, -.34), (-.20, -.32)]), 'violet', .03, 'smooth', .04, .01)
@I_('pet')
def _(r):
    r.add(strip(bez((-.40, -.30), (-.16, -.40), (.06, -.20), (-.10, .02), (.02, .20), (.22, .16), n=8), (.06, .16, .19, .17, .14)), 'jadec', .10, 'round'); r.add(bez((.08, .06, 1), (.10, .30), (.30, .30), (.46, .10), (.44, .02, 1), (.24, .02), n=6), 'jadec', .10, 'smooth', .10, .04); r.add(circ((.27, .19), .035), 'gred', .01, 'flat', None, .16); [r.add(strip(bez((.16, .28), (.10 - x, .40), (-.02 - x, .46)), (.05, .015)), 'goldb', .03, 'round', None, .08) for x in (0, .10)]; r.add(strip(bez((.40, .06), (.48, -.06), (.40, -.18)), (.03, .01)), 'goldb', .02, 'round', None, .08)
@I_('foxf', 24, 30)
def _(r): r.add(bez((0, .38, 1), (.08, .14), (.22, 0), (.18, -.24), (0, -.34), (-.18, -.24), (-.22, -.02), (-.08, .10), n=6), 'gblue', .10, 'smooth', .10); r.add(bez((0, .06, 1), (.09, -.10), (0, -.26), (-.09, -.10), n=5), 'milk', .03, 'flat', None, .10)
@I_('hand')
def _(r): r.add(np.array([(-.10, -.40), (.10, -.40), (.10, .02), (-.10, .02)]), 'crim', .05, 'round'); r.add(bez((-.10, .0, 1), (-.16, .16), (-.04, .40), (.02, .16), (.10, .34), (.14, .06), (.10, .0, 1), n=5), 'skin', .06, 'smooth', .05, .03)
def E(n, f): U['ar_' + n] = (f, 40, 32, {})
E('wave', lambda r: r.add(np.vstack([circ((-.16, 0), .50, 24, -1.15, 1.15), circ((-.34, 0), .50, 24, 1.0, -1.0)]), 'gblue', .08, 'smooth', .10)); E('rush', lambda r: (sword(r, 0, (.02, 0), .85), [r.add(strip([(-.50, z), (-.50 + l, z)], (.01, .05)), 'gred', .02, 'round') for z, l in ((.24, .5), (.12, .3), (-.12, .3), (-.24, .5))]))
E('pillars', lambda r: [r.add(np.array([(x - .09, -.42), (x - .07, h - .12), (x, h), (x + .07, h - .12), (x + .09, -.42)]), 'flame', .06, 'ridge') for x, h in ((-.32, -.02), (-.10, .20), (.13, .44))]); E('storm', lambda r: [r.add(np.vstack([circ((0, 0), .44, 14, a, a + 1.5), circ((.02, .02), .30, 14, a + 1.5, a + .3)]), 'gviol', .06, 'smooth', .08) for a in (0, 2.1, 4.2)])
E('rain', lambda r: [sword(r, -math.pi / 2, o, k) for o, k in (((-.26, .12), .55), ((.02, .22), .72), ((.28, .04), .55))]); E('burst', lambda r: (r.add(np.column_stack([np.cos(np.linspace(0, 6.28, 25)[:24]) * np.where(np.arange(24) % 2 == 0, .46, .22), np.sin(np.linspace(0, 6.28, 25)[:24]) * np.where(np.arange(24) % 2 == 0, .46, .22)]), 'gred', .08, 'smooth', .10), r.add(circ((0, 0), .14), 'ggold', .04, 'round', None, .09)))
E('freeze', lambda r: [r.add(strip([(-math.cos(a) * .44, -math.sin(a) * .44), (math.cos(a) * .44, math.sin(a) * .44)], .08), 'ice', .05, 'ridge') for a in (0, 1.047, 2.094)] + [r.add(strip([(math.cos(a) * .24, math.sin(a) * .24), (math.cos(a + .5) * .40, math.sin(a + .5) * .40)], .05), 'ice', .04, 'ridge') for a in np.arange(6) * 1.047]); E('fan', lambda r: [r.add(T1([(0, .03), (.62, .02), (.74, 0), (.62, -.02), (0, -.03)], a, (-.32, -.30)), 'gold' if i % 2 else 'steel', .03, 'ridge') for i, a in enumerate(np.linspace(-.05, 1.6, 6))])
E('leap', lambda r: (sword(r, -math.pi / 2, (0, .20), .95), r.add(strip(bez((-.42, -.36), (0, -.44), (.42, -.36)), (.03, .10, .03)), 'gblue', .04, 'round'), [r.add(strip([(x, .44), (x, .10)], (.01, .04)), 'gblue', .02, 'round') for x in (-.24, .24)])); E('drain', lambda r: (r.add(bez((0, .44, 1), (.26, .02), (.20, -.30), (0, -.42), (-.20, -.30), (-.26, .02), n=6), 'gred', .12, 'round'), r.add(bez((-.10, -.20), (-.12, -.04), (-.04, .08), (-.08, -.06), n=4), 'white', 0, 'flat', None, .14)))
E('tide', lambda r: (r.add(bez((-.46, -.34, 1), (-.40, .10), (-.10, .40), (.26, .34), (.40, .06), (.26, -.06), (.14, .10), (.02, .06), (-.06, -.14), (.10, -.34, 1), n=7), 'gblue', .10, 'smooth', .12), [r.add(circ((x, z), k), 'milk', .03, 'round', None, .08) for x, z, k in ((.34, .02, .07), (.24, -.02, .05), (.40, .18, .05), (.30, .32, .05), (.12, .40, .05))], r.add(strip(bez((-.46, -.38), (0, -.32), (.46, -.38)), (.03, .08, .03)), 'gblue', .03, 'round', None, .05)))
def _dr(r): import dragon; q = Rel(); dragon.head(q, dragon.PAL['lord'], .35); r.L = [((p - [.18, .10]) * .60, m, h * .6, pr, (b * .6 if b else b), z * .6, None, hole) for p, m, h, pr, b, z, pat, hole in q.L]
E('dragon', _dr)
def _ch(r): import charm; q = Rel(); charm.K['jadr'](q); r.L = [(p * .60 + [0, .04], m, h * .6, pr, (b * .6 if b else b), z * .6, None, [x * .60 + [0, .04] for x in hole] if hole else None) for p, m, h, pr, b, z, pat, hole in q.L]
E('charm', _ch)
def frame(s, hot=False):
    y, x = np.mgrid[0:s, 0:s] - s / 2 + .5; d = np.hypot(x, y); R0 = s / 2 - 1; o = np.zeros((s, s, 4), np.uint8); P_ = pal('#120c18 #1c1424 #2a2032 #3a2c40') if not hot else pal('#2a0a12 #4a101a #7a1a20 #a82a28'); a = (d < R0 - 3); v = np.clip(.75 - (y + x * .3) / s * .9, 0, 1); C = rampd(v, P_, .6); o[a, :3] = C[a]; o[a, 3] = 205
    ang = np.arctan2(y, x); B = RAMP['bronze' if not hot else 'gold']; rg = (d >= R0 - 3.2) & (d < R0); li = np.clip(.5 - (y - x * .4) / d * .42 + (np.sin(ang * 12) > .8) * .18, 0, 1); q = np.clip((li * 5).astype(int) + 0, 0, 5); o[rg, :3] = B[q[rg]]; o[rg, 3] = 255; e = ((d >= R0) & (d < R0 + 1)) | ((d >= R0 - 4.2) & (d < R0 - 3.2)); o[e, :3] = (10, 6, 12); o[e, 3] = 255; return o
if __name__ == '__main__':
    A = {}
    for n, (f, s, ppm, kw) in U.items(): r = Rel(); f(r); A[n] = dict(f=[r.draw(s, s, ppm, (s / 2, s / 2), 0, 5)], anchor=(0, 0))
    for n, s, h in (('b1', 74, 0), ('b1h', 74, 1), ('b2', 54, 0), ('b2h', 54, 1), ('b3', 42, 0)): A[n] = dict(f=[frame(s, h)], anchor=(0, 0))
    atlas('ui', A, (0, 0), 512); print(sheet([np.pad(a['f'][0], ((0, 74 - a['f'][0].shape[0]), (0, 74 - a['f'][0].shape[1]), (0, 0))) for a in A.values()], 14, 1))
