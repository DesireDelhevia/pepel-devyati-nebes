# Дно под холмом: тело Небесного Демона с девятью клинками в спине. deep.py look|boss|face|hilts
from skins2 import *
from boss import *
import boss, mobs, sys, time, math
from god9 import *
GOD = dict(hair='white', eye='gviol', lapel='crim', inner='voidk', belt='crim', beltz='goldb', collar='voidk', cuff='goldb', glove='dead', boot='plate', bootz=.44, mat={'torso': 'voidk', 'hip': 'voidk', 'uarm': 'voidk', 'larm': 'plate', 'hand': 'dead', 'thigh': 'voidk', 'shin': 'plate', 'foot': 'plate', 'head': 'dead', 'neck': 'dead'},
    paint=seq(cracks('gviol', .90, (0, 1, 4, 7, 8)), hole9()), coat=dict(len=1.02, m='voidk', mb='crim', trim='goldb', tw=.05, flare=.30, open=.30, rag=.60, seed=21), locks=back_locks(17, 1.02, .022, 4, 'white') + bangs(1.05), gear=[horn1(), hilts(), chains9('lowerarm01.L'), chains9('lowerarm01.R')] + shoulders('plate', 'goldb', 1.25), strips=tails9())
# ── тень Безымянного: тот же клинок, только пустой
def voidsw(r):
    r.add(bez((.10, .070, 1), (.50, .105), (.95, .060), (1.34, -.02, 1), (1.02, -.060), (.52, -.080), (.10, -.062, 1), n=9), 'vblade', .030, 'ridge', None, 0., both(edge('gviol', .011), crack('gviol', 7, .18, 1.15, 6, .012)))
    for x, y, l in ((1.42, -.03, .07), (1.54, -.05, .05), (1.63, -.045, .03)): r.add(np.array([(x, y + .02), (x + l, y - .005), (x, y - .025)]), 'vblade', .012, 'ridge', None, .01, edge('gviol', .008))
    r.add(bez((.08, .17, 1), (.14, .09), (.13, 0), (.14, -.09), (.08, -.17, 1), (.02, -.08), (.035, 0), (.02, .08), n=6), 'dkarm', .03, 'smooth', .02, .02); grip(r, m='crim', m2='dkarm'); pom(r, -.21, .036, 'dkarm')
cw('b_void', voidsw)
BK['god'] = (REC, 2.85, GOD, 'b_void', 'sw')
KN = P_(HURT, z=-.52, x=-.02, yaw=60, lean=24, tw=4, head=(34, -4), hr=(.16, -.60, -.30), wa=-78, er=(-.6, -.8, -.4), hl=(.10, -.62, .26), el=(-.6, -.6, .6), cl=.6, fr=(-.52, .02, 80, 0, -.13), fl=(-.40, .02, 80, 0, .10), kr=(1, -.6, 0), kl=(1, -.6, 0))
def kneel(p): b = S_(p * TAU); return P_(KN, lean=24 + 1.6 * b, z=-.52 + .006 * b, head=(34 + 2 * b, -4))
STAND = T_((0, KN), (.35, P_(KN, lean=34, head=(10, -4)), 'io'), (.80, P_(G0, z=-.30, lean=26, head=(-6, -10), hr=(.20, -.46, -.28), wa=-60, fr=(-.34, .02, 60, 0, -.12), fl=(.20, 0, 0, 0, .12)), 'io'), (1.30, P_(G0, z=-.02, lean=-6, tw=-10, head=(14, -12), hr=(.30, -.10, -.40), wa=150, hl=(-.20, -.16, .46), el=(-.8, -.2, .8), cl=.2), 'io'), (1.7, P_(G0, z=-.06, lean=6, head=(0, -14)), 'io'))
SUM = T_((0, G0), (.14, P_(G0, z=-.10, lean=10, tw=16, head=(4, -24), hr=(.18, -.36, -.26), wa=20, hl=(-.34, .30, .10), el=(-.9, .7, .2), cl=1), 'o'), (.26, P_(G0, z=-.02, lean=-10, tw=-16, head=(8, -8), hr=(-.10, -.40, -.32), wa=-120, hl=(.10, .64, .12), el=(-.3, .7, .6), cl=1), 'i'), (.40, P_(G0, z=-.14, x=.08, lean=16, tw=-26, head=(-6, -4), hr=(-.30, -.36, -.30), wa=-150, hl=(.62, .02, .12), el=(-.2, -.7, .5), cl=.2), 'i'), (.66, G0, 'io'))
_bg = boss.bclips
def gbc(cls):
    C = _bg(cls); C['kneel'] = ((kneel, 3.2), [k * .4 for k in range(8)], dict(loop=True, wind=(-.3, 0, .5))); C['stand'] = (STAND, [.10, .35, .60, .85, 1.05, 1.25, 1.50, 1.70], {}); C['pull'] = (SUM, [.07, .14, .20, .26, .33, .40, .52, .66], {}); return C
