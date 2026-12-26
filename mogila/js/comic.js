// Комикс: лента кадров, листается пальцем сверху вниз, как манхва. Касание ведёт к следующему кадру
import { toApp, view } from './main.js?v=2612260621'; import { sfx } from './audio.js?v=2612260621';
const $ = s => document.querySelector(s);
/** ряд: h высота (арт-px), p кадры [имя, ширина, высота, x, y], b реплики [кто, x, y, ширина, текст, хвост], s звук, k тряска. x от середины экрана */
export const INTRO = [
  { h: 300, p: [['i1', 720, 300, -360, 0]], b: [['', -330, 16, 190, 'Сто лет этот холм молчал.'], ['', -60, 226, 330, 'Десять тысяч клинков мёртвых мастеров и один сторож, чтобы стирать с них росу.']] },
  { h: 270, p: [['i2', 560, 230, -280, 30]], b: [['', -330, 4, 260, 'Этой ночью сюда пришёл Союз Девяти Врат. С печью.']], s: 'cast' },
  { h: 250, p: [['i3', 340, 210, -346, 0], ['i4', 340, 210, 6, 34]], b: [['ba', -190, 14, 176, 'Сторожа к стене. Клинки в печь. Начните с чёрного, он на меня смотрит.', 'l'], ['hero', 186, 56, 150, 'Их нельзя трогать. Они же… спят.', 'l']] },
  { h: 60, b: [['ba', -90, 6, 180, 'Вот и ты поспи.', 'd']] },
  { h: 290, p: [['i5', 720, 290, -360, 0]], b: [['', 60, 214, 270, 'Сторожа закололи первым, что попалось под руку. Под руку попался Безымянный.']], s: 'crit', k: 1 },
  { h: 100, b: [] },
  { h: 220, p: [['i6', 560, 200, -280, 0]], b: [['blade', -60, 146, 320, '…Сто лет сна. И будят меня тем, что втыкают в мальчишку.']], s: 'demon' },
  { h: 235, p: [['i7', 720, 150, -360, 44]], b: [['hero', -300, 6, 230, 'Кто здесь? Почему я… дышу?', 'd'], ['blade', -60, 172, 380, 'Наполовину дышишь. Вторая половина теперь моя. Когда-то люди звали меня Небесным Демоном.']], s: 'alert' },
  { h: 324, p: [['i8', 720, 324, -360, 0]], b: [['blade', -330, 40, 200, 'Вставай, сторож. Наверху плавят моих детей.'], ['ch', 100, 26, 250, '<small>Глава 1</small>Тот, кто стирал росу']], s: 'boom', k: 1 }];
