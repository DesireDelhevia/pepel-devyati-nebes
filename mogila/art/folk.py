# Встречные на дорогах: слепая музыкантша, птицелов, раненый латник, мечник без имени. Атлас folk, портреты ffolk, дуэлянт b_ron
from boss import *
from past import scarf
import boss
FK = {}
FK['he'] = (FM, 1.66, dict(hair='silver', noeye=1, lapel='silver', inner='white', belt='blue', beltz='silver', collar='white', mat={'torso': 'deepb', 'hip': 'deepb', 'uarm': 'deepb', 'larm': 'white', 'thigh': 'deepb', 'shin': 'deepb', 'foot': 'leather'}, paint=lambda s, c, fg, M: M.__setitem__((fg == 0) & (np.abs(c[:, 2] - s.ze - .002) < .017), ID['white']), coat=dict(len=.92, m='deepb', mb='blue', trim='silver', tw=.07, flare=.26, open=.22), sleeves=dict(sl=dict(d='L', r=.17, m='deepb', mb='blue', trim='silver'), sr=dict(d='R', r=.17, m='deepb', mb='blue', trim='silver')), locks=back_locks(11, .66, .020, 5, 'silver') + bangs(.8), strips=dict(bl=dict(bone='head', at=(.02, .11, .03), dir=(.1, .8, -.7), wd=(.2, 0, 1), w=.034, len=.52, n=9, m='white'))), None, 'npc')
def cage(s, ps, sc):
    """пустая клетка висит на левой руке отвесно, дверца открыта"""
    k = s.h.k; hd_ = ps.hd('finger3-1.L') + np.array([0, 0, -.03]) * k; c = hd_ + np.array([0, .0, -.27]) * k; add = lambda V, T, m: sc.add(np.asarray(V), T, m, two=True)
    for i in range(10):
        if i == 7: continue
        a = i / 10 * TAU; q = np.array([math.cos(a), math.sin(a), 0]); V, T = tube(np.array([c + (q * .125 + [0, 0, -.16]) * k, c + (q * .125 + [0, 0, .04]) * k, c + (q * .08 + [0, 0, .12]) * k, c + np.array([0, 0, .165]) * k]), .0085 * k, 4, up=(1, .3, 0)); add(V, T, 'ochre')
    for z, r_ in ((-.16, .13), (.04, .128)): V, T = lathe([(r_ - .012, z - .016), (r_ + .008, z), (r_ - .012, z + .016)], c, 14, k=k); add(V, T, 'wood')
    V, T = tube(np.array([c + np.array([0, 0, .15]) * k, hd_ + np.array([0, 0, .03]) * k]), .009 * k, 4, up=(1, 0, 0)); add(V, T, 'wood')
