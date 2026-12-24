# Прошлые сторожа: шесть прежних жизней героя. Призрачные цвета, но красный шарф у всех один и тот же
from boss import *
import boss
SC = {k: HERO['strips'][k] for k in ('sc1', 'sc2')}
def scarf(L=1., w=1.): return {k: dict(v, len=v['len'] * L, w=v['w'] * w) for k, v in SC.items()}
PK = {}
PK['old'] = (OM, 1.70, dict(hair='white', eye='gblue', lapel='wrap', inner='wrap', belt='red', beltz='leather', collar='ash', wrap='wrap', wrap2='ash', mat={'torso': 'ash', 'hip': 'ash', 'uarm': 'ash', 'larm': 'wrap', 'thigh': 'ash', 'shin': 'wrap', 'foot': 'leather'}, coat=dict(len=.80, m='ash', mb='cinder' if 'cinder' in ID else 'leather', trim='wrap', tw=.06, flare=.14, open=.26, rag=.35, seed=4), locks=back_locks(7, .30, .018, 4, 'white') + beard('white', .36, .055), strips=scarf(), gear=[hat('cone', 'straw', .26), scarf_ring]), 'sp_guard', 'sp')
PK['sol'] = (M1, 1.86, dict(hair='hair', eye='gblue', lapel='ash', inner='leather', belt='red', beltz='steel', collar='ash', cuff='steel', boot='leather', mat={'torso': 'steel', 'hip': 'leather', 'uarm': 'ash', 'larm': 'steel', 'thigh': 'ash', 'shin': 'steel', 'foot': 'leather'}, coat=dict(len=.52, m='ash', mb='leather', trim='steel', tw=.05, flare=.12, open=.40, rag=.50, seed=9), locks=short(), strips=scarf(), gear=[hat('helm', 'steel', tr='red'), scarf_ring] + shoulders('steel', 'ash', 1.15)), 'sw_rust', 'sw')
PK['thi'] = (MT, 1.74, dict(hair='hair', eye='gblue', belt='red', beltz='leather', collar='night', cuff='leather', wrap='wrap', wrap2='night', glove='leather', mat={'torso': 'night', 'hip': 'night', 'uarm': 'night', 'larm': 'leather', 'thigh': 'night', 'shin': 'wrap', 'foot': 'leather'}, paint=facep('night', -.12, -.022), locks=bangs(.6), coat=dict(len=.34, m='night', mb='ash', flare=.12, open=.5, rag=.25), strips=scarf(1.25), gear=[hat('hood', 'night'), scarf_ring]), 'du_short', 'du')
PK['poe'] = (REC, 1.82, dict(hair='hair', eye='gblue', lapel='blue', inner='white', belt='red', beltz='gold', collar='white', mat={'torso': 'white', 'hip': 'white', 'uarm': 'white', 'larm': 'white', 'thigh': 'white', 'shin': 'white', 'foot': 'leather'}, coat=dict(len=.96, m='white', mb='blue', trim='blue', tw=.08, flare=.24, open=.26), sleeves=dict(sl=dict(d='L', r=.18, m='white', mb='blue', trim='blue'), sr=dict(d='R', r=.18, m='white', mb='blue', trim='blue')), locks=back_locks(13, .70, .021, 2) + bangs() + topknot(), strips=scarf(), gear=[scarf_ring]), 'sw_crane', 'sw')
PK['but'] = (MB, 2.05, dict(bald=1, eye='gblue', belt='leather', beltz='leather', cuff='leather', wrap='wrap', wrap2='leather', boot='leather', mat={'torso': 'skin', 'hip': 'leather', 'uarm': 'skin', 'larm': 'wrap', 'thigh': 'ash', 'shin': 'leather', 'foot': 'leather'}, paint=lambda s, c, fg, M: M.__setitem__((fg == 2) & (c[:, 1] < .0) & (np.abs(c[:, 0]) < .17), ID['wrap']), coat=dict(len=.56, m='wrap', mb='wrap', flare=.12, open=.0, rag=.12), locks=beard('hair', .11, .07), strips=scarf(.9, 1.15), gear=[hat('band', 'red', z=.066), scarf_ring]), 'hv_cleaver', 'hv')
PK['boy'] = (LK['mouse'][0], 1.36, dict(hair='hair', eye='gblue', headk=1.22, lapel='red', inner='wrap', belt='red', wrap='wrap', wrap2='ash', collar='robe', mat={'torso': 'robe', 'hip': 'robe', 'uarm': 'robe', 'larm': 'wrap', 'thigh': 'ash', 'shin': 'wrap', 'foot': 'leather'}, coat=dict(len=.44, m='robe', mb='ash', trim='red', tw=.07, flare=.14, open=.34, rag=.15), locks=short() + bangs(.7), strips=scarf(.95), gear=[scarf_ring]), 'sw_reed', 'sw')
GP = np.array([hexc(c) for c in '#0c1434 #1a2f62 #2f5a96 #5a98c8 #9cd4ea #ecffff'.split()], float)
def ghost(im, foot=None):
    """призрак: всё в холодную лестницу, шарф и пояс остаются красными, ступни растворяются"""
    o = im.copy(); c = im[..., :3].astype(float); l = (c @ [.30, .56, .14]) / 255; h, w = l.shape; r, g, b = c[..., 0], c[..., 1], c[..., 2]; red = (r > 1.7 * g) & (r > 1.6 * b) & (r > 70); q = np.clip((np.clip(l * 1.25 + .06, 0, 1) * 5 + (bay(h, w) - .5) * .5), 0, 5); i = np.round(q).astype(int); o[..., :3] = GP[i]; o[red, :3] = np.clip(c[red] * 1.1 + [24, 0, 8], 0, 255)
    if foot is not None: yy = np.arange(h)[:, None]; k = np.clip((foot - yy) / 15, 0, 1); o[..., 3] = np.where((im[..., 3] > 0) & (bay(h, w) < .22 + k * .9), 255, 0)
    return o
