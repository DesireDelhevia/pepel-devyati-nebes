# Сборка реалистичных тел из открытых данных MakeHuman (CC0)
import json, numpy as np, os
# git clone --depth 1 https://github.com/makehumancommunity/makehuman ~/makehuman   (или путь к папке data в переменной MH)
D=os.environ.get('MH') or os.path.expanduser('~/makehuman/makehuman/data')
def load_base():
    V=[];UV=[];F=[];FT=[];G=[];g=''
    for l in open(D+'/3dobjs/base.obj'):
        p=l.split()
        if not p: continue
        if p[0]=='v': V.append([float(x) for x in p[1:4]])
        elif p[0]=='vt': UV.append([float(x) for x in p[1:3]])
        elif p[0]=='g': g=p[1]
        elif p[0]=='f':
            q=[tuple(int(x) if x else 0 for x in t.split('/'))[:2] for t in p[1:]]
            F.append([a[0]-1 for a in q]);FT.append([a[1]-1 for a in q]);G.append(g)
    return np.array(V),np.array(UV),F,FT,np.array(G)
V0,UV,F,FT,G=load_base()
def target(name):
    d=np.zeros_like(V0)
    for l in open(f'{D}/targets/{name}.target'):
        if l[0]=='#' or not l.strip(): continue
        p=l.split(); d[int(p[0])]=[float(x) for x in p[1:4]]
    return d
_c={}
def T(n):
    if n not in _c: _c[n]=target(n)
    return _c[n]
SK=json.load(open(D+'/rigs/default.mhskel')); W=json.load(open(D+'/rigs/default_weights.mhw'))['weights']
def joints(V): return {k:V[v].mean(0) for k,v in SK['joints'].items()}
def compose(rec):
    V=V0.copy()
    for n,w in rec.items():
        if n.startswith('*'):   # симметричные l-/r-
            f,b=n[1:].split('/')
            for s in 'lr': V=V+w*T(f'{f}/{s}-{b}')
        else: V=V+w*T(n)
    return V
def mm(g,age='young',mus=0.5,wt=0.5,race=None,ideal=.8,tall=.3):
    """макро-пропорции: mus,wt в 0..1 (0.5 — среднее)"""
    r={}
    def tri(x): return {'min':max(0,1-2*x),'average':1-abs(2*x-1),'max':max(0,2*x-1)}
    for a,wa in tri(mus).items():
        for b,wb in tri(wt).items():
            if wa*wb<=0: continue
            r[f'macrodetails/universal-{g}-{age}-{a}muscle-{b}weight']=wa*wb
            for nm,w in ((f'macrodetails/proportions/{g}-{age}-{a}muscle-{b}weight-idealproportions',ideal),(f'macrodetails/height/{g}-{age}-{a}muscle-{b}weight-{"max" if tall>0 else "min"}height',abs(tall))):
                if w and os.path.exists(f'{D}/targets/{nm}.target'): r[nm]=r.get(nm,0)+w*wa*wb
    for k,w in (race or {'asian':1}).items(): r[f'macrodetails/{k}-{g}-{age}']=w
    return r