FK['bird'] = (OM, 1.70, dict(hair='white', eye='ink', lapel='green', inner='wrap', belt='wrap', collar='green', wrap='wrap', wrap2='ochre', mat={'torso': 'ochre', 'hip': 'ochre', 'uarm': 'ochre', 'larm': 'wrap', 'thigh': 'leather', 'shin': 'wrap', 'foot': 'leather'}, coat=dict(len=.60, m='ochre', mb='green', trim='green', tw=.06, flare=.14, open=.30, rag=.25, seed=3), locks=short('white') + beard('white', .30, .05), strips=dict(sk=st((.0, .12, -.02), .30, .50, 'green', dir=(.0, .5, -1), wd=(1, 0, 0), n=8, rag=.3)), gear=[cage]), None, 'npc')
SO = LK['soldier']; FK['wound'] = (SO[0], SO[1], dict(SO[2], gear=shoulders('steel', 'gold'), locks=short() + bangs(.6), paint=lambda s, c, fg, M: (M.__setitem__((fg == 2) & (c[:, 1] < .0) & (np.abs(c[:, 0] - .07) < .055) & (np.abs(c[:, 2] - s.h.H['spine01'][2] + .02) < .075), ID['blood']), M.__setitem__((fg == 0) & (np.abs(c[:, 2] - s.ze - .045) < .016), ID['wrap']))), None, 'npc')
FK['free'] = (SO[0], SO[1], dict(hair='hair', eye='ink', lapel='wrap', inner='wrap', belt='leather', wrap='wrap', wrap2='ochre', boot='leather', mat={'torso': 'green', 'hip': 'green', 'uarm': 'green', 'larm': 'wrap', 'thigh': 'leather', 'shin': 'wrap', 'foot': 'leather'}, coat=dict(len=.48, m='green', mb='leather', trim='wrap', tw=.05, flare=.12, open=.36, rag=.15), locks=short() + bangs(.6), strips=dict(sk=st((.06, .10, .0), .18, .5, 'wrap', dir=(.1, .6, -1), wd=(1, 0, .2), n=8))), None, 'npc')
RON = (REC, 1.92, dict(hair='hair', eye='ggold', lapel='ash', inner='white', belt='leather', beltz='silver', collar='ash', cuff='leather', wrap='wrap', wrap2='ash', mat={'torso': 'teal', 'hip': 'teal', 'uarm': 'teal', 'larm': 'wrap', 'thigh': 'ash', 'shin': 'wrap', 'foot': 'leather'}, coat=dict(len=.92, m='teal', mb='ash', trim='silver', tw=.06, flare=.22, open=.32, rag=.30, seed=6), sleeves=dict(sl=dict(d='L', r=.15, m='teal', mb='ash', trim='silver')), locks=back_locks(11, .62, .021, 8) + bangs(.8), strips=dict(r1=st((.05, .085, .03), .10, .9, 'silver', dir=(.2, 1, -.45), wd=(.3, 0, 1), n=11, tip=.4)), gear=[hat('cone', 'straw', .36)]), 'sw_crane', 'sw'); BK['ron'] = RON
# ── позы ──
SIT = P_(NB, z=-.66, x=-.10, lean=6, head=(10, -20), fr=(.36, .06, -6, 0, -.16), fl=(.14, .05, -6, 0, .14), kr=(.5, 1, -.9), kl=(.5, 1, .9))
def play(p):
    """сидит, цитра на коленях: правая щиплет, левая прижимает струны"""
    a = S_(p * TAU); b = S_(p * 2 * TAU); return P_(SIT, lean=11 + 1.5 * a, tw=4 * a, head=(16 + 3 * a, -16 + 6 * S_(p * TAU + 1)), hr=(.30 + .06 * b, -.25 + .05 * abs(b), -.10), hl=(.42 - .05 * a, -.24 + .02 * C_(p * 2 * TAU), .16), cr=.35, cl=.4, er=(-.4, -.7, -.7), el=(-.4, -.7, .7))
