# Следующий заход хозяина: его путь, игра идёт сама, как на телефоне. Кадры складываются в /tmp/ss_*.png
import os as _o; HERE = _o.path.dirname(_o.path.abspath(__file__)); WEB = _o.environ.get('WWW') or _o.path.dirname(_o.path.dirname(HERE)); OUT = _o.environ.get('OUT', '/tmp/mogila'); _o.makedirs(OUT, exist_ok=True); CHROME = _o.environ.get('CHROME') or next((q for q in ('/usr/bin/google-chrome', '/usr/bin/chromium') if _o.path.exists(q)), None)
import subprocess, time, json, os, sys
from playwright.sync_api import sync_playwright
port = 8950 + os.getpid() % 40; srv = subprocess.Popen(['python3', '-m', 'http.server', str(port), '-d', WEB], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(.8)
sv = open(HERE + '/saves/p22.json').read(); os.system('rm -f /tmp/ss_*.png')
try:
  with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME, args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    c = b.new_context(viewport={'width': 932, 'height': 430}, device_scale_factor=1, has_touch=True, is_mobile=True, user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/27.2 Mobile/15E148 Safari/604.1')
    key = 'mogila-1'
    c.add_init_script("try{if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('mogila-noacc','1');localStorage.setItem(%s,%s)}}catch{}" % (json.dumps(key), json.dumps(sv)))
    g = c.new_page(); er = []; g.on('pageerror', lambda e: er.append(str(e)[:200])); g.goto(f'http://localhost:{port}/index.html?dev=1'); g.wait_for_selector('#boot.rdy', timeout=90000); time.sleep(1)
    n = [0]
    def shot(t): g.screenshot(path=f'/tmp/ss_{n[0]:02d}.png'); print(n[0], t, g.evaluate("()=>{const U=__g.g.ui,H=__g.g.hero,S=__g.ST.S;const v=[...document.querySelectorAll('#app > *')].filter(e=>e.offsetParent!==null||getComputedStyle(e).position==='fixed').filter(e=>!e.hidden).map(e=>e.id).filter(i=>i&&!['stage','hud','toast','place','tip','app'].includes(i)).join(',');return [S.realm,S.lvl,Math.round(H.x/16),H.st,U.paused,!!U.tl,v,document.querySelector('#toast').innerText.slice(0,60)].join(' | ')}")); n[0] += 1
    shot('заставка'); g.tap('#boot .start')
    for i in range(int(sys.argv[1]) if len(sys.argv) > 1 else 12): time.sleep(1.5); shot(f'{(i + 1) * 1.5:.0f} с')
    exec(open(sys.argv[2]).read()) if len(sys.argv) > 2 else None
    print('ошибки', er)
    b.close()
finally: srv.kill()
