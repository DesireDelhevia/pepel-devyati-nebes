// Запуск, ввод и главный цикл.
import { Gfx, THREE, U, isTouch } from './gfx.js';
import { World } from './world.js';
import { Game } from './game.js';
import { UI, ic } from './ui.js';
import * as St from './state.js';
import { initAudio, music, vol } from './audio.js';
const $ = s => document.querySelector(s), S = () => St.S; let gfx;
try { gfx = new Gfx($('#gl')); } catch (e) { $('#start').textContent = 'Нужен браузер с WebGL 2'; $('#tag').textContent = 'Включи аппаратное ускорение в настройках браузера или открой игру в другом.'; throw e; }
const had = St.load(), world = new World(gfx.scene), game = new Game(gfx, world), ui = new UI(game, gfx); gfx.setQuality(S().opt.q < 0 ? (isTouch ? 0 : 1) : S().opt.q); vol(S().opt.vol, S().opt.mus);
if (isTouch) document.body.classList.add('touch');
document.body.classList.add('titled'); game.enter('hub'); for (const a of game.party ?? []) a.m.g.visible = false;
const T = { on: true }; game.pl.x = 2.2; game.pl.z = 4; game.pl.yaw = .35; $('#big').innerHTML = ''; $('#hname').value = S().name; $('#keys').textContent = isTouch ? 'Левый джойстик: ходьба. Справа: удар, рывок и искусства.' : 'WASD: ходьба · мышь: удар · пробел: рывок · 1–4: искусства · R: Облик Демона · T: автобой';
const start = () => { if (!T.on) return; initAudio(); T.on = false; S().name = $('#hname').value.trim().slice(0, 16) || 'Безымянный'; const first = !S().started; S().started = true; if (first) for (const k of ['weapon', 'robe']) St.addItem(St.makeItem(1, 0, 0, k)); document.body.classList.remove('titled'); $('#title').remove(); $('#hud').hidden = false; game.enter('hub'); ui.barIcons(); const o = first ? null : away, l = St.login(); if (first) ui.story('intro'); else if (o || l) ui.away(o, l); St.save(true); ui.hud(); };
const away = had ? St.offline() : null; $('#start').onclick = start; $('#hname').onkeydown = e => { e.stopPropagation(); if (e.key === 'Enter') start(); };
$('#start').disabled = false; $('#start').textContent = S().started ? 'Продолжить путь' : 'Ударить в колокол';
St.initCloud(o => { if (T.on) { St.setSave(o); $('#hname').value = S().name; $('#start').textContent = 'Продолжить путь'; } else ui.feed('В облаке есть более новое сохранение: перезагрузи страницу, чтобы взять его'); });
window.claude?.hot?.snapshot?.(() => { St.save(); return {}; });

// ─── ввод ───────────────────────────────────────────────────────────────
const K = {}, I = game.input, ray = new THREE.Raycaster(), pl = new THREE.Plane(new THREE.Vector3(0, 1, 0), 0), mp = new THREE.Vector2(9, 9), hit = new THREE.Vector3(); const WIN = { KeyI: 'char', KeyK: 'skills', KeyC: 'echo', KeyG: 'gacha', KeyM: 'map', KeyJ: 'quest', KeyL: 'rank', KeyO: 'opts' };
addEventListener('keydown', e => { if (T.on || /INPUT|TEXTAREA|SELECT/.test(e.target.tagName) && e.code !== 'Escape') return; if (['Space', 'Tab', 'ArrowUp', 'ArrowDown'].includes(e.code)) e.preventDefault(); if (e.repeat) return; if (!$('#talk').hidden) { if (['Space', 'Enter', 'KeyF'].includes(e.code)) ui.nextTalk(); if (e.code === 'Escape') { ui.tq = []; ui.full = null; ui.nextTalk(); } return; } if (e.code === 'Escape') { if (ui.win && !ui.modal) ui.close(); else if (!ui.win) ui.open('opts'); return; } if (WIN[e.code] && !ui.modal) return ui.open(WIN[e.code]); if (ui.win) return; K[e.code] = 1; const P = { Digit1: 's0', Digit2: 's1', Digit3: 's2', Digit4: 's3', Space: 'dash', KeyR: 'ult', KeyQ: 'pot' }[e.code]; if (P) I.press[P] = 1; if (e.code === 'KeyF' || e.code === 'KeyE') ui.use(); if (e.code === 'KeyT') ui.auto(); });
addEventListener('keyup', e => { delete K[e.code]; }); addEventListener('blur', () => { for (const k in K) delete K[k]; I.atk = false; });
const cv = $('#gl'); cv.addEventListener('pointermove', e => { mp.set(e.clientX / innerWidth * 2 - 1, 1 - e.clientY / innerHeight * 2); }); cv.addEventListener('pointerdown', e => { initAudio(); if (e.pointerType === 'mouse') { if (e.button === 0) I.atk = true; if (e.button === 2) I.press.dash = 1; } }); addEventListener('pointerup', e => { if (e.pointerType === 'mouse') I.atk = false; }); addEventListener('contextmenu', e => { if (!/INPUT|TEXTAREA/.test(e.target.tagName)) e.preventDefault(); }); cv.addEventListener('wheel', e => { gfx.zoom = Math.min(1.35, Math.max(.55, gfx.zoom * (1 + Math.sign(e.deltaY) * .07))); }, { passive: true });
const sk = $('#stick'); let sid = null; const J = { x: 0, z: 0 }; const mv = e => { const r = sk.getBoundingClientRect(); let x = (e.clientX - r.left - r.width / 2) / 46, y = (e.clientY - r.top - r.height / 2) / 46; const l = Math.hypot(x, y); if (l > 1) { x /= l; y /= l; } J.x = x; J.z = y; sk.firstElementChild.style.transform = `translate(${x * 38}px,${y * 38}px)`; }; sk.addEventListener('pointerdown', e => { sid = e.pointerId; sk.setPointerCapture(sid); mv(e); }); sk.addEventListener('pointermove', e => { if (e.pointerId === sid) mv(e); }); for (const n of ['pointerup', 'pointercancel']) sk.addEventListener(n, () => { sid = null; J.x = J.z = 0; sk.firstElementChild.style.transform = ''; });