def listen(p): b = S_(p * TAU); return P_(SIT, lean=6 + b, head=(-2 + 2 * b, -30), hr=(.30, -.24, -.10), hl=(.40, -.24, .16), cr=.4, cl=.4, er=(-.4, -.7, -.7), el=(-.4, -.7, .7))
def birdi(p): b = S_(p * TAU); return P_(NB, lean=9 + b, head=(4 + 2 * b, -22 + 8 * S_(p * TAU + .8)), hl=(.30, .02 + .012 * b, .20), el=(-.3, -.8, .6), cl=1., hr=(.10, -.36, -.18))
def birdw(p): b = S_(p * TAU); u = max(0, S_(p * TAU - .6)); return P_(NB, lean=4, head=(-16 - 6 * u, -26), hl=(.30, .02 + .012 * b, .20), el=(-.3, -.8, .6), cl=1., hr=(.22 + .06 * u, .20 + .20 * u, -.24), er=(-.4, -.4, -.8), cr=.2)
def woundi(p): b = S_(p * TAU); return P_(NB, z=-.68, x=-.16, lean=-17 + 1.6 * b, tw=8, head=(18 + 4 * b, -14), hr=(.16, -.22 + .01 * b, .02), er=(-.6, -.7, -.5), cr=.7, hl=(-.10, -.50, .30), el=(-.6, -.4, .6), cl=.3, fr=(.62, .05, -30, 0, -.10), fl=(.30, .02, 0, 0, .16), kr=(.4, 1, -.2), kl=(.4, 1, .3))
def freei(p): b = S_(p * TAU); return P_(NB, lean=2 + b, head=(3 - b, -20), hr=(.05, -.46 + .008 * b, -.24), hl=(.10, -.44 + .008 * b, .22))
CLP = dict(he=dict(idle=(listen, 3.2, 8), work=(play, 1.92, 12)), bird=dict(idle=(birdi, 2.6, 8), work=(birdw, 2.8, 8)), wound=dict(idle=(woundi, 2.0, 8)), free=dict(idle=(freei, 2.4, 8)))
def zither(o, q, up):
    """цитра на коленях: доска, струны, кобылки"""
    r = Rel(); r.add(bez((-.46, -.045, 1), (-.46, .04, 1), (.0, .062), (.46, .03, 1), (.48, -.05, 1), (.0, -.035), n=6), 'wood', .035, 'round', None, .0); r.add(strip([(-.45, .040), (.0, .060), (.46, .028)], .012), 'goldb', .01, 'round', None, .05); [r.add(strip([(-.40, .008 + i * .012), (.44, -.006 + i * .010)], .005), 'silver', .004, 'flat', None, .06) for i in range(3)]; [r.add(np.array([(x - .012, -.005), (x + .012, -.005), (x, .055)]), 'bone', .02, 'ridge', None, .07) for x in (-.24, -.08, .10, .26)]
    s = r.draw(110, 44, 48, (55, 22), math.radians(-5), 4); z = np.zeros_like(o); over(z, s, int(q[0] - 55), int(q[1] - 22)); over(z, o, 0, 0); return z
def build1(n):
    rec, H_, look, wk, cls = FK[n]; c = Char(rec, H_, look); A = {}
    for k, (f, T, N) in CLP[n].items():
        im, m = c.clip((f, T), [T * i / N for i in range(N)], loop=True, wind=gust); o = []
        for x, q in zip(im, m):
            x = comp(x, q, None)
            if n == 'he': x = zither(x, (148 + 15, 188 - 18), 0)
            o.append(x)
        A[n + '_' + k] = dict(f=o, d=[round(T * 1000 / N)] * N, loop=1, anchor=(148, 188))
    return A
if __name__ == '__main__':
    import sys; from multiprocessing import Pool; a = sys.argv[1] if len(sys.argv) > 1 else ''
    if a in ('', 'folk'):
        A = {}
        with Pool(2) as p:
            for x in p.imap(build1, list(FK)): A.update(x)
        atlas('folk', A, (148, 188), 1024); print(sheet([A[k]['f'][i][70:, 70:-60] for k, i in (('he_idle', 0), ('he_work', 0), ('he_work', 5), ('bird_idle', 0), ('bird_work', 3), ('wound_idle', 0), ('free_idle', 0))], 7, 2)); print(sheet([A[k]['f'][i][110:200, 110:-90] for k, i in (('he_idle', 0), ('he_work', 0), ('he_work', 3), ('he_work', 6), ('wound_idle', 0), ('bird_work', 3))], 6, 5, path='/tmp/sheet2.png'))
    if a in ('', 'face'):
        from tome import bust
        E = {k: dict(f=[bust(*FK[k][:3], ppm=196 * 1.84 / FK[k][1])], anchor=(0, 0)) for k in FK}; E['ron'] = dict(f=[bust(*RON[:3], ppm=196 * 1.84 / RON[1] * .92)], anchor=(0, 0)); E['bro'] = dict(f=[bust(*LK['soldier'][:3], ppm=196 * 1.84 / 1.80 * .94)], anchor=(0, 0)); atlas('ffolk', E, (0, 0), 512); print(sheet([E[k]['f'][0] for k in E], 5, 3))
    if a in ('', 'ron'): A = bbuild('ron'); print(sheet([A[k]['f'][i][70:, 100:-90] for k, i in (('idle', 0), ('walk', 2), ('atk', 2), ('atk3', 3), ('cast', 3), ('hurt', 1))], 6, 1))
