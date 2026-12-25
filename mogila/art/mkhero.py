from hero import *; from anim import *; import anim2; from pack import *
import sys, time
def durs(ts, loop, T): return [round(((ts[i + 1] if i + 1 < len(ts) else (T if loop else ts[i] + (ts[i] - ts[i - 1] if i else .1))) - ts[i]) * 1000) for i in range(len(ts))]
def frames(c, sets=('com', 'sw', 'hv', 'sp', 'du'), only=None, post=None):
    A = {}
    for s in sets:
        for n, (cl, ts, kw) in CL[s].items():
            nm = n if s == 'com' else s + '_' + n
            if only and nm not in only: continue
            f, m = c.clip(cl, ts, **{**dict(wind=(-1, 0, 0)), **kw}); T = cl[1] if callable(cl[0]) else cl[-1][0]; A[nm] = dict(f=[post(i) for i in f] if post else f, m=m, d=durs(ts, kw.get('loop'), T), loop=kw.get('loop', 0), two=1)
    return A
def build(c, name, sets=('com', 'sw', 'hv', 'sp', 'du'), post=None): t = time.time(); A = frames(c, sets, None, post); atlas(name, A, (88, 124), 1024); print(name, round(time.time() - t), 'с'); return A
if __name__ == '__main__':
    if len(sys.argv) > 1:
        A = frames(Char(REC, 1.84, HERO), only=sys.argv[1].split(',')); L = []; w = max(len(a['f']) for a in A.values())
        for k, a in A.items(): L += a['f'] + [np.zeros_like(a['f'][0])] * (w - len(a['f']))
        print(sheet(L, w, 1), list(A))
    else: build(Char(REC, 1.84, HERO), 'hero')