export const TALE = {
  nine: [
    { h: 210, p: [['i3', 340, 210, -350, 0]], b: [['ba', -180, 20, 220, 'Этот чёрный… смотрел… Я говорил им, что он смотрит…', 'l'], ['hero', 90, 120, 230, 'Что они тебе сделали?', 'd']] },
    { h: 300, p: [['n1', 720, 300, -360, 0]], b: [['blade', -340, 14, 210, 'Девять врат, сторож. Девять мастеров, что звали меня учителем.'], ['blade', 90, 244, 250, 'Они ударили в одну ночь. Кто-то плакал. Кто-то держал зонт.']], s: 'roar', k: 1 },
    { h: 200, p: [['n2', 340, 190, -350, 6]], b: [['blade', 10, 20, 320, 'Их внуки плавят клинки, потому что клинки помнят.'], ['hero', 40, 84, 200, 'Помнят что?', 'l'], ['blade', 60, 142, 270, 'Как всё было на самом деле.']], s: 'cast' }],
  twist: [
    { h: 240, p: [['t1', 560, 240, -280, 0]], b: [['actor', -330, 20, 200, 'Сто лиц. И под последним…', 'd']], s: 'break' },
    { h: 250, p: [['t2', 340, 210, -350, 0], ['t3', 340, 210, 10, 36]], b: [['actor', -150, 14, 130, '…твоё.', 'l'], ['hero', 206, 50, 130, 'Это… я?', 'l']], s: 'crit', k: 1 },
    { h: 300, p: [['t4', 720, 300, -360, 0]], b: [['actor', -340, 14, 300, 'Каждые сто лет на холме новый сторож. И каждый раз это ты.'], ['', -340, 254, 330, 'Мальчишка. Старик. Солдат. Вор. Поэт. Мясник. Сторож.']], s: 'realm' },
    { h: 200, p: [['i6', 560, 200, -280, 0]], b: [['hero', -330, 6, 190, 'Ты знал.', 'd'], ['blade', -60, 146, 340, 'Я собирался рассказать. Выбирал момент. Лет триста.']], s: 'alert' }],
  door: [
    { h: 340, p: [['d1', 720, 340, -360, 0]], b: [['', -340, 128, 260, 'Триста лет наверху стирали росу.'], ['', 90, 302, 250, 'Триста лет внизу держали дверь.']], s: 'gong' },
    { h: 300, p: [['d2', 720, 300, -360, 0]], b: [['', -340, 12, 280, 'Из темноты вышли девять теней. Каждая взяла свой клинок.'], ['yin', 120, 250, 220, 'Учитель. Мы пришли вас сменить.']], s: 'shrine' },
    { h: 74, b: [['blade', -190, 6, 380, 'Опоздали на триста лет. Впрочем, вы всегда опаздывали.', 'd']] },
    { h: 300, p: [['d3', 720, 300, -360, 0]], b: [['god', -340, 14, 200, 'Мальчик с кувшином… Чай остыл?', 'd'], ['hero', 150, 14, 190, 'Остыл. Я новый заварю.', 'd']], s: 'secret' },
    { h: 56, b: [['', -190, 4, 380, 'Он отпил и улыбнулся. А потом осталась только чашка.']] },
    { h: 330, p: [['d4', 720, 320, -360, 0]], b: [['blade', -340, 84, 236, 'Дыра всегда тянется к самому сильному. Теперь это ты, сторож.'], ['hero', -30, 60, 170, 'Значит, моя очередь её держать?', 'd'], ['blade', 104, 150, 230, 'Нет. Хватит с неё покойников. Её можно просто сторожить. Живым. Каждый день, с тряпкой.']], s: 'realm' },
    { h: 300, p: [['e1', 720, 300, -360, 0]], b: [['', -340, 14, 220, 'Наутро на холме тихо. Впервые за триста лет дверь внизу никто не держит спиной.']], s: 'realm' },
    { h: 200, p: [['e2', 560, 200, -280, 0]], b: [['blade', -20, 140, 330, 'Ну вот. Имя твоё. Носи аккуратно, оно с дырой от моего острия.']], s: 'shrine' },
    { h: 324, p: [['e3', 720, 324, -360, 0]], b: [['hero', -330, 74, 170, 'И что теперь?', 'd'], ['blade', -330, 128, 250, 'Теперь утро. Роса на клинках. Кому-то надо её стирать.'], ['hero', 130, 60, 150, 'Опять мне?', 'd'], ['blade', 190, 112, 150, 'Опять нам.'], ['ch', -340, 236, 300, '<small>Небесный Демон остался сторожем</small>Конец']], s: 'secret' }],
  cup: [
    { h: 300, p: [['u1', 720, 300, -360, 0]], b: [['', -340, 14, 250, 'Пир. Девять гостей, десять чаш. Десятую держит мальчик с кувшином: он разливает другим.']], s: 'shrine' },
    { h: 224, p: [['u2', 340, 210, -350, 0]], b: [['blade', 10, 0, 330, 'Я вспомнил, сторож. Под этим холмом всегда была дыра. Чем сильнее я становился, тем шире она открывалась.'], ['blade', 22, 78, 310, 'Закрыть её мог только я. Тем, что меня не станет. А такого, как я, врагу не убить. Только своим. Всем сразу.'], ['hero', 60, 170, 190, 'Ты сам их попросил.', 'l']] },
    { h: 74, b: [['blade', -180, 6, 360, 'Они отказались. Тогда я приказал. Первый раз в жизни.', 'd']], s: 'cast' },
    { h: 300, p: [['n1', 720, 300, -360, 0]], b: [['', -340, 14, 280, 'Мёд вместо яда. Зонт над головой. Один удар колокола. Девять клинков разом.'], ['blade', 62, 236, 270, 'Никто меня не предавал. А я триста лет всем рассказывал, что предали.']], s: 'gong', k: 1 },
    { h: 50, b: [['', -170, 4, 340, 'Только мальчику никто ничего не сказал.']] },
    { h: 290, p: [['u3', 720, 290, -360, 0]], b: [['', -340, 12, 196, 'Он увидел, что учителя убивают. И сделал единственное, что успел.'], ['yin', 176, 62, 120, 'СТОЙ!', 'd']], s: 'crit', k: 1 },
    { h: 226, p: [['i6', 560, 200, -280, 10]], b: [['', -330, 2, 330, 'Девятый клинок уже не мог остановиться.'], ['blade', -70, 140, 350, 'Вот почему дыра закрылась не до конца. Вот почему ты возвращаешься. И вот почему я здесь, в стали, а не там.']], s: 'demon' },
    { h: 104, b: [['blade', -320, 4, 190, 'Зачем ты прыгнул?', 'd'], ['hero', -40, 44, 300, 'Не помню. Наверное, чай остывал.', 'd']], s: 'alert' },
    { h: 324, p: [['k_tenth', 720, 324, -360, 0]], b: [['blade', -334, 34, 270, 'Разбитую чашу не выбрасывают, сторож. Её склеивают золотом.'], ['hero', -300, 112, 170, 'Значит, десять.', 'd'], ['blade', -334, 160, 250, 'Десять. Теперь я знаю, сколько чаш ставить на стол.'], ['ch', -334, 238, 280, '<small>Загадки девяти разгаданы</small>Десятый']], s: 'secret' }] };
