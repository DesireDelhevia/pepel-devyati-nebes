// Запуск, загрузка, ввод и главный цикл.
import { Gfx, THREE, U, isTouch } from './gfx.js';
import { loadAssets } from './assets.js';
import { World } from './world.js';
import { Game } from './game.js';
import { UI } from './ui.js';
import * as D from './data.js';
import * as St from './state.js';
import { initAudio, music, vol, ambient } from './audio.js';
const $ = s => document.querySelector(s), S = () => St.S; let gfx; const fail = (a, b, e) => { $('#start').lastChild.textContent = a; $('#tag').textContent = b; throw e; };
try { gfx = new Gfx($('#gl')); } catch (e) { fail('Нужен браузер с WebGL 2', 'Включи аппаратное ускорение в настройках браузера или открой игру в другом.', e); }
if (isTouch) document.body.classList.add('touch'); const had = St.load(), away = had ? St.offline() : null; $('#hname').value = S().name;
$('#keys').textContent = isTouch ? 'Левый круг: ходьба. Проведи по экрану: камера. Справа: удары и искусства.' : 'WASD: ходьба · правая кнопка мыши: камера · левая: удар · E: тяжёлый удар · пробел: рывок · 1–4: искусства · R: Кровавый Облик';
gfx.setQuality(S().opt.q < 0 ? (isTouch ? 0 : 1) : S().opt.q); vol(S().opt.vol, S().opt.mus);
try { await loadAssets(isTouch ? 512 : 1024, k => { $('#ld').style.transform = `scaleX(${k})`; }); } catch (e) { fail('Не загрузилось', 'Проверь интернет и обнови страницу.', e); }
const world = new World(gfx.scene), game = new Game(gfx, world), ui = new UI(game, gfx);
// ─── заставка ───────────────────────────────────────────────────────────
const T = { on: true }; game.enter('hub'); for (const a of game.party ?? []) a.m.g.visible = false; game.pl.x = 5.2; game.pl.z = 7.2; game.pl.yaw = .62; game.pl.m.play('sit', 9e9); $('#big').innerHTML = '';
const start = () => { if (!T.on) return; initAudio(); T.on = false; S().name = $('#hname').value.trim().slice(0, 16) || 'Безымянный'; const first = !S().started; S().started = true; if (first) for (const k of ['weapon', 'robe']) St.addItem(St.makeItem(1, 0, 0, k)); document.body.classList.remove('titled'); $('#title').remove(); $('#hud').hidden = false; game.enter('hub'); ui.barIcons(); const l = St.login(); if (!S().story.intro) ui.story('intro'); else if (away || l) ui.away(away, l); if (first && l) ui.feed('Подарок за вход: ' + l.tears + ' слёз'); St.save(true); ui.hud(); };
$('#start').onclick = start; $('#hname').onkeydown = e => { e.stopPropagation(); if (e.key === 'Enter') start(); }; $('#start').disabled = false; $('#ld').style.transform = 'scaleX(0)'; $('#start').lastElementChild.textContent = S().started ? 'Продолжить путь' : 'Ударить в колокол';
St.initCloud(o => { if (T.on) { St.setSave(o); $('#hname').value = S().name; $('#start').lastElementChild.textContent = 'Продолжить путь'; } else ui.feed('В облаке есть более новое сохранение: перезагрузи страницу, чтобы взять его'); }); window.claude?.hot?.snapshot?.(() => { St.save(); return {}; });