// ─── цикл ───────────────────────────────────────────────────────────────
let last = performance.now(), hudT = 0, saveT = 0, chatT = 3, ft = 16, slowN = 0; const tv = new THREE.Vector3();
export function frame(now) {
  const dt = Math.min(.1, (now - last) / 1000); last = now; gfx.resize();
  if (!S().opt.shake) gfx.shake = 0; if (T.on) { U.time.value += dt; game.t += dt; game.drawModels(dt); for (const q of game.actors) if (q.stroll || q.echo) q.m.g.visible = false; const w = innerWidth, a = U.time.value * .05; gfx.fx.update(dt, tv.set(0, 0, 0)); const yaw = .35 + Math.sin(a) * .25, side = w > 760 ? 2.4 : 0; gfx.updateCam(tv.set(game.pl.x - Math.cos(yaw) * side, 0, game.pl.z + Math.sin(yaw) * side), dt, true); gfx.cam.position.set(gfx.look.x + Math.sin(yaw) * 7.4, 2.5, gfx.look.z + Math.cos(yaw) * 7.4); gfx.cam.lookAt(gfx.look.x, 1.75, gfx.look.z); gfx.cam.updateMatrixWorld(); gfx.scene.fog.near = 12; gfx.scene.fog.far = 60; }
  else { I.mx = (K.KeyD || K.ArrowRight ? 1 : 0) - (K.KeyA || K.ArrowLeft ? 1 : 0) + J.x; I.mz = (K.KeyS || K.ArrowDown ? 1 : 0) - (K.KeyW || K.ArrowUp ? 1 : 0) + J.z; if (!isTouch && mp.x < 2) { ray.setFromCamera(mp, gfx.cam); I.aim = ray.ray.intersectPlane(pl, hit) ? hit : null; } game.update(dt); if ((hudT -= dt) <= 0) { hudT = .09; ui.hud(); const hot = game.boss || game.run ? 2 : game.actors.some(a => a.team === 1 && a.aggro && !a.dead) ? 1 : 0; music(game.def.th.root, hot); } if ((saveT += dt) > 12) { saveT = 0; St.save(); } if ((chatT -= dt) <= 0) { chatT = 3 + Math.random() * 9; ui.chatter(); } }
  gfx.fx.H = gfx.h * gfx.p * (gfx.cam.fov > 40 ? 1.07 : 1.54); gfx.render(); ui.overlay();
  // сама подстраивает чёткость под видеокарту
  ft += (Math.min(100, dt * 1000) - ft) * .05; if (S().opt.q < 0 && !document.hidden && (slowN += dt) > 2.5) { slowN = 0; const d = gfx._dyn ?? 1; if (ft > 24 && d > .5) { gfx._dyn = Math.max(.5, d - .14); if (gfx._dyn < .7 && gfx.q > 0) { gfx.setQuality(0); gfx._dyn = .85; } } else if (ft < 14.5 && d < 1.3) gfx._dyn = Math.min(1.3, d + .08); }
}
let manual = false; const loop = n => { if (!manual) { frame(n); requestAnimationFrame(loop); } }; requestAnimationFrame(loop); addEventListener('pagehide', () => { if (!T.on) St.save(true); });
Object.assign(window, { __g: { game, ui, gfx, St, start, frame, stop: () => { manual = true; }, setLast: v => { last = v; } } });
