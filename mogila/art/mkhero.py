from hero import *; from anim import *; from pack import *
import sys
def durs(ts, loop, T): return [round(((ts[i + 1] if i + 1 < len(ts) else (T if loop else ts[i] + (ts[i] - ts[i - 1] if i else .1))) - ts[i]) * 1000) for i in range(len(ts))]
def build(c, name, sets=('com', 'sw', 'hv', 'sp', 'du')):
    A = {}
    for s in sets:
        for n, (cl, ts, kw) in CL[s].items():
            f, m = c.clip(cl, ts, **{**dict(wind=(-1, 0, 0)), **kw}); T = cl[1] if callable(cl[0]) else cl[-1][0]; A[n if s == 'com' else s + '_' + n] = dict(f=f, m=m, d=durs(ts, kw.get('loop'), T), loop=kw.get('loop', 0), two=s == 'du')
    atlas(name, A, (88, 124), 1024)
if __name__ == '__main__': build(Char(REC, 1.84, HERO), 'hero')
