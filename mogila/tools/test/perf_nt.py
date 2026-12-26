# Время кадра при замедлении процессора: где тратится
import os as _o; HERE = _o.path.dirname(_o.path.abspath(__file__)); WEB = _o.environ.get('WWW') or _o.path.dirname(_o.path.dirname(HERE)); OUT = _o.environ.get('OUT', '/tmp/mogila'); _o.makedirs(OUT, exist_ok=True); CHROME = _o.environ.get('CHROME') or next((q for q in ('/usr/bin/google-chrome', '/usr/bin/chromium') if _o.path.exists(q)), None)
import subprocess, time, os, json
from playwright.sync_api import sync_playwright
port = 8300 + os.getpid() % 90; srv = subprocess.Popen(['python3', '-m', 'http.server', str(port), '-d', WEB], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(.8)
try:
  with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME, args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    c = b.new_context(viewport={'width': 932, 'height': 430}, device_scale_factor=3, has_touch=True, is_mobile=True); pg = c.new_page(); pg.goto(f'http://localhost:{port}/index.html?dev=1'); pg.wait_for_selector('#boot.rdy', timeout=60000); pg.click('#boot'); time.sleep(1); pg.click('#comic .skp'); time.sleep(1)
    r = pg.evaluate("""async()=>{const G=__g.g,H=G.hero,ST=__g.ST,sys=G.sys.game;sys.loop.stop();const gl=sys.renderer.gl;let dc=0;for(const n of ['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced']){const o=gl[n];if(o)gl[n]=function(){dc++;};}
      const out={};let n=performance.now();const run=(name,x,y,mv)=>{H.place(x*16,y===undefined?__g.WD.gy(x):y*16);G.cx=H.x-350;G.cy=H.y-232;let mx=0,sum=0,k=0,big=0;for(let i=0;i<360;i++){n+=16.67;if(mv){G.ui.jx=mv;H.inv=9;}const t=performance.now();dc=0;sys.step(n,16.67);const d=performance.now()-t;if(i>30){sum+=d;k++;if(d>mx)mx=d;if(d>8)big++;}}G.ui.jx=0;out[name]={ср:+(sum/k).toFixed(2),макс:+mx.toFixed(1),долгих:big,вызовов:dc};};
      ST.S.tut=9;ST.S.news=0;ST.S.realm=2;ST.S.chor=1;ST.S.gon=1;G.wx.next=1e9;G.ev.next=1e9;G.soul.rw=1e9;const Q=async(h,x)=>{ST.S.hr=h;H.place(x*16,__g.WD.gy(x));G.cx=H.x-350;G.cy=H.y-232;for(let i=0;i<40;i++){n+=16.67;sys.step(n,16.67);await new Promise(r=>setTimeout(r,60));}};
      await Q(12,1340);run('могила день',1340,undefined,1);await Q(22,1340);run('могила ночь',1340,undefined,1);await Q(12,1558);run('город день',1530,undefined,1);await Q(22,1558);run('рынок ночью бег',1530,undefined,1);run('рынок ночью стоя',1572,undefined,0);run('город ночью дальше',1690,undefined,1);await Q(22,260);run('снег ночь',260,undefined,-1);await Q(22,2600);run('море ночь',2600,undefined,1);ST.S.wear=ST.S.wear||{};
      return out;}"""); print(json.dumps(r, ensure_ascii=False, indent=1)); b.close()
finally: srv.kill()
