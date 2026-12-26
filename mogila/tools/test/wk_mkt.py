# Safari (движок): ночной рынок, загадка, лапша, театр, карта с меткой
import os as _o; HERE = _o.path.dirname(_o.path.abspath(__file__)); WEB = _o.environ.get('WWW') or _o.path.dirname(_o.path.dirname(HERE)); OUT = _o.environ.get('OUT', '/tmp/mogila'); _o.makedirs(OUT, exist_ok=True); CHROME = _o.environ.get('CHROME') or next((q for q in ('/usr/bin/google-chrome', '/usr/bin/chromium') if _o.path.exists(q)), None)
go()
for _ in range(60):
    if js("return !!document.querySelector('#boot.rdy')"): break
    sleep(.5)
size(1000, 560); sleep(.5); js("localStorage.setItem('mogila-noacc','1')"); js("document.querySelector('#boot').click();"); sleep(2.5)
js("const c=document.querySelector('#comic');if(!c.hidden){c.querySelector('.skp').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));}"); sleep(1.5)
js("const S=__g.ST.S;S.tut=9;S.news=0;S.chor=1;S.realm=2;S.lvl=22;S.years=50;S.intro=1;S.told=1;S.q=6;S.steed=1;S.hr=21.2;S.tears=0;S.silver=900;S.vo.dusk1=1;S.shr.port=1;__g.g.wx.next=1e9;__g.g.ev.next=1e9;__g.g.soul.rw=1e9;const h=__g.g.hero;h.refresh(true);h.place(1551*16,__g.WD.gy(1551));__g.g.cx=h.x-300;__g.g.cy=h.y-300;"); sleep(7); shot('wkm1')
print('рынок', js("const G=__g.g;return JSON.stringify([G.region,G.sky.ph,G.mkt.on,G.mkt.a,G.mkt.F.length,G.actors.filter(a=>a.mob&&G.mkt.inz(a.x)).length])"))
js("__g.g.ui.use([...__g.g.things].find(t=>t.use==='Загадка на фонаре'));"); sleep(3); shot('wkm2')
print('загадка', js("const U=__g.g.ui;return JSON.stringify([U.tl&&U.tl.L[0][1].slice(0,60),U.tl&&!!U.tl.A])"))
js("const U=__g.g.ui;for(let i=0;i<9&&U.tl&&!U.tl.A;i++)U.next();"); sleep(1.5); shot('wkm3'); js("__g.g.ui.answer(0);"); sleep(2.5); js("const U=__g.g.ui;for(let i=0;i<9&&U.tl;i++)U.next();"); sleep(.6)
js("__g.g.hero.place(1574*16,__g.WD.gy(1574));__g.ST.S.vo.pup=1;__g.g.cx=__g.g.hero.x-300;"); sleep(2.5); js("__g.g.ui.use([...__g.g.things].find(t=>t.use==='Смотреть театр'));"); sleep(1); js("__g.g.ui.answer(0);"); sleep(4); shot('wkm4')
print('театр', js("const G=__g.g;return JSON.stringify([G.cine&&G.cine.i,G.cine&&G.cine.z,document.querySelector('#kino p').innerText])"))
js("const e=document.querySelector('#kino');for(let i=0;i<2;i++)e.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,cancelable:true}));"); sleep(5); shot('wkm5')
js("document.querySelector('#kino .skp').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,cancelable:true}));"); sleep(2); print('после', js("const G=__g.g;return JSON.stringify([!!G.cine,document.body.className,G.ui.tl&&G.ui.tl.L[0][1].slice(0,40)])")); js("const U=__g.g.ui;for(let i=0;i<9&&U.tl;i++)U.next();"); sleep(.6)
js("__g.g.ui.open('map');"); sleep(1.5); js("__g.g.ui.menu.map.pick('k_');"); sleep(.6); shot('wkm6'); print('ошибки', js("return JSON.stringify(window.__errs||[])"))
