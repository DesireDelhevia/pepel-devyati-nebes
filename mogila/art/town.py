# Ночной рынок: люди и их вещи. Атлас town (ходят, стоят, работают), портреты ftown
from folk import *
import folk, sys
from skins2 import wingcap, seig, clouds, over as pover, low as plow
MF = mh.mm('male', mus=.40, wt=1.0, race={'asian': .8, 'caucasian': .2}, ideal=.35, tall=-.1); FT = mh.mm('female', mus=.45, wt=.92, race={'asian': .85, 'caucasian': .15}, ideal=.4, tall=-.2); KD = mh.mm('male', mus=.35, wt=.42, race={'asian': .85, 'caucasian': .15}, ideal=.8, tall=-.8)
def lan_(r, x, y, R0=.115, m='lampy', m2='goldb'):
    r.add(circ((x, y), (R0, R0 * 1.12)), m, .06, 'round', None, .02, lambda u, v, d, I: np.where((np.abs((u - x) / R0) * 2.6 % 1) < .16, ID[m2], I)); [r.add(rect_(x - R0 * .5, y + s * R0 * 1.12 - .015, x + R0 * .5, y + s * R0 * 1.12 + .015), 'wood', .02, 'flat', None, .05) for s in (1, -1)]
cw('c_lamp', lambda r: (r.add(strip([(-.30, 0), (.92, .02)], (.034, .022)), 'bamb', .016, 'round'), r.add(strip([(.90, .02), (.80, -.10)], .010), 'ink', .004, 'flat'), lan_(r, .715, -.205)))
cw('c_umb', lambda r: (r.add(strip([(-.34, 0), (.96, 0)], .026), 'bamb', .014, 'round'), r.add(np.vstack([bez((.70, .62, 1), (.93, .40), (1.00, 0), (.93, -.40), (.70, -.62, 1), n=7), bez((.70, -.62, 1), (.76, -.31), (.72, 0), (.76, .31), (.70, .62, 1), n=7)]), 'crim', .06, 'smooth', .06, .02, lambda u, v, d, I: np.where((np.abs(v / .62) * 4 % 1) < .13, ID['bamb'], np.where(np.abs(u - .82) < .022, ID['milk'], I))), r.add(circ((1.01, 0), .028), 'goldb', .02, 'round', None, .06)))
def basket(r, x, m, L): [r.add(strip([(x, 0), (x + d, -.42)], .010), 'straw', .004, 'flat') for d in (-.13, .13)]; r.add(np.array([(x - .19, -.42), (x + .19, -.42), (x + .14, -.66), (x - .14, -.66)]), 'straw', .06, 'smooth', .05, .02, lambda u, v, d, I: np.where((((u - x) * 22) % 1 < .45) ^ ((v * 24) % 1 < .5), ID['bamb'], I)); [r.add(circ((x + dx, -.41 + abs(dx) * -.2), .062), m[i % len(m)], .04, 'round', None, .05) for i, dx in enumerate(L)]
cw('c_yoke', lambda r: (r.add(strip(bez((-.92, -.03), (0, .05), (.92, -.03)), (.03, .05, .03)), 'wood', .02, 'round'), basket(r, -.78, ('gred', 'foxo'), (-.10, .02, .12)), basket(r, .78, ('jadec', 'moss'), (-.11, 0, .11))))
cw('c_pin', lambda r: (r.add(strip([(-.10, 0), (.52, 0)], .018), 'bamb', .01, 'round'), [r.add(np.array([(.54, 0), (.54 + math.cos(a) * .17, math.sin(a) * .17), (.54 + math.cos(a + .9) * .13, math.sin(a + .9) * .13)]), m, .02, 'ridge', None, .02) for a, m in ((.2, 'gred'), (1.77, 'goldb'), (3.34, 'gcyan'), (4.91, 'rose'))], r.add(circ((.54, 0), .022), 'milk', .02, 'round', None, .05)))
cw('c_ladle', lambda r: (r.add(strip([(-.10, 0), (.62, 0)], .024), 'bamb', .012, 'round'), r.add(circ((.68, -.02), (.085, .06)), 'bronze', .04, 'round', None, .01)))
robe = lambda m, mb, tr, L=.92, r=.17, **k: dict(coat=dict(len=L, m=m, mb=mb, trim=tr, tw=.07, te=.05, flare=.23, open=.24, **k), sleeves=dict(sl=dict(d='L', r=r, m=m, mb=mb, trim=tr), sr=dict(d='R', r=r, m=m, mb=mb, trim=tr)))
mt = lambda t, l=None, u=None, a=None, s=None, f='leather': {'torso': t, 'hip': t, 'uarm': u or t, 'larm': a or t, 'thigh': l or t, 'shin': s or l or t, 'foot': f}
bb = lambda **k: P_(NB, **k)
W1 = bb(hr=(.20, -.13, -.12), er=(-.5, -.7, -.6), wa=84, cr=1.); W2 = bb(hr=(.09, .10, -.20), er=(-.2, -.8, -.6), wa=1, cr=1., hl=(.12, -.30, .20), lean=5); W3 = bb(hr=(.24, -.20, -.16), wa=66, cr=1., lean=-3); W4 = bb(hr=(.25, -.02, -.14), wa=72, cr=1.); W5 = bb(hr=(.27, -.22, -.14), wa=40, cr=1.); WW = bb(hr=(.29, -.10, -.15), wa=40, cr=1., lean=9, head=(4, -20)); WZ = bb(hr=(.34, -.30, -.10), wa=-24, cr=1., lean=11, head=(12, -18))
TW = {}
TW['wen'] = (OM, 1.72, dict(hair='white', eye='ink', lapel='goldb', inner='milk', belt='goldb', beltz='crim', collar='crim', mat=mt('crim', 'crim', f='ink'), locks=beard('white', .36, .055), gear=[wingcap()], **robe('crim', 'ink', 'goldb', pat=pover(plow(seig('goldb', 'goldb', .085), .40), clouds('goldb', 'crim', .34, .24, .35, 4)))), 'c_lamp', WW)
TW['zhu'] = (FT, 1.60, dict(hair='hair', eye='ink', lapel='milk', inner='milk', belt='crim', collar='deepb', mat=mt('deepb', 'milk', a='skin'), coat=dict(len=.66, m='milk', mb='straw', trim='deepb', tw=.03, te=.05, flare=.20, open=.0), locks=bangs(.6) + bun(), gear=[hat('band', 'crim')]), 'c_ladle', WZ)
TW['pup'] = (M1, 1.80, dict(hair='hair', eye='ink', lapel='crim', inner='ink', belt='crim', collar='ink', mat=mt('ink', 'ink', f='ink'), paint=lambda s, c, fg, M: (M.__setitem__((fg == 0) & (c[:, 1] < s.yb + .01) & (c[:, 2] - s.ze > -.15) & (c[:, 2] - s.ze < .10), ID['milk']), M.__setitem__((fg == 0) & (c[:, 1] < s.yb) & (np.abs(np.abs(c[:, 0]) - .036) < .017) & (np.abs(c[:, 2] - s.ze) < .012), ID['ink']), M.__setitem__((fg == 0) & (c[:, 1] < s.yb) & (np.abs(c[:, 0]) < .014) & (np.abs(c[:, 2] - s.ze + .075) < .010), ID['crim'])), locks=topknot() + back_locks(7, .40, .018, 4), **robe('ink', 'crim', 'crim', .96, .19)), None, None)
TW['w1'] = (FM, 1.66, dict(hair='hair', eye='ink', lapel='milk', inner='rose', belt='violet', beltz='goldb', collar='rose', mat=mt('rose', 'rose', a='milk', f='crim'), locks=back_locks(9, .52, .018, 3) + bangs(.8) + bun(), **robe('rose', 'violet', 'milk', pat=clouds('milk', 'violet', .22, .16, .5, 2))), 'c_umb', W1)
TW['w2'] = (M1, 1.70, dict(hair='hair', eye='ink', belt='wrap', collar='ochre', wrap='wrap', wrap2='ochre', mat=mt('ash', 'leather', a='skin', s='wrap'), coat=dict(len=.40, m='ash', mb='leather', flare=.10, open=.30, rag=.2), locks=short(), gear=[hat('cone', 'straw', .33)]), 'c_yoke', W2)
TW['w3'] = (MF, 1.70, dict(hair='hair', eye='ink', lapel='goldb', inner='milk', belt='goldb', beltz='jadec', collar='teal2', mat=mt('teal2', 'teal2', f='ink'), locks=short() + beard('hair', .10, .032), gear=[hat('band', 'goldb')], **robe('teal2', 'ink', 'goldb', pat=clouds('goldb', 'teal2', .26, .20, .45, 7))), 'c_fan', W3)
TW['w4'] = (KD, 1.20, dict(hair='hair', eye='ink', headk=1.20, belt='goldb', collar='crim', wrap='milk', wrap2='crim', mat=mt('crim', 'milk', a='milk'), coat=dict(len=.32, m='crim', mb='goldb', trim='goldb', tw=.05, flare=.14, open=.3), locks=short() + topknot()), 'c_pin', W4)
TW['w5'] = (M1, 1.78, dict(hair='hair', eye='ink', lapel='azure', inner='milk', belt='azure', beltz='silver', collar='milk', mat=mt('milk', 'milk', f='ink'), locks=back_locks(9, .56, .018, 6) + topknot() + bangs(.6), **robe('milk', 'azure', 'azure', .98)), 'c_lamp', W5)
def still(b): return lambda p: P_(b, lean=b.get('lean', 4) + .8 * S_(p * TAU), hr=(b['hr'][0], b['hr'][1] + .008 * S_(p * TAU), b['hr'][2]), wa=(b.get('wa') or 0) + 2.5 * S_(p * TAU + .6) if b.get('wa') is not None else None)
def stir(p): a = p * TAU; return P_(WZ, tw=6 * C_(a), hr=(.34 + .06 * C_(a), -.30 + .015 * S_(a), -.10 + .05 * S_(a)), wa=-30 + 9 * S_(a), head=(13 + 2 * S_(a), -18))
def serve(p): a = S_(p * TAU); return P_(WZ, lean=9 + 3 * a, hr=(.36, -.20 + .10 * a, -.10), wa=-6 + 24 * a, hl=(.34, -.22, .12), head=(4 + 6 * a, -22))
def rods(p): a = p * TAU; return P_(NB, lean=3 + 2 * S_(a), head=(-4 + 3 * S_(a), -18 + 8 * C_(a)), hr=(.30 + .05 * S_(a), .16 + .07 * C_(a), -.18), hl=(.32 - .05 * S_(a + .8), .14 + .07 * S_(a * 2), .16), er=(-.5, -.5, -.7), el=(-.5, -.5, .7), cr=.9, cl=.9)
def show(p): a = S_(p * TAU); return P_(WW, hr=(.31, .04 + .05 * a, -.14), wa=62 + 7 * a, head=(-12 - 3 * a, -22), hl=(.18, -.20, .20), lean=5)
def build1(n):
    rec, H_, look, wk, b = TW[n]; c = Char(rec, H_, look); wr = rel(wk) if wk else None; A = {}
    C_L = dict(wen=[('idle', still(WW), 2.4, 8, {}), ('work', show, 2.8, 8, {})], zhu=[('idle', stir, 1.6, 8, {}), ('work', serve, 2.0, 8, {})], pup=[('idle', still(bb(wa=None)), 2.6, 8, {}), ('work', rods, 1.8, 10, {})]).get(n) or [('idle', still(b), 2.2, 8, {}), ('walk', walkf(b), .62 if n == 'w4' else .86, 8, dict(vel=2.2 if n == 'w4' else 1.2))]
    for k, f, T, N, kw in C_L:
        im, m = c.clip((f, T), [T * i / N for i in range(N)], loop=True, **(kw or dict(wind=gust))); A[n + '_' + k] = dict(f=[comp(x, q, wr) for x, q in zip(im, m)], d=[round(T * 1000 / N)] * N, loop=1, anchor=(148, 188))
    return A
if __name__ == '__main__':
    from multiprocessing import Pool; a = sys.argv[1] if len(sys.argv) > 1 else ''; sel = sys.argv[2].split(',') if len(sys.argv) > 2 else list(TW)
    if a in ('', 'town', 'look'):
        A = {}
        with Pool(2) as p:
            for x in p.imap(build1, sel): A.update(x)
        if a != 'look': atlas('town', A, (148, 188), 1024)
        print(sheet([A[k]['f'][i][40:, 60:-50] for n in sel for k, i in ((n + '_idle', 0), (n + ('_walk' if n + '_walk' in A else '_work'), 2))], 8, 2))
    if a in ('', 'face'):
        from tome import bust
        E = {k: dict(f=[bust(*TW[k][:3], ppm=196 * 1.84 / TW[k][1] * .94)], anchor=(0, 0)) for k in ('wen', 'zhu', 'pup', 'w1', 'w3', 'w4', 'w5')}; atlas('ftown', E, (0, 0), 512); print(sheet([E[k]['f'][0] for k in E], 7, 2, path='/tmp/sheet2.png'))
