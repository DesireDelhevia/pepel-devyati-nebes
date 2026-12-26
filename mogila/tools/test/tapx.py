# Настоящими касаниями: сумка, крестик, закладка, ячейка, сумка... лёжа, стоя и после поворота на ходу
import os as _o; HERE = _o.path.dirname(_o.path.abspath(__file__)); WEB = _o.environ.get('WWW') or _o.path.dirname(_o.path.dirname(HERE)); OUT = _o.environ.get('OUT', '/tmp/mogila'); _o.makedirs(OUT, exist_ok=True); CHROME = _o.environ.get('CHROME') or next((q for q in ('/usr/bin/google-chrome', '/usr/bin/chromium') if _o.path.exists(q)), None)
import subprocess, time, os, json
from playwright.sync_api import sync_playwright
port = 8400 + os.getpid() % 90; srv = subprocess.Popen(['python3', '-m', 'http.server', str(port), '-d', WEB], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(.8)
SV = json.load(open(HERE + '/saves/p22.json'))
try:
  with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME, args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    c = b.new_context(viewport={'width': 430, 'height': 932}, device_scale_factor=3, has_touch=True, is_mobile=True, user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1'); c.add_init_script("try{localStorage.setItem('mogila-noacc','1');if(!localStorage.getItem('mogila-1'))localStorage.setItem('mogila-1'," + json.dumps(json.dumps(SV)) + ")}catch{}"); pg = c.new_page(); cdp = c.new_cdp_session(pg); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    cdp.send('Emulation.setSafeAreaInsetsOverride', {'insets': dict(top=59, bottom=34, left=0, right=0)}); pg.goto(f'http://localhost:{port}/index.html?dev=1'); pg.wait_for_selector('#boot.rdy', timeout=60000); time.sleep(.6); pg.tap('#boot .start'); time.sleep(3.4)
    pg.evaluate("()=>{const U=__g.g.ui;for(let i=0;i<60&&U.tl;i++){if(U.tl.A)U.answer(1);else U.next();}}"); time.sleep(.5)
    pt = lambda sel: pg.evaluate("s=>{const b=document.querySelector(s).getBoundingClientRect();return [b.left+b.width/2,b.top+b.height/2]}", sel)
    on = lambda: pg.evaluate("()=>{const g=__g.g;g.hero.hp=9e9;return [g.ui.menu.on,g.ui.menu.tab,g.ui.paused]}")
    def tap(sel, dx=0, dy=0):
      x, y = pt(sel); cdp.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': [{'x': x, 'y': y, 'id': 1}]}); time.sleep(.03)
      if dx or dy: cdp.send('Input.dispatchTouchEvent', {'type': 'touchMove', 'touchPoints': [{'x': x + dx, 'y': y + dy, 'id': 1}]}); time.sleep(.03)
      cdp.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []}); time.sleep(.12)
    bad = 0
    def run(nm):
      global bad
      for i in range(6):
        on(); tap('#tr [data-m=bag]'); time.sleep(.35); a = on()
        if not a[0]: bad += 1; print(nm, i, 'сумка не открылась или сразу закрылась', a)
        if i % 2: tap('#ui nav button:nth-child(5)'); a = on(); bad += a[1] != 'hero'; tap('#ui nav button:nth-child(1)', 3, 2); a = on(); bad += a[1] != 'blades'; time.sleep(.1); w0 = pg.evaluate("()=>__g.g.ui.menu.sel.w"); tap('#ui .cell:nth-child(%d)' % (3 + i % 3)); w1 = pg.evaluate("()=>__g.g.ui.menu.sel.w"); bad += w1 == w0; print('  ', nm, 'ячейка', w0, '→', w1) if w1 == w0 else None
        tap('#ui .x', *((0, 0), (5, 4), (-9, 12))[i % 3]); a = on()
        if a[0]: bad += 1; print(nm, i, 'окно не закрылось', a)
        time.sleep(.3); a = on()
        if a[0] or a[2]: bad += 1; print(nm, i, 'после закрытия', a)
    run('стоя')
    cdp.send('Emulation.setSafeAreaInsetsOverride', {'insets': dict(top=0, bottom=21, left=59, right=59)}); pg.set_viewport_size({'width': 932, 'height': 430}); time.sleep(1); print('повернул:', pg.evaluate("()=>document.querySelector('#app').className||'лёжа'")); run('лёжа')
    # быстрое двойное касание сумки не должно открыть и сразу закрыть
    on(); tap('#tr [data-m=bag]'); x, y = pt('#ui .x'); print('после быстрых касаний сумки окно открыто:', on()[0]); time.sleep(.3); tap('#ui .x'); print('ошибок', bad, errs); c.close(); b.close()
finally: srv.kill()
