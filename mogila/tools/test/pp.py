import os as _o; HERE = _o.path.dirname(_o.path.abspath(__file__)); WEB = _o.environ.get('WWW') or _o.path.dirname(_o.path.dirname(HERE)); OUT = _o.environ.get('OUT', '/tmp/mogila'); _o.makedirs(OUT, exist_ok=True); CHROME = _o.environ.get('CHROME') or next((q for q in ('/usr/bin/google-chrome', '/usr/bin/chromium') if _o.path.exists(q)), None)
import sys,json,re
for l in sys.stdin:
    m=re.match(r'(.*?) -> (.*) ([\d.]+) с$',l.strip())
    if not m: print(l.strip()[:900]); continue
    print('==',m[1],m[3],'с')
    v=json.loads(m[2])
    if isinstance(v,list):
        for q in v: print('  ',q if isinstance(q,str) else json.dumps(q,ensure_ascii=False))
    else: print('  ',v)