export const CARD = { 1: ['i8', 'Тот, кто стирал росу'], 2: ['c2', 'Дождь снизу вверх'], 3: ['c3', 'Сорок лет без слова'], 4: ['c4', 'Человек без лица'], 5: ['c5', 'Приказ, который не пришёл'], 6: ['c6', 'Девятые врата'], 7: ['c8', 'То, что под холмом'], 8: ['c7', 'После конца'] };
export const load = L => Promise.all([...new Set(L)].map(n => { const i = new Image(); i.src = `${VU(`c/${n}.png`)}`; return i.decode().catch(() => { }); }));
/** показать ленту; cb после конца */
export function comic(R, cb, end = 'Проснуться') {
  const e = $('#comic'), K = view.w < 660 ? view.cw / 706 : view.p, G = 22, C = [], px = n => `calc(var(--p)*${n})`; let y = 0, H = ''; const top = 14;
  R.forEach((r, i) => { const Y = i ? y : top; C.push([Y, r.h]); H += `<div class="rw" data-i="${i}" style="top:${px(Y)};height:${px(r.h)}">${(r.p || []).map((p, j) => `<i class="cp" style="left:${px(p[3])};top:${px(p[4])};width:${px(p[1])};height:${px(p[2])};background-image:url(${VU(`c/${p[0]}.png`)});transition-delay:${j * .18}s"></i>`).join('')}${(r.b || []).map((b, j) => `<p class="bb ${b[0] ? 'w-' + b[0] : 'nar'} ${b[5] ? 't-' + b[5] : ''}" style="left:${px(b[1])};top:${px(b[2])};width:${px(b[3])};transition-delay:${.25 + j * .45}s"><span>${b[4]}</span></p>`).join('')}</div>`; y = Y + r.h + G; });
  const full = y + 34; e.innerHTML = `<div class="tape" style="height:${px(full)}">${H}</div><button class="skp">Пропустить</button><button class="b r go">${end}</button><u class="hand"></u>`; e.style.setProperty('--p', K + 'px'); e.hidden = false; document.body.classList.add('talking'); const tape = e.firstChild, rows = [...tape.children]; let s = 0, v = 0, to = null, id = null, p0, s0, lt, mv = 0, run = 1, t0 = performance.now(), seen = -1, idle = 0; const max = () => Math.max(0, full * K - view.ch), stop = i => i === C.length - 1 ? max() : Math.max(0, Math.min(max(), (C[i][0] + C[i][1] / 2) * K - view.ch / 2));
  const show = () => { for (let i = seen + 1; i < rows.length; i++) if (C[i][0] * K + Math.min(C[i][1] * .35, 90) * K < s + view.ch) { rows[i].classList.add('on'); seen = i; if (R[i].s) sfx(R[i].s); if (R[i].k) { e.classList.remove('shk'); void e.offsetWidth; e.classList.add('shk'); } } else break; e.classList.toggle('fin', s >= max() - 6); e.classList.toggle('mov', idle < 2.2); };
  const f = t => { if (!run) return; const dt = Math.min(.05, (t - t0) / 1000); t0 = t; idle += dt; if (id === null) { if (to !== null) { const d = to - s; s += d * Math.min(1, dt * 5.5); if (Math.abs(d) < .6) { s = to; to = null; } idle = 0; } else if (Math.abs(v) > 4) { s -= v * dt; v *= Math.exp(-dt * 3.2); } } s = Math.max(0, Math.min(max(), s)); tape.style.transform = `translate3d(0,${-s}px,0)`; show(); requestAnimationFrame(f); }; requestAnimationFrame(f);
  const next = () => { const i = C.findIndex((c, i) => stop(i) > s + 12); if (i >= 0) to = stop(i); else if (s < max() - 6) to = max(); };
  const fin = () => { if (!run) return; run = 0; e.classList.add('out'); setTimeout(() => { e.hidden = true; e.className = ''; e.innerHTML = ''; e.onpointerdown = e.onpointermove = e.onpointerup = e.onpointercancel = e.onwheel = null; document.body.classList.remove('talking'); }, 500); cb?.(); };
  e.onpointerdown = q => { if (q.target.closest('button')) return; id = q.pointerId; p0 = lt = toApp(q).y; s0 = s; v = 0; mv = 0; to = null; idle = 0; try { e.setPointerCapture(id); } catch { } e.tt = performance.now(); };
  e.onpointermove = q => { if (q.pointerId !== id) return; const p = toApp(q).y, now = performance.now(); if (Math.abs(p - p0) > 8) mv = 1; if (mv) { s = s0 - (p - p0); v = v * .5 + (p - lt) / Math.max(4, now - e.tt) * 1000 * .5; } lt = p; e.tt = now; };
  e.onpointerup = e.onpointercancel = q => { if (q.pointerId !== id) return; id = null; if (performance.now() - e.tt > 90) v = 0; if (!mv) next(); };
  e.onwheel = q => { to = null; v = 0; s += q.deltaY; idle = 0; }; for (const [k, n] of [['.skp', 'ui'], ['.go', 'demon']]) { const b = e.querySelector(k), f = () => { if (!run) return; sfx(n); fin(); }; b.onpointerdown = f; b.ontouchstart = q => q.preventDefault(); b.onclick = f; } const key = q => { if (!run) { removeEventListener('keydown', key, true); return; } if (['Space', 'Enter', 'KeyE', 'ArrowDown', 'KeyS'].includes(q.code)) { q.preventDefault(); q.stopImmediatePropagation(); if (e.classList.contains('fin')) fin(); else next(); } if (q.code === 'Escape') { q.stopImmediatePropagation(); fin(); } }; addEventListener('keydown', key, true);
  return { fin, next, get s() { return s; }, set s(q) { s = q; } };
}
/** заставка главы */
export function card(n, cb) {
  const c = CARD[n]; if (!c) { cb?.(); return; } load([c[0]]).then(() => { const e = $('#card'); e.innerHTML = `<i style="background-image:url(${VU(`c/${c[0]}.png`)})"></i><div><small>${n < 8 ? 'Глава ' + n : 'Конец'}</small><h2>${c[1]}</h2></div>`; e.hidden = false; void e.offsetWidth; e.classList.add('on'); sfx('realm'); let d = 0; const out = () => { if (d) return; d = 1; e.classList.remove('on'); setTimeout(() => { e.hidden = true; e.innerHTML = ''; }, 600); cb?.(); }; const t = performance.now(); e.onclick = () => { if (performance.now() - t > 700) out(); }; setTimeout(out, 6500); });
}
const SAY = ['', 'Это мои глаза. Не пугайся, они добрые. Были.', 'Слышишь их? Десять тысяч голосов, и все жалуются на росу.', 'Сталь ломается там, где сомневается. Ты уже нет.', 'Не оборачивайся. Тень сегодня моя.', 'Гром — это я смеюсь. Давно не было повода.', 'Они встали. Сто лет не вставали. Поздоровайся.', 'На этом месте я в прошлый раз начал хвастаться. Не повторяй.', 'Дальше вверх только небо. А оно нас боится.'];
/** картина во весь экран: подпись, название, что прибавилось, слова */
function plate(img, top, name, rows, say, cb, snd = ['realm', 'demon'], cl = '') {
  load([img]).then(() => { const e = $('#card'); e.innerHTML = `<i style="background-image:url(${VU(`c/${img}.png`)})"></i><div><small>${top}</small><h2>${name}</h2><ul>${rows.map((r, i) => `<li style="transition-delay:${.7 + i * .16}s"><span>${r[0]}</span>${r[1] !== '' ? `<s>${r[1]}</s>` : ''}<b>${r[2]}</b></li>`).join('')}</ul><p>${say}</p></div><button class="b r">Дальше</button>`; e.className = 'st ' + cl; e.hidden = false; void e.offsetWidth; e.classList.add('on'); sfx(snd[0]); if (snd[1]) setTimeout(() => sfx(snd[1]), 500); let d = 0; const out = () => { if (d) return; d = 1; sfx('ui'); e.classList.remove('on'); removeEventListener('keydown', key, true); setTimeout(() => { if (e.classList.contains('on')) return; e.hidden = true; e.innerHTML = ''; e.className = ''; }, 600); cb?.(); }; const t = performance.now(), key = q => { if (['Space', 'Enter', 'KeyE', 'Escape'].includes(q.code)) { q.preventDefault(); q.stopImmediatePropagation(); if (performance.now() - t > 900) out(); } }; addEventListener('keydown', key, true); e.onclick = () => { if (performance.now() - t > 1400) out(); }; });
}
/** воспоминание об ученике и картина облика */
export const recall = (img, top, name, rows, say, cb, snd = ['shrine', 'secret']) => plate(img, top, name, rows, say, cb, snd, 'mm');
/** новая ступень */
export const stage = (n, name, rows, cb) => plate(`r${n}`, `Ступень ${n + 1} из 9`, name, rows, SAY[n], cb);
/** воспоминание прошлого сторожа */
export const memory = (P, k, rows, cb) => plate(P.v, `${P.n} · воспоминание ${k} из 6`, P.t, rows, P.m, cb, ['shrine', 'secret'], 'mm');
