import os as _o; HERE = _o.path.dirname(_o.path.abspath(__file__)); WEB = _o.environ.get('WWW') or _o.path.dirname(_o.path.dirname(HERE)); OUT = _o.environ.get('OUT', '/tmp/mogila'); _o.makedirs(OUT, exist_ok=True); CHROME = _o.environ.get('CHROME') or next((q for q in ('/usr/bin/google-chrome', '/usr/bin/chromium') if _o.path.exists(q)), None)
import sys,cv2,numpy as np
# mon.py ширина кадр кадр ... -> /tmp/m.png (по 2 в ряд)
w=int(sys.argv[1]); c=int(sys.argv[2]); L=[]
for n in sys.argv[3:]:
    im=cv2.imread(OUT + f'/{n}.png'); L.append(cv2.resize(im,(w,int(im.shape[0]*w/im.shape[1])),interpolation=cv2.INTER_AREA))
h=max(i.shape[0] for i in L); R=[]
for k in range(0,len(L),c):
    r=[cv2.copyMakeBorder(i,0,h-i.shape[0]+6,0,6,cv2.BORDER_CONSTANT) for i in L[k:k+c]]; r+=[np.zeros_like(r[0])]*(c-len(r)); R.append(np.hstack(r))
cv2.imwrite('/tmp/m.png',np.vstack(R))