# ── клинки вынуты: он просто сидит, как сидел когда-то на пиру
FREE = dict(GOD, paint=cracks('gviol', .50, (0, 4, 8)), gear=[horn1()] + shoulders('plate', 'goldb', 1.25), strips={})
def freec():
    def cl(p): b = S_(p * TAU); return P_(KN, z=-.52 + .004 * b, lean=7 + 1.5 * b, tw=2, head=(10 + 2.4 * b, -8), hr=(.21, -.44, -.17), wa=None, er=(-.5, -.8, -.45), hl=(.21, -.44, .19), el=(-.5, -.8, .45), cr=.3, cl=.3)
    c = Char(REC, 2.85, FREE); f, m = c.clip((cl, 3.6), [k * .45 for k in range(8)], sc=SCB, loop=True, wind=(-.25, 0, .4)); o = []
    for im in f: q = np.zeros((im.shape[0] + 90, im.shape[1] + 180, 4), np.uint8); over(q, im, 90, 90); o.append(q)
    return dict(free=dict(f=o, d=[450] * 8, loop=1, anchor=(150 + 90, 214 + 90)))
if __name__ == '__main__':
    boss.bclips = gbc; t = time.time(); k = sys.argv[1] if len(sys.argv) > 1 else 'look'
    if k == 'look':
        rec, H_, lk, wk, cls = BK['god']; c = Char(rec, H_, lk); wr = rel(wk); C = gbc(cls); L = []
        for q, i in (('kneel', 0), ('idle', 0), ('walk', 2), ('atk', 3), ('atk4', 3), ('pull', 4)): cl, ts, kw = C[q]; f, m = c.clip(cl, ts[:i + 1], sc=SCB, **{**dict(wind=(-1, 0, 0)), **{a: b for a, b in kw.items() if a != 'loop'}}); L.append(compb(f[i], m[i], wr, None, H_ / 1.84 * .92))
        L = [i[40:, 60:-60] for i in L]; print(sheet(L, 3, 3), round(time.time() - t, 1))
    if k == 'boss':
        A = boss.bbuild('god'); print(sheet([A[q]['f'][i][40:, 60:-60] for q, i in (('kneel', 0), ('stand', 4), ('idle', 0), ('walk', 2), ('atk', 2), ('atk2', 3), ('atk3', 3), ('atk4', 3), ('cast', 3), ('palm', 3), ('pull', 4), ('dash', 1), ('hurt', 0), ('die', 5))], 5, 1), round(time.time() - t, 1))
    if k == 'free': A = freec(); atlas('b_free', A, (240, 304), 512); print(sheet([A['free']['f'][i][60:, 60:-60] for i in (0, 2, 4, 6)], 4, 3), round(time.time() - t, 1))
    if k == 'face':
        from skins import bust
        P = [bust(REC, H_, GOD, ppm=p) for H_ in (2.85,) for p in (196 * 1.84 / H_ * .96,)]; atlas('fgod', dict(god=dict(f=[P[0]], anchor=(0, 0))), (0, 0), 256); print(sheet(P, 1, 4))
