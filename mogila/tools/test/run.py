# run.py шаги.txt [WxH] — прогон в Chrome с тачем и плотностью 3, как на iPhone 15 Pro Max
import os as _o; HERE = _o.path.dirname(_o.path.abspath(__file__)); WEB = _o.environ.get('WWW') or _o.path.dirname(_o.path.dirname(HERE)); OUT = _o.environ.get('OUT', '/tmp/mogila'); _o.makedirs(OUT, exist_ok=True); CHROME = _o.environ.get('CHROME') or next((q for q in ('/usr/bin/google-chrome', '/usr/bin/chromium') if _o.path.exists(q)), None)
import sys, subprocess, time, json, os, re
from playwright.sync_api import sync_playwright
W, H = (int(x) for x in (sys.argv[2] if len(sys.argv) > 2 else '932x430').split('x')); port = 8791 + os.getpid() % 200
srv = subprocess.Popen(['python3', '-m', 'http.server', str(port), '-d', WEB], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(.8)
try:
  with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME, args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    c = b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=3, has_touch=True, is_mobile=True, user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1'); c.add_init_script("try{localStorage.setItem('mogila-noacc','1')}catch{}"); os.environ.get('SAVE') and c.add_init_script("try{if(!localStorage.getItem('mogila-1'))localStorage.setItem('mogila-1'," + json.dumps(json.dumps(json.load(open(HERE + '/saves/' + os.environ['SAVE'] + '.json')))) + ")}catch{}"); pg = c.new_page()
    pg.on('console', lambda m: 'GL Driver' in m.text or print(m.type, m.text[:400])); pg.on('pageerror', lambda e: print('ERR', str(e)[:600], (e.stack or '')[:700])); pg.on('response', lambda r: r.status >= 400 and print(r.status, r.url))
    pg.goto(f'http://localhost:{port}/index.html?dev=1' + os.environ.get('QS', '')); pg.wait_for_function('window.__g', timeout=90000)
    pg.evaluate("""()=>{const G=__g.g, sys=G.sys.game; sys.loop.stop(); let n=performance.now(); window.step=(s,dt=1/60)=>{const R=sys.renderer, r=R.render, pr=R.preRender, po=R.postRender; for(let t=0;t<s-1e-6;t+=dt){n+=dt*1000; const last=t+dt>=s-1e-6; if(last) sys.step(n,dt*1000); else {G.sys.step(n,dt*1000);} } }; window.inp=o=>Object.assign(__g.g.ui.inp,o); window.wait=ms=>new Promise(r=>setTimeout(r,ms)); window.prep=async()=>{ const q=s=>document.querySelector(s); for(let i=0;i<100&&!q('#boot.rdy');i++) await wait(50); q('#boot')?.click(); for(let i=0;i<60;i++){ await wait(50); const c=q('#comic .skp'); if(c){ c.click(); break; } if(!q('#boot')) break; } await wait(750); __g.ST.S.tut=9; q('#tip').classList.remove('on'); document.querySelectorAll('.hl').forEach(e=>e.classList.remove('hl')); return !__g.g.ui.paused; }; window.go=(x,y)=>{const G=__g.g,H=G.hero;H.place(x*16,y===undefined?__g.WD.gy(x):y*16);G.cx=H.x-350;G.cy=H.y-232;}; window.visit=async(x,y,s=1.2)=>{go(x,y);step(.1);await wait(900);step(s);await wait(200);}; }""")
    for s in open(sys.argv[1]).read().split('\n---\n'):
      name, _, code = s.partition('\n'); code = re.sub(r"import\('(/js/\w+\.js)'\)", r"import('\1?v='+window.VER)", code);  # та же копия модуля, что и в игре
      t = time.time(); r = pg.evaluate('async()=>{const G=__g.g,H=G.hero,ST=__g.ST,U=G.ui;' + code + '}'); print(name, '->', json.dumps(r, ensure_ascii=False), round(time.time() - t, 1), 'с')
      if name[0] == '!': pg.evaluate('()=>step(1/60)'); pg.wait_for_timeout(120); pg.screenshot(path=OUT + f'/{name[1:].strip()}.png', timeout=60000)
    b.close()
finally: srv.kill()