// ─── клавиатура ─────────────────────────────────────────────────────────
const K = {}, I = game.input, WIN = { KeyI: 'char', KeyB: 'tomes', KeyV: 'alch', KeyK: 'skills', KeyC: 'echo', KeyG: 'gacha', KeyM: 'map', KeyJ: 'quest', KeyL: 'rank', KeyH: 'help', KeyO: 'opts' }, free = () => { for (const k in K) delete K[k]; I.atk = I.heavy = I.run = false; };
addEventListener('keydown', e => {
  if (T.on || /INPUT|TEXTAREA|SELECT/.test(e.target.tagName) && e.code !== 'Escape') return; if (['Space', 'Tab', 'ArrowUp', 'ArrowDown'].includes(e.code)) e.preventDefault(); if (e.repeat) return;
  if (!$('#comic').hidden) { if (['Space', 'Enter', 'KeyF', 'ArrowDown'].includes(e.code)) ui.nextPanel(); if (e.code === 'Escape') ui.endComic(); return; } if (!$('#talk').hidden) { if (['Space', 'Enter', 'KeyF'].includes(e.code)) ui.nextTalk(); if (e.code === 'Escape') { ui.tq = []; ui.full = null; ui.nextTalk(); } return; } if (ui.win === 'qi') { if (['Space', 'Enter'].includes(e.code)) ui.qiHit?.(); return; }
  if (e.code === 'Escape') { if (ui.win && !ui.modal) ui.close(); else if (!ui.win) ui.open('opts'); return; } if (WIN[e.code] && !ui.modal) { if (e.code === 'KeyM') ui.tab.map = game.mode === 'zone' ? 'local' : 'world'; return ui.open(WIN[e.code]); } if (ui.win) return;
  K[e.code] = 1; const P = { Digit1: 's0', Digit2: 's1', Digit3: 's2', Digit4: 's3', Space: 'dash', KeyR: 'ult', KeyQ: 'pot' }[e.code]; if (P) I.press[P] = 1; if (e.code === 'KeyF') ui.use(); if (e.code === 'KeyE') I.heavy = true; if (e.code === 'KeyT') ui.auto(); if (e.code.startsWith('Shift')) I.run = true;
});
addEventListener('keyup', e => { delete K[e.code]; if (e.code === 'KeyE') I.heavy = false; if (e.code.startsWith('Shift')) I.run = false; }); addEventListener('blur', free);
// ─── мышь и касания: удар, вращение, приближение ────────────────────────
const cv = $('#gl'), mp = new THREE.Vector2(9, 9), ray = new THREE.Raycaster(), pl = new THREE.Plane(new THREE.Vector3(0, 1, 0), 0), hit = new THREE.Vector3(), PT = new Map(); let pinch = 0; const sens = () => S().opt.sens ?? 1;
cv.addEventListener('pointerdown', e => { initAudio(); if (e.pointerType === 'mouse') { if (e.button === 0) I.atk = true; if (e.button === 1) { e.preventDefault(); I.heavy = true; } if (e.button === 2) PT.set(e.pointerId, [e.clientX, e.clientY]); } else PT.set(e.pointerId, [e.clientX, e.clientY]); });
addEventListener('pointermove', e => { mp.set(e.clientX / innerWidth * 2 - 1, 1 - e.clientY / innerHeight * 2); const q = PT.get(e.pointerId); if (!q) return; const dx = e.clientX - q[0], dy = e.clientY - q[1]; q[0] = e.clientX; q[1] = e.clientY; if (PT.size > 1) { const [a, b] = [...PT.values()], d = Math.hypot(a[0] - b[0], a[1] - b[1]); if (pinch) gfx.zoomBy(pinch / Math.max(20, d)); pinch = d; return; } const k = (e.pointerType === 'mouse' ? .0052 : .0075) * sens(); gfx.orbit(dx * k, dy * k * .8); });
const up = e => { PT.delete(e.pointerId); if (PT.size < 2) pinch = 0; if (e.pointerType === 'mouse') { if (e.button === 0) I.atk = false; if (e.button === 1) I.heavy = false; } }; addEventListener('pointerup', up); addEventListener('pointercancel', up); addEventListener('contextmenu', e => { if (!/INPUT|TEXTAREA/.test(e.target.tagName)) e.preventDefault(); }); cv.addEventListener('wheel', e => { gfx.zoomBy(1 + Math.sign(e.deltaY) * .10); }, { passive: true });
const sk = $('#stick'), J = { x: 0, z: 0 }; let sid = null; const mv = e => { const r = sk.getBoundingClientRect(); let x = (e.clientX - r.left - r.width / 2) / 46, y = (e.clientY - r.top - r.height / 2) / 46; const l = Math.hypot(x, y); if (l > 1) { x /= l; y /= l; } J.x = x; J.z = y; sk.firstElementChild.style.transform = `translate(${x * 38}px,${y * 38}px)`; }; sk.addEventListener('pointerdown', e => { e.stopPropagation(); sid = e.pointerId; sk.setPointerCapture(sid); mv(e); }); sk.addEventListener('pointermove', e => { if (e.pointerId === sid) mv(e); }); for (const n of ['pointerup', 'pointercancel']) sk.addEventListener(n, () => { sid = null; J.x = J.z = 0; sk.firstElementChild.style.transform = ''; });

