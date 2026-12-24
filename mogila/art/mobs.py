# Враги и жители: облик + оружие, вписанное в кадр
from hero import *; from anim import *; from pack import *; from env import *
MR = {}
def at_bone(bone, build):
    """жёсткая деталь: build(h) -> [(V, T, материал, two)] в исходной позе"""
    st = {}
    def f(s, ps, sc):
        if 'g' not in st: st['g'] = build(s.h, s)
        for V, T, m, two in st['g']: sc.add(np.asarray(V) @ ps.R[bone].T + ps.t[bone], T, m, two=two)
    return f
def lathe(prof, c, n=14, up=(0, 0, 1), k=1.):
    """тело вращения: prof [(r, z)]"""
    prof = np.asarray(prof, float) * k; th = np.arange(n) / n * 2 * np.pi; V = np.vstack([np.column_stack([np.cos(th) * r, np.sin(th) * r, np.full(n, z)]) for r, z in prof]) + np.asarray(c); T = []
    for i in range(len(prof) - 1):
        for j in range(n): q = (j + 1) % n; a, b, d, e = i * n + j, i * n + q, (i + 1) * n + q, (i + 1) * n + j; T += [(a, b, d), (a, d, e)]
    return V, np.array(T)
def hat(kind='cone', m='straw', r=.27, z=.13, tr=None):
    def b(h, s):
        k = h.k; c = h.H['head'] + np.array([0, .015, z]) * k; c = s.hc + (c - s.hc) * s.hs; o = []
        if kind == 'cone': V, T = lathe([(.012, .135), (r * .5, .06), (r, -.035), (r * .97, -.045)], c, 18, k=k); o.append((V, T[:, ::-1], m, True))
        if kind == 'helm': V, T = lathe([(.012, .150), (.06, .138), (.108, .085), (.128, .02), (.130, -.03), (.175, -.075)], c, 16, k=k); mm = np.where(np.arange(len(T)) // 32 == 4, ID[tr or m], ID[m]); o.append((V, T[:, ::-1], mm, True)); V, T = lathe([(.004, .27), (.018, .20), (.014, .14)], c, 8, k=k); o.append((V, T[:, ::-1], 'red', True))
        if kind == 'band': V, T = lathe([(.112, .02), (.116, .05)], c, 14, k=k); o.append((V, T, m, True)); 
        if kind == 'crown': V, T = lathe([(.095, .05), (.098, .09), (.075, .10)], c, 12, k=k); o.append((V, T, m, True)); V, T = lathe([(.004, .24), (.03, .18), (.02, .09)], c, 6, k=k); o.append((V, T[:, ::-1], m, True))
        if kind == 'hood': V, T = lathe([(.02, .150), (.075, .135), (.118, .07), (.128, -.02), (.125, -.10), (.15, -.17)], c, 16, k=k); f = V[T].mean(1); keep = ~((f[:, 1] < c[1] - .045 * k) & (f[:, 2] < c[2] + .075 * k) & (np.abs(f[:, 0] - c[0]) < .085 * k)); o.append((V, T[:, ::-1][keep], m, True))
        return o
    return at_bone('head', b)
def facep(m, z0, z1, y=.02):
    """закрасить лицо/маску: высоты относительно глаз"""
    def f(s, c, fg, M): q = (fg == 0) & (c[:, 1] < s.yb + y) & (c[:, 2] - s.ze > z0) & (c[:, 2] - s.ze < z1) & (M == ID['skin']); M[q] = ID[m]
    return f
def beard(m='white', L=.22, w=.05): return [dict(p=[(x * .5, -.075, -.045), (x * .8, -.098, -.075), (x, -.100, -.075 - L * .5), (x * .9, -.085, -.075 - L * (1 - abs(x) * 3))], r=.026, sim=0, e=1.8, m=m) for x in (-w, -w * .4, w * .4, w)] + [dict(p=[(sg * .012, -.095, -.018), (sg * .045, -.094, -.03), (sg * .058, -.085, -.09)], r=.012, sim=0, m=m) for sg in (1, -1)]
def topknot(m='hair'): return [dict(p=[(0, .03, .19), (0, .035, .235), (0, .04, .27), (0, .06, .285)], r=.030, sim=0, e=1.6, m=m)]
def short(m='hair'): return [dict(p=[(math.sin(a) * .07, .03 + math.cos(a) * .07, .12), (math.sin(a) * .10, .035 + math.cos(a) * .10, .06), (math.sin(a) * .105, .04 + math.cos(a) * .105, -.02)], r=.022, sim=0, m=m) for a in np.linspace(-1.5, 1.5, 7)]
def shoulders(m='steel', tr='gold', s=1.): return [pauldron('R', m, tr, s), pauldron('L', m, tr, s)]
M1 = mh.mm('male', mus=.62, wt=.48, race={'asian': .8, 'caucasian': .2}, ideal=.7, tall=.1); MB = mh.mm('male', mus=.95, wt=.74, race={'asian': .5, 'caucasian': .5}, ideal=.4, tall=.5); MT = mh.mm('male', mus=.35, wt=.25, race={'asian': .8, 'caucasian': .2}, ideal=.6, tall=.2); FM = mh.mm('female', mus=.5, wt=.40, race={'asian': .7, 'caucasian': .3}, ideal=.95, tall=.2); OM = mh.mm('male', age='old', mus=.45, wt=.42, race={'asian': .8, 'caucasian': .2}, ideal=.4, tall=0); OF = mh.mm('female', age='old', mus=.4, wt=.5, race={'asian': .8, 'caucasian': .2}, ideal=.2, tall=-.3)
def st(at, w, L, m, **k): return dict(bone='neck01', at=at, w=w, len=L, m=m, **k)
LK = {}
LK['collector'] = (M1, 1.72, dict(hair='hair', eye='ink', belt='wrap', collar='ochre', wrap='wrap', wrap2='ochre', mat={'torso': 'ochre', 'hip': 'leather', 'uarm': 'ochre', 'larm': 'wrap', 'thigh': 'leather', 'shin': 'leather', 'foot': 'leather'}, locks=short() + beard('hair', .07, .03), coat=dict(len=.42, m='ochre', mb='leather', flare=.10, open=.35, rag=.3), strips=dict(sk=st((.08, .10, .0), .16, .55, 'wrap', dir=(.1, .6, -1), wd=(1, 0, .2), n=8)), gear=[hat('cone')]), 'c_hook', 'sw')
LK['soldier'] = (M1, 1.80, dict(hair='hair', eye='ink', lapel='gold', inner='white', belt='blue', beltz='gold', collar='white', cuff='steel', boot='leather', mat={'torso': 'white', 'hip': 'white', 'uarm': 'blue', 'larm': 'steel', 'thigh': 'blue', 'shin': 'steel', 'foot': 'leather'}, coat=dict(len=.62, m='white', mb='blue', trim='blue', tw=.12, flare=.14, open=.32), locks=short(), gear=[hat('helm', 'steel', tr='gold')] + shoulders('steel', 'gold'), strips=dict(b1=dict(bone='spine05', at=(-.08, -.12, .06), dir=(-.1, -.1, -1), w=.06, len=.40, n=7, m='blue', trim='gold'))), 'c_spear', 'sp')
LK['husk'] = (MT, 1.78, dict(hair='wrap', eye='gblue', lapel='ash', inner='bone', belt='wrap', mat={'head': 'bone', 'neck': 'bone', 'hand': 'bone', 'torso': 'violet', 'hip': 'violet', 'uarm': 'violet', 'larm': 'bone', 'thigh': 'ash', 'shin': 'bone', 'foot': 'bone'}, trous=0, coat=dict(len=.72, m='violet', mb='night', flare=.12, open=.3, rag=.45, seed=8), locks=back_locks(9, .50, .017, 5, 'wrap'), strips=dict(r1=st((.05, .08, .0), .10, .7, 'ash', dir=(.3, 1, -.5), n=9, tip=.3))), 'c_old', 'sw')
LK['fox'] = (FM, 1.70, dict(hair='hair', eye='eye', belt='teal', beltz='leather', collar='teal', cuff='leather', wrap='wrap', wrap2='teal', glove='leather', mat={'torso': 'teal', 'hip': 'teal', 'uarm': 'teal', 'larm': 'leather', 'thigh': 'teal', 'shin': 'teal', 'foot': 'leather'}, paint=facep('teal', -.12, -.022), locks=back_locks(7, .42, .020, 3) + bangs(.6), coat=dict(len=.30, m='teal', mb='green', flare=.12, open=.5, rag=.2), strips=dict(s1=st((.03, .08, .02), .10, .85, 'green', dir=(.1, 1, -.4), n=11, tip=.4)), gear=[hat('hood', 'teal')]), 'c_dagger', 'du')
LK['archer'] = (M1, 1.74, dict(hair='hair', eye='ink', belt='leather', collar='green', wrap='wrap', wrap2='green', mat={'torso': 'green', 'hip': 'green', 'uarm': 'green', 'larm': 'leather', 'thigh': 'leather', 'shin': 'leather', 'foot': 'leather'}, paint=facep('green', -.12, -.022), locks=short(), coat=dict(len=.44, m='green', mb='leather', flare=.12, open=.35, rag=.2), gear=[hat('cone', 'straw', .30)]), 'c_bow', 'bow')
LK['monk'] = (MB, 1.86, dict(bald=1, eye='ink', lapel='red', inner='ochre', belt='red', mat={'torso': 'orange', 'hip': 'orange', 'uarm': 'skin', 'larm': 'wrap', 'thigh': 'orange', 'shin': 'wrap', 'foot': 'leather'}, coat=dict(len=.60, m='orange', mb='red', trim='red', tw=.1, flare=.13, open=.32), strips=dict(k1=st((.06, .10, -.02), .20, .60, 'red', dir=(.1, .5, -1), wd=(1, 0, .2), n=8))), 'c_staff', 'sp')
LK['mask'] = (FM, 1.74, dict(hair='hair', noeye=1, lapel='gold', inner='white', belt='gold', beltz='red', collar='white', cuff='gold', mat={'torso': 'red', 'hip': 'red', 'uarm': 'red', 'larm': 'red', 'thigh': 'black', 'shin': 'black', 'foot': 'black', 'head': 'white'}, paint=lambda s, c, fg, M: M.__setitem__((fg == 0) & (np.abs(np.abs(c[:, 0]) - .035) < .016) & (np.abs(c[:, 2] - s.ze) < .012) & (c[:, 1] < s.yb - .02), ID['ink']), locks=back_locks(9, .45, .02, 6) + topknot(), sleeves=dict(sl=dict(d='L', r=.17, m='red', mb='gold', trim='gold'), sr=dict(d='R', r=.17, m='red', mb='gold', trim='gold')), coat=dict(len=.80, m='red', mb='gold', trim='gold', tw=.08, flare=.20, open=.25)), 'c_fan', 'du')
LK['pirate'] = (MB, 1.88, dict(hair='hair', eye='ink', belt='orange', beltz='leather', cuff='leather', wrap='wrap', wrap2='blue', mat={'torso': 'skin', 'hip': 'blue', 'uarm': 'skin', 'larm': 'leather', 'thigh': 'blue', 'shin': 'blue', 'foot': 'leather'}, locks=topknot() + beard('hair', .12, .045), strips=dict(b=dict(bone='spine05', at=(.08, -.12, .06), dir=(.1, -.1, -1), w=.10, len=.5, n=8, m='orange')), gear=[hat('band', 'orange')]), 'c_axe', 'hv')
LK['deserter'] = (MB, 1.92, dict(hair='hair', eye='eye', lapel='leather', inner='leather', belt='leather', beltz='bronze' if 'bronze' in ID else 'gold', collar='red', cuff='steel', boot='leather', mat={'torso': 'leather', 'hip': 'leather', 'uarm': 'ash', 'larm': 'steel', 'thigh': 'ash', 'shin': 'leather', 'foot': 'leather'}, coat=dict(len=.55, m='red', mb='black', flare=.14, open=.4, rag=.4, seed=5), locks=back_locks(7, .3, .022, 9), gear=[hat('helm', 'ash', tr='red')] + shoulders('ash', 'red', 1.15)), 'c_great', 'hv')
LK['elder'] = (OF, 1.56, dict(hair='white', eye='ink', lapel='violet', inner='white', belt='violet', mat={'torso': 'ash', 'hip': 'ash', 'uarm': 'ash', 'larm': 'ash', 'thigh': 'ash', 'shin': 'ash', 'foot': 'leather'}, coat=dict(len=.72, m='ash', mb='violet', trim='violet', tw=.08, flare=.12, open=.25), locks=short('white') + topknot('white'), sleeves=dict(sl=dict(d='L', r=.13, m='ash'), sr=dict(d='R', r=.13, m='ash'))), 'c_cane', 'npc')
LK['gu'] = (MB, 1.84, dict(hair='wrap', noeye=1, belt='leather', beltz='gold', cuff='leather', boot='leather', mat={'torso': 'skin', 'hip': 'leather', 'uarm': 'skin', 'larm': 'leather', 'thigh': 'ash', 'shin': 'leather', 'foot': 'leather'}, paint=lambda s, c, fg, M: (M.__setitem__((fg == 0) & (np.abs(c[:, 2] - s.ze - .004) < .020) & (M == ID['skin']), ID['wrap']), M.__setitem__((fg == 2) & (c[:, 1] < .0) & (np.abs(c[:, 0]) < .13), ID['leather'])), coat=dict(len=.55, m='leather', mb='leather', flare=.10, open=.0, rag=.1), locks=topknot('wrap') + beard('wrap', .24, .06)), 'c_hammer', 'npc')
LK['ran'] = (FM, 1.68, dict(hair='hair', eye='jade' if 'jade' in ID else 'green', lapel='jade', inner='white', belt='jade', beltz='gold', mat={'torso': 'white', 'hip': 'white', 'uarm': 'white', 'larm': 'white', 'thigh': 'white', 'shin': 'white', 'foot': 'leather'}, coat=dict(len=.88, m='white', mb='jade', trim='jade', tw=.10, flare=.20, open=.2), sleeves=dict(sl=dict(d='L', r=.16, m='white', trim='jade'), sr=dict(d='R', r=.16, m='white', trim='jade')), locks=back_locks(11, .60, .020, 4) + bangs(.8) + topknot()), None, 'npc')
LK['mouse'] = (mh.mm('male', mus=.4, wt=.4, race={'asian': .8, 'caucasian': .2}, ideal=.8, tall=-.6), 1.42, dict(hair='leather', eye='ink', headk=1.22, belt='red', wrap='wrap', wrap2='ochre', collar='red', mat={'torso': 'straw', 'hip': 'straw', 'uarm': 'straw', 'larm': 'wrap', 'thigh': 'ochre', 'shin': 'ochre', 'foot': 'leather'}, coat=dict(len=.30, m='straw', mb='ochre', flare=.12, open=.4, rag=.3), locks=short('leather') + bangs(.6), strips=dict(s1=st((.05, .08, .02), .10, .5, 'red', dir=(.3, 1, -.6), n=8))), None, 'npc')
# ── оружие врагов ──
def cw(k, f): W[k] = f
cw('c_hook', lambda r: (r.add(bez((.06, .03, 1), (.40, .04), (.62, .12), (.66, .24, 1), (.72, .10), (.62, -.02), (.30, -.05), (.06, -.03, 1)), 'steel', .014, 'ridge'), grip(r, m='leather', m2='wood'))); cw('c_spear', lambda r: (r.add(strip([(-.80, 0), (1.0, 0)], .032), 'wood', .014, 'round'), r.add(bez((.98, .02, 1), (1.06, .06), (1.36, 0, 1), (1.06, -.06), (.98, -.02, 1), n=6), 'steel', .018, 'ridge', None, .005), r.add(strip([(.90, 0), (.98, 0)], .10), 'red', .02, 'round', None, .008)))
cw('c_old', lambda r: (r.add(np.array([(.07, .03), (.60, .032), (.66, .012), (.74, .026), (.90, 0), (.70, -.024), (.62, -.010), (.50, -.030), (.07, -.03)]), 'sword' if 'sword' in ID else 'ash', .012, 'ridge', None, 0., crack('gblue', 3, .1, .8, 4, .008)), r.add(rect_(.04, -.08, .085, .08), 'bronze', .02, 'round', None, .01), grip(r, m='wood', m2='cinder' if 'cinder' in ID else 'leather'))); cw('c_dagger', lambda r: (r.add(*jian(.46, .046, tip=.10)), grip(r, -.12, .06, .030, 'leather', 'teal')))
cw('c_bow', lambda r: (r.add(strip(bez((-.10, .72), (.10, .42), (.02, 0), (.10, -.42), (-.10, -.72)), (.02, .045, .05, .045, .02)), 'wood', .016, 'round'), r.add(strip([(-.10, .72), (-.10, -.72)], .008), 'wrap', .004, 'round'))); cw('c_staff', lambda r: (r.add(strip([(-1.0, 0), (1.0, 0)], .042), 'wood', .02, 'round'), [r.add(rect_(x, -.03, x + .10, .03), 'gold', .02, 'round', None, .004) for x in (-1.0, .90, -.45, .40)]))
cw('c_fan', lambda r: ([r.add(np.array([(0, 0), (math.cos(a) * .42, math.sin(a) * .42), (math.cos(a + .19) * .42, math.sin(a + .19) * .42)]), 'red' if i % 2 else 'gold', .012, 'ridge', None, .002 * i) for i, a in enumerate(np.linspace(-.85, .66, 9))], r.add(circ((0, 0), .03), 'gold', .02, 'round', None, .03))); cw('c_axe', lambda r: (r.add(strip([(-.40, 0), (.86, 0)], .042), 'wood', .02, 'round'), r.add(bez((.62, .03, 1), (.58, .20), (.50, .34, 1), (.76, .40), (1.02, .30, 1), (.90, .18), (.86, .03, 1)), 'steel', .03, 'smooth', .05, .01), r.add(np.array([(.66, -.03), (.74, -.16), (.82, -.03)]), 'steel', .02, 'ridge', None, .01)))
cw('c_great', lambda r: (r.add(bez((.08, .08, 1), (.60, .10), (1.05, .13), (1.26, .02, 1), (1.10, -.08), (.60, -.07), (.08, -.06, 1)), 'ash', .024, 'smooth', .04, 0, crack('red', 5, .2, 1.1, 5, .010)), r.add(rect_(.04, -.14, .10, .14), 'steel', .03, 'round', None, .01), grip(r, -.36, .06, .042, 'leather', 'red', .04))); cw('c_cane', lambda r: r.add(strip(bez((-.62, 0), (.30, .01), (.42, .04), (.50, -.02)), (.030, .034, .06, .05)), 'wood', .02, 'round')); cw('c_hammer', lambda r: (r.add(strip([(-.10, 0), (.40, 0)], .036), 'wood', .02, 'round'), r.add(rect_(.34, -.12, .48, .12), 'steel', .04, 'smooth', .03, .01)))
def rect_(a, b, c, d): return np.array([(a, b), (c, b), (c, d), (a, d)], float)
def comp(im, m, wr, wl=None, pad=(64, 60), scale=1., off=0):
    """вписать оружие в кадр"""
    ph, pw = pad; o = np.zeros((im.shape[0] + ph, im.shape[1] + pw * 2, 4), np.uint8); S_ = 260; c = S_ // 2
    if wl is not None and m['l2'] > .1: s = wl.draw(S_, S_, 48 * scale * max(.35, m['l2']), (c, c), math.radians(m['a2'] + off), 4); over(o, s, int(pw + m['g2'][0] - c), int(ph + m['g2'][1] - c))
    over(o, im, pw, ph)
    if wr is not None: s = wr.draw(S_, S_, 48 * scale * max(.35, m['l']), (c, c), math.radians(m['a']), 4); s[c - 2:c + 3, c - 2:c + 3] = 0; over(o, s, int(pw + m['g'][0] - c), int(ph + m['g'][1] - c))
    return o
def walkf(b, st=.62, lean=6, ar=1.):
    def f(p):
        W_ = [(0, .26, .01, -10), (.25, .04, 0, 0), (.5, -.24, .01, 24), (.62, -.24, .10, 46), (.78, .02, .11, 20), (.92, .25, .06, -4), (1, .26, .01, -10)]; r = key(W_, p); l = key(W_, p + .5); a = S_(p * TAU); q = dict(b); q.update(yaw=60 + 5 * a, z=b.get('z', -.05) - .012 * C_(p * 2 * TAU), lean=b.get('lean', 4) + lean * .3, tw=-8 * a * ar, fr=(r[0], max(r[1], 0), r[2], 0, -.10), fl=(l[0], max(l[1], 0), l[2], 0, .09)); return q
    return f
BOW0 = P_(G0, tw=-30, head=(-4, 4), hl=(.52, .02, .14), wl=90, cl=1., el=(-.2, -.8, .4), hr=(.10, .0, -.20), wa=None, cr=.8, er=(-.8, .2, -.4)); BOW = T_((0, P_(G0, hl=(.10, -.44, .26), wl=70, cl=1., hr=(.02, -.5, -.3), wa=None, cr=.5)), (.15, P_(BOW0, hr=(.42, .02, -.12)), 'io'), (.45, P_(BOW0, hr=(-.14, .04, -.20), lean=-2), 'o'), (.75, P_(BOW0, hr=(-.16, .04, -.20), lean=-3)), (.79, P_(BOW0, hr=(-.30, .10, -.30)), 'o'), (1.0, P_(BOW0, hr=(-.20, -.1, -.30)), 'io'))
def nidle(p): b = S_(p * TAU); return dict(idle(p), wa=None, hr=(.13, -.36 + .008 * b, -.18), er=(-.5, -.7, -.7), hl=(.15, -.35 + .008 * b, .14), el=(-.5, -.7, .7), cr=.6, cl=.6, fr=(-.09, 0, 0, 0, -.10), fl=(.10, 0, 0, 0, .09), z=-.02, head=(6, -20))
def cidle(p): b = S_(p * TAU); return P_(nidle(p), hr=(.34, -.34 + .006 * b, -.18), wa=88, cr=1., lean=12 + b)
def hammeridle(p): b = S_(p * TAU); return P_(nidle(p), hr=(.02, -.54 + .01 * b, -.32), wa=-80, cr=1., hl=(.02, -.52, .30))
ID0 = dict(sw=idle, hv=hidle, sp=pidle, du=didle)
def clips(cls, name):
    b = {'sw': idle(0), 'hv': hidle(0), 'sp': pidle(0), 'du': didle(0)}.get(cls); kw = dict(wind=gust)
    if cls == 'npc': i = {'elder': cidle, 'gu': hammeridle}.get(name, nidle); return dict(idle=((i, 2.4), [k * .3 for k in range(8)], dict(loop=True, **kw)))
    if cls == 'bow': bi = lambda p: dict(idle(p), hl=(.12, -.46, .26), wl=74, cl=1., el=(-.6, -.6, .5), fl_=None, wa=None, hr=(.02, -.52, -.30), cr=.5); C = dict(idle=((bi, 2.), [k * .25 for k in range(8)], dict(loop=True, **kw)), walk=((walkf(bi(0)), .8), [k * .1 for k in range(8)], dict(loop=True, vel=1.4)), atk=(BOW, [0, .15, .35, .60, .78, .90], {}))
    else:
        C = dict(idle=((ID0[cls], 2.), [k * .25 for k in range(8)], dict(loop=True, **kw)), walk=((walkf(b), .8), [k * .1 for k in range(8)], dict(loop=True, vel=1.4)), atk=(CL[cls]['a1'][0], CL[cls]['a1'][1], {}), atk2=(CL[cls]['a3' if cls in ('du', 'sw') else 'a2'][0], CL[cls]['a3' if cls in ('du', 'sw') else 'a2'][1], {}))
        if cls == 'du': C['run'] = ((run, .55), [k * .055 for k in range(10)], dict(loop=True, vel=5.))
        if cls == 'sp': C['atk2'] = (SP4, [.06, .11, .17, .215, .25, .36, .50], {})
    C['hurt'] = (T_((0, P_(b or G0)), (.05, HURT, 'o'), (.3, HURT)), [.05, .18], dict(vel=lambda t: -3)); C['die'] = (DIE, [0, .10, .22, .34, .46, .64], {}); return C
def build(name, sc=None):
    rec, H_, look, wk, cls = LK[name]; c = Char(rec, H_, look); wr = rel(wk) if wk else None; A = {}
    for n, (cl, ts, kw) in clips(cls, name).items():
        f, m = c.clip(cl, ts, sc=sc, **{**dict(wind=(-1, 0, 0)), **kw}); T = cl[1] if callable(cl[0]) else cl[-1][0]; d = [round(((ts[i + 1] if i + 1 < len(ts) else (T if kw.get('loop') else ts[i] + .10)) - ts[i]) * 1000) for i in range(len(ts))]; bow = cls == 'bow'
        o = [comp(im, q, None if bow or (cls == 'npc' and not wk) else wr, wr if cls == 'du' or bow else None, off=-90 if bow else 0) for im, q in zip(f, m)]; A[name + '_' + n] = dict(f=o, d=d, loop=kw.get('loop', 0), anchor=(88 + 60, 124 + 64))
    return A
if __name__ == '__main__':
    import sys, time; from multiprocessing import Pool
    from props import ext as _e
    sel = sys.argv[1].split(',') if len(sys.argv) > 1 else list(LK); t = time.time(); A = {}
    with Pool(2) as p:
        for a in p.imap(build, sel): A.update(a)
    if len(sys.argv) < 2: atlas('mobs', A, (148, 188), 2048)
    L = []
    for n in sel: L += [A[n + '_idle']['f'][0]] + ([A[n + '_walk']['f'][2], A[n + '_atk']['f'][1], A[n + '_atk']['f'][3], A[n + '_die']['f'][4]] if n + '_walk' in A else [])
    print(sheet([i[56:, 48:-40] for i in L], 10, 2), time.time() - t)
