# WebKitGTK (движок Safari) через WebDriver: wk.py шаги.py  — внутри шага доступны js(код), shot(имя), tap(селектор), sleep
import os as _o; HERE = _o.path.dirname(_o.path.abspath(__file__)); WEB = _o.environ.get('WWW') or _o.path.dirname(_o.path.dirname(HERE)); OUT = _o.environ.get('OUT', '/tmp/mogila'); _o.makedirs(OUT, exist_ok=True); CHROME = _o.environ.get('CHROME') or next((q for q in ('/usr/bin/google-chrome', '/usr/bin/chromium') if _o.path.exists(q)), None)
import subprocess, time, os, json, sys, base64, urllib.request
port = 8700 + os.getpid() % 90; dp = 4500 + os.getpid() % 90; disp = f':{70 + os.getpid() % 20}'; WWW = WEB
env = dict(os.environ, DISPLAY=disp, LIBGL_ALWAYS_SOFTWARE='1', WEBKIT_DISABLE_SANDBOX_THIS_IS_DANGEROUS='1', NO_AT_BRIDGE='1', GDK_BACKEND='x11'); [env.pop(k, None) for k in ('HTTP_PROXY', 'HTTPS_PROXY', 'http_proxy', 'https_proxy')]
P = [subprocess.Popen(['Xvfb', disp, '-screen', '0', '1400x1000x24', '+extension', 'GLX'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL), subprocess.Popen(['python3', '-m', 'http.server', str(port), '-d', WWW], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)]; time.sleep(1); P.append(subprocess.Popen(['dbus-run-session', '--', 'WebKitWebDriver', f'--port={dp}'], env=env, stdout=open('/tmp/wk.log', 'w'), stderr=subprocess.STDOUT)); time.sleep(1.5)
op = urllib.request.build_opener(urllib.request.ProxyHandler({}))
def rq(m, u, b=None):
    r = urllib.request.Request(f'http://127.0.0.1:{dp}{u}', method=m, data=None if b is None else json.dumps(b).encode(), headers={'Content-Type': 'application/json'})
    try: return json.loads(op.open(r, timeout=120).read())['value']
    except urllib.error.HTTPError as e: raise SystemExit('WebDriver: ' + e.read().decode()[:600])
sid = None
try:
    s = rq('POST', '/session', {'capabilities': {'alwaysMatch': {'webkitgtk:browserOptions': {'binary': '/usr/lib/x86_64-linux-gnu/webkit2gtk-4.1/MiniBrowser', 'args': ['--automation']}}}}); sid = s['sessionId']; S = f'/session/{sid}'; print('браузер', s['capabilities'].get('browserName'), s['capabilities'].get('browserVersion'))
    rq('POST', S + '/timeouts', {'script': 90000, 'pageLoad': 90000})
    def js(c, *a): return rq('POST', S + '/execute/async', {'script': 'const done=arguments[arguments.length-1];(async()=>{' + c + '})().then(done,e=>done("ОШИБКА "+e+" "+(e&&e.stack||"").slice(0,400)));', 'args': list(a)})
    def shot(n): open(OUT + f'/{n}.png', 'wb').write(base64.b64decode(rq('GET', S + '/screenshot')))
    def go(q=''): rq('POST', S + '/url', {'url': f'http://localhost:{port}/index.html?dev=1' + q})
    def size(w, h): return rq('POST', S + '/window/rect', {'width': w, 'height': h, 'x': 0, 'y': 0})
    def tap(sel):
        e = rq('POST', S + '/element', {'using': 'css selector', 'value': sel}); rq('POST', S + f'/element/{list(e.values())[0]}/click', {})
    def keys(sel, t):
        e = rq('POST', S + '/element', {'using': 'css selector', 'value': sel}); rq('POST', S + f'/element/{list(e.values())[0]}/value', {'text': t})
    sleep = time.sleep; exec(open(sys.argv[1]).read())
finally:
    if sid:
        try: rq('DELETE', S)
        except BaseException as e: print('закрытие', str(e)[:200])
    for p in reversed(P): p.kill()
    subprocess.run(['pkill', '-f', 'webkit2gtk-4.1/MiniBrowser']); 