// ─── цикл ───────────────────────────────────────────────────────────────
let last = performance.now(), hudT = 0, saveT = 0, chatT = 3, ft = 16, slowN = 0; const tv = new THREE.Vector3();
export function frame(now) {
  const dt = Math.max(0, Math.min(.1, (now - last) / 1000)); last = now; gfx.resize(); if (S().opt.shake === false) gfx.shake = 0;
  if (T.on) { U.time.value += dt; game.t += dt; for (const q of game.actors) if (!q.isPl && !q.npc && !q.still) q.m.g.visible = false; const vis = game.actors.map(a => a.m.g.visible); game.drawModels(dt); game.actors.forEach((a, i) => { if (!vis[i]) a.m.g.visible = false; }); const p = game.pl, a = Math.sin(U.time.value * .07) * .16, yaw = .30 + a, wide = innerWidth > 760, side = wide ? 1.30 : 0, d = wide ? 4.5 : 4.6; U.playerV.value.set(0, 0, 0); gfx.updateCam(tv.set(p.x, 0, p.z), dt, true); gfx.cam.fov = wide ? 38 : 52; gfx.cam.updateProjectionMatrix(); const lx = p.x - Math.cos(yaw) * side, lz = p.z + Math.sin(yaw) * side; gfx.cam.position.set(lx + Math.sin(yaw) * d, 1.25, lz + Math.cos(yaw) * d); gfx.cam.lookAt(lx, wide ? 1.05 : .25, lz); gfx.cam.updateMatrixWorld(); gfx.sync(tv.set(p.x, 0, p.z)); world.update(dt, U.time.value, { x: 99, z: 99 }, gfx.cam); gfx.fx.update(dt, tv); gfx.tick(dt); }
  else if ($('#comic').hidden) { I.mx = (K.KeyD || K.ArrowRight ? 1 : 0) - (K.KeyA || K.ArrowLeft ? 1 : 0) + J.x; I.mz = (K.KeyS || K.ArrowDown ? 1 : 0) - (K.KeyW || K.ArrowUp ? 1 : 0) + J.z; if (!isTouch && mp.x < 2) { ray.setFromCamera(mp, gfx.cam); I.aim = ray.ray.intersectPlane(pl, hit) && hit.distanceTo(gfx.cam.position) < 70 ? hit : null; } game.update(dt); gfx.tick(dt); if ((hudT -= dt) <= 0) { hudT = .09; ui.hud(); const hot = game.boss || game.run ? 2 : game.actors.some(a => a.team === 1 && a.aggro && !a.dead) ? 1 : 0; music(game.def.th.root, hot); ambient(game.def.th.air, game.mode); } if ((saveT += dt) > 12) { saveT = 0; St.save(); } if ((chatT -= dt) <= 0) { chatT = 3 + Math.random() * 9; ui.chatter(); } } else return;
  gfx.fx.H = gfx.h * gfx.p / (2 * Math.tan(gfx.cam.fov * Math.PI / 360)); gfx.render(); ui.overlay();
  // сама подстраивает чёткость под видеокарту
  ft += (Math.min(100, dt * 1000) - ft) * .05; if (S().opt.q < 0 && !document.hidden && (slowN += dt) > 2.5) { slowN = 0; const d = gfx._dyn ?? 1; if (ft > 24 && d > .5) { gfx._dyn = Math.max(.5, d - .14); if (gfx._dyn < .7 && gfx.q > 0) { gfx.setQuality(0); gfx._dyn = .85; } } else if (ft < 13 && d >= 1.2 && gfx.q === 1 && !isTouch) { gfx.setQuality(2); gfx._dyn = .9; } else if (ft < 14.5 && d < 1.3) gfx._dyn = Math.min(1.3, d + .08); }
}
let manual = false; const loop = n => { if (!manual) { frame(n); requestAnimationFrame(loop); } }; requestAnimationFrame(loop); addEventListener('pagehide', () => { if (!T.on) St.save(true); });
Object.assign(window, { __g: { game, ui, gfx, world, St, D, start, frame, stop: () => { manual = true; }, setLast: v => { last = v; } } });