def pbuild(name):
    rec, H_, look, wk, cls = PK[name]; c = Char(rec, H_, look); wr = rel(wk); A = {}; sc_ = H_ / 1.84 * .92; C = bclips(cls)
    if name == 'boy': C = {'idle': C['idle']}
    for n, (cl, ts, kw) in C.items():
        f, m = c.clip(cl, ts, sc=SCB, **{**dict(wind=(-1.4, .2, .3)), **kw}); T = cl[1] if callable(cl[0]) else cl[-1][0]; d = [round(((ts[i + 1] if i + 1 < len(ts) else (T if kw.get('loop') else ts[i] + .10)) - ts[i]) * 1000) for i in range(len(ts))]
        A[n] = dict(f=[ghost(compb(im, q, wr, wr if cls == 'du' else None, sc_), 214 + 90) for im, q in zip(f, m)], d=d, loop=int(kw.get('loop', 0) and n not in ('atk3', 'atk4')), anchor=(150 + 90, 214 + 90))
    atlas('b_' + name, A, (240, 304), 1024); return A
if __name__ == '__main__':
    import sys; from multiprocessing import Pool; sel = sys.argv[1].split(',') if len(sys.argv) > 1 else list(PK); L = []
    with Pool(2) as p:
        for n, A in zip(sel, p.imap(pbuild, sel)): L += [A['idle']['f'][0]] + ([A['atk']['f'][min(3, len(A['atk']['f']) - 1)], A['cast']['f'][3]] if 'atk' in A else [])
    print(sheet([i[70:, 100:-90] for i in L], 6, 1))
    if len(sys.argv) < 2 or 'face' in sys.argv:
        from tome import bust
        atlas('fpast', {k: dict(f=[ghost(bust(*PK[k][:3], ppm=196 * 1.84 / PK[k][1] * (.9 if k == 'boy' else 1.)))], anchor=(0, 0)) for k in PK}, (0, 0), 512)
