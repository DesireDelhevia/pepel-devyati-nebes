# Сохранение: автоматическое, при сворачивании, место, открытый тайник, перенос строкой, сброс
import os as _o; HERE = _o.path.dirname(_o.path.abspath(__file__)); WEB = _o.environ.get('WWW') or _o.path.dirname(_o.path.dirname(HERE)); OUT = _o.environ.get('OUT', '/tmp/mogila'); _o.makedirs(OUT, exist_ok=True); CHROME = _o.environ.get('CHROME') or next((q for q in ('/usr/bin/google-chrome', '/usr/bin/chromium') if _o.path.exists(q)), None)
import subprocess, time, os, json
from playwright.sync_api import sync_playwright
port = 8600 + os.getpid() % 90; srv = subprocess.Popen(['python3', '-m', 'http.server', str(port), '-d', WEB], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(.8)
try:
  with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME, args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    c = b.new_context(viewport={'width': 932, 'height': 430}, device_scale_factor=2, has_touch=True, is_mobile=True); pg = c.new_page()
    pg.on('console', lambda m: m.type in ('error', 'warning') and 'GL Driver' not in m.text and print(m.type, m.text[:300])); pg.on('pageerror', lambda e: print('ERR', str(e)[:300]))
    def start(new=0):
      pg.wait_for_selector('#boot.rdy', timeout=60000); t = pg.inner_text('#boot .start'); pg.tap('#boot')
      if new: time.sleep(1.2); pg.tap('#comic .skp')
      time.sleep(1.5); return t
    st = lambda: pg.evaluate("()=>{const G=__g.g,S=__g.ST.S,H=G.hero;return {ур:S.lvl,сер:S.silver,поб:S.kills,x:Math.round(H.x/16),y:Math.round(H.y/16),at:S.at,pos:S.pos,задание:S.q,тайники:Object.keys(S.secrets)}}")
    pg.goto(f'http://localhost:{port}/index.html?dev=1'); print(start(1), st())
    pg.evaluate("()=>{const G=__g.g,ST=__g.ST;ST.S.silver=123;ST.S.kills=5;ST.S.secrets.crypt=1;G.hero.place(1290*16,__g.WD.gy(1290));G.hero.inv=99;}"); time.sleep(8); print('в памяти через 8 с', pg.evaluate("()=>{const o=JSON.parse(localStorage.getItem('mogila-1'));return [o.silver,o.kills,o.at,Object.keys(o.secrets)]}"))
    pg.evaluate("()=>{const G=__g.g,ST=__g.ST;ST.S.silver=456;}"); pg.reload(); print(start(), st())
    print('стена тайника', pg.evaluate("()=>{const W=__g.WD,s=W.secrets.find(s=>s.id==='crypt');return [0,1,2,3,4,5].map(j=>W.get(s.wx,s.y-j))}"))
    line = pg.evaluate("()=>__g.ST.pack()"); print('строка', len(line))
    pg.evaluate("()=>{__g.ST.S.silver=9999;__g.g.keep();}")
    pg.on('dialog', lambda d: d.accept(line)); pg.evaluate("()=>__g.g.ui.menu.open('opts')"); time.sleep(.6); pg.evaluate("()=>[...document.querySelectorAll('#ui button')].find(b=>/Вставить/.test(b.textContent)).click()"); time.sleep(1.5); print('после вставки', start(), st())
    pg.evaluate("()=>__g.g.ui.menu.open('opts')"); time.sleep(.6)
    for _ in range(2): pg.evaluate("()=>[...document.querySelectorAll('#ui button')].find(b=>/заново|Точно/.test(b.textContent)).click()"); time.sleep(.4)
    time.sleep(1.5); print('после сброса', start(1), st()); b.close()
finally: srv.kill()
