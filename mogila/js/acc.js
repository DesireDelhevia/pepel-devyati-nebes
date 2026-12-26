// Окна аккаунта: завести имя, войти, выбрать путь, сообщить об ошибке. Стоят прямо, а не повёрнуто: печатать удобнее
import * as C from './cloud.js?v=2612260755'; import * as ST from './state.js?v=2612260755'; import * as T from './trace.js?v=2612260755'; import { view, layout } from './main.js?v=2612260755'; import { REALM } from './data.js?v=2612260755'; import { sfx } from './audio.js?v=2612260755';
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`), LINK = 'https://desiredelhevia.github.io/pepel-devyati-nebes/mogila/', SKIP = 'mogila-noacc';
let e = null, ui = null, back = null;
const ago = t => { const m = Math.max(0, (Date.now() - t) / 6e4); return m < 2 ? 'только что' : m < 60 ? Math.round(m) + ' мин назад' : m < 1440 ? Math.round(m / 60) + ' ч назад' : m < 2880 ? 'вчера' : Math.round(m / 1440) + ' дн. назад'; };
const dur = m => m < 60 ? Math.round(m) + ' мин' : Math.floor(m / 60) + ' ч ' + Math.round(m % 60) + ' мин';
const SAY = { net: 'Нет связи. Проверь интернет и попробуй ещё раз.', busy: 'Хранилище занято. Попробуй через минуту.', name: 'Этот логин уже занят. Возьми другой или войди, если он твой.', no: 'Нет такого логина с таким паролем. Проверь раскладку и большие буквы.', wait: 'Слишком много попыток. Подожди десять минут.', bad: 'Не получилось. Логин от 2 до 20 букв, без знаков < > & \" \\ /' };
const word = x => SAY[x?.k] || 'Не получилось. Попробуй ещё раз.';
/** окно поверх всего; клавиши из него до игры не доходят */
function win(h, on = {}) {
  if (!e) { e = document.createElement('div'); e.id = 'acc'; e.className = 'scroll'; for (const k of ['keydown', 'keyup', 'keypress']) e.addEventListener(k, v => v.stopPropagation()); e.addEventListener('focusout', () => setTimeout(() => { if (!e || !e.contains(document.activeElement)) scrollTo(0, 0); }, 80)); document.body.append(e); view.hold = 1; requestAnimationFrame(() => e?.classList.add('on')); }
  e.innerHTML = `<div class="ac">${h}</div>`; e.scrollTop = 0; e.onclick = v => { const b = v.target.closest('[data-q]'); if (!b || b.disabled) return; sfx('ui'); on[b.dataset.q]?.(b); }; const f = e.querySelector('form'); if (f) f.onsubmit = v => { v.preventDefault(); on.go?.(f); }; return e;
}
export function shut() { if (!e) return; const q = e; e = null; document.activeElement?.blur?.(); q.classList.remove('on'); setTimeout(() => q.remove(), 260); view.hold = 0; scrollTo(0, 0); setTimeout(layout, 30); const f = back; back = null; f?.(); }
const fail = t => { const p = e?.querySelector('.a-er'); if (p) { p.textContent = t; p.classList.remove('a-sh'); void p.offsetWidth; p.classList.add('a-sh'); } };
/** пока считает и ждёт сеть, кнопка занята */
async function hold(b, t, f) { const w = b.textContent; b.disabled = true; b.textContent = t; try { return await f(); } finally { b.disabled = false; b.textContent = w; } }
const pair = (n, neu) => `<div class="a-rw"><label>Логин<input name="username" autocomplete="username" autocapitalize="words" autocorrect="off" spellcheck="false" maxlength="20" value="${esc(n)}" required></label><label>Пароль<span class="a-pw"><input name="password" type="password" autocomplete="${neu ? 'new' : 'current'}-password" maxlength="64" required><button type="button" data-q="eye">показать</button></span></label>`;
const eye = b => { const i = e.querySelector('[name=password]'), s = i.type === 'password'; i.type = s ? 'text' : 'password'; b.textContent = s ? 'скрыть' : 'показать'; };
const RULE = 'Логин видят другие игроки, настоящее имя писать не нужно. Пароль придумай новый, не от почты. Автору приходит отчёт об игре: логин, модель телефона, где был и какие ошибки случились. Выключить его можно в сумке, «Ещё».';
const read = f => { const n = f.username.value.trim(), p = f.password.value; if (n.length < 2) { fail('Логин короткий. Нужно хотя бы две буквы.'); return null; } if (p.length < 6) { fail('Пароль короткий. Нужно хотя бы шесть знаков.'); return null; } return [n, p]; };

/** завести имя. first: новый игрок, ещё до пролога */
function make(first, n = '') {
  win(`<form><h2>${first ? 'Как тебя звать, сторож?' : 'Регистрация'}</h2><p>Придумай логин и пароль. Почта не нужна. ${first ? 'Путь сохранится и откроется на любом телефоне и компьютере.' : 'Твой путь уйдёт в облако и откроется на любом телефоне и компьютере.'}</p>${pair(n, 1)}<button class="b r">Зарегистрироваться</button></div><p class="a-er"></p><div class="bs"><button type="button" class="b" data-q="in">Уже есть логин? Войти</button><button type="button" class="b dim" data-q="no">${first ? 'Играть без регистрации' : 'Не сейчас'}</button></div><small>${RULE}</small></form>`, {
    eye, in: () => enter(first, e.querySelector('[name=username]').value), no: () => { try { localStorage.setItem(SKIP, '1'); } catch { } shut(); },
    go: f => { const v = read(f); if (v) hold(f.querySelector('.b.r'), 'Записываю…', async () => { try { await C.create(...v); T.ev('аккаунт', 'завёл'); try { localStorage.removeItem(SKIP); } catch { } sfx('quest'); shut(); ui.dirty = 1; ui.toast(`Готово, ${esc(C.acc.n)}. Путь теперь сохраняется в облако сам`); } catch (x) { if (x.k === 'mine') return join(first, v); fail(word(x)); } }); }
  });
}
function enter(first, n = '') {
  win(`<form><h2>Вход</h2><p>Логин и пароль, которые ты придумал при регистрации.</p>${pair(n)}<button class="b r">Войти</button></div><p class="a-er"></p><div class="bs"><button type="button" class="b" data-q="new">Регистрация</button><button type="button" class="b dim" data-q="no">${first ? 'Играть без регистрации' : 'Назад'}</button></div><small>Забыл пароль? Напиши тому, кто дал ссылку: он попросит сбросить.</small></form>`, {
    eye, new: () => make(first, e.querySelector('[name=username]').value), no: () => { try { localStorage.setItem(SKIP, '1'); } catch { } shut(); }, go: f => { const v = read(f); if (v) hold(f.querySelector('.b.r'), 'Ищу…', () => join(first, v)); }
  });
}
async function join(first, v) {
  try { const L = await C.login(...v), S = ST.S; T.ev('аккаунт', 'вошёл'); if (S.intro && (S.lvl > 1 || S.q > 1)) return two(L, async cloud => { if (await C.accept(L, cloud)) { if (cloud) return go(); shut(); ui.dirty = 1; ui.toast('Этот путь теперь под твоим именем'); } else fail(word({ k: C.st.e })); }); if (await C.accept(L, true)) go(); else fail('Путь не открылся. Напиши тому, кто дал ссылку.'); } catch (x) { fail(word(x)); }
}
/** перезапуск с новым путём: сразу в игру, без заставки имени */
export const go = () => { win('<h2>Открываю твой путь…</h2>'); setTimeout(() => location.reload(), 60); };
const path = (t, c, n) => `<div class="a-pt"><small>${t}</small><b>${c.l} уровень</b><span>${esc(REALM[c.r] || '')}</span><span>в игре ${dur(c.m || 0)}</span><i>${n}</i></div>`;
/** два пути: в облаке и здесь. Второй остаётся запасным в телефоне */
function two(R, f) {
  const c = { l: 1, r: 0, m: 0, ...R.card }, my = C.card(), best = c.m >= my.m; win(`<h2>Два пути</h2><p>На этом телефоне и в облаке путь разный. Какой продолжить?</p><div class="a-tw">${path('Облако', c, 'сохранён ' + ago(R.t))}${path('Этот телефон', my, 'открыт сейчас')}</div><p class="a-er"></p><div class="bs"><button class="b ${best ? 'r' : ''}" data-q="c">Взять из облака</button><button class="b ${best ? '' : 'r'}" data-q="m">Оставить здешний</button></div>`, { c: b => hold(b, 'Открываю…', () => f(true)), m: b => hold(b, 'Сохраняю…', () => f(false)) });
}
/** разошлись во время игры или на старте */
C.on.two = R => { if (e || !ui) return; const p = ui.paused; ui.pause(1); two(R, async cloud => { if (cloud) { if (C.take(R)) return go(); fail('Путь из облака не открылся.'); return; } if (await C.mine(R)) { back = () => { if (!p) ui.pause(0); }; shut(); } else fail(word({ k: C.st.e })); }); };

C.on.no = () => ui?.toast('Логин или пароль сменили с другого телефона. Войди заново: сумка, «Ещё»');

// ── начало игры ──
export function setup(u) { ui = u; }
/** спросить имя перед началом: один раз, пока не заведёт или не откажется */
export function ask(first, then) { let no = 0; try { no = localStorage.getItem(SKIP); } catch { } if (!C.able || C.acc || no || navigator.onLine === false) return then(); back = then; make(first); }
/** открыть из заставки или из «Ещё» */
export function show(k) { const p = ui.paused; if (!p) ui.pause(1); back = () => { if (!p) ui.pause(0); if (ui.menu.on && ui.menu.tab === 'opts') ui.menu.draw(1); boot(); }; if (k === 'in') enter(0); else if (k === 'bug') bug(); else if (k === 'ren') ren(); else make(0); }
/** строка под «Начать»: кто играет */
export function boot() { const b = document.querySelector('#boot .who'); if (!b) return; b.hidden = !C.able; b.textContent = C.acc ? `${C.acc.n}: путь в облаке` : 'Вход и регистрация'; b.disabled = !!C.acc; }

// ── имя, ошибка, сбой ──
function ren() { win(`<form><h2>Новый логин или пароль</h2><p>Путь останется тем же. На других телефонах нужно будет войти заново.</p>${pair(C.acc.n, 1)}<button class="b r">Сменить</button></div><p class="a-er"></p><div class="bs"><button type="button" class="b dim" data-q="no">Назад</button></div></form>`, { eye, no: shut, go: f => { const v = read(f); if (v) hold(f.querySelector('.b.r'), 'Меняю…', async () => { try { await C.rename(...v); shut(); ui.dirty = 1; ui.toast('Готово. Запомни новые логин и пароль'); } catch (x) { fail(word(x)); } }); } }); }
function bug() { win(`<form><h2>Что случилось?</h2><p>Напиши как есть. Место, телефон и что было перед этим, приложится само.</p><textarea name="m" maxlength="600" placeholder="Например: застрял под мостом, пропал звук, не нажимается рывок"></textarea><p class="a-er"></p><div class="bs"><button class="b r">Отправить</button><button type="button" class="b dim" data-q="no">Назад</button></div></form>`, { no: shut, go: f => { const t = f.m.value.trim(); if (t.length < 3) return fail('Напиши хотя бы пару слов.'); hold(f.querySelector('.b.r'), 'Отправляю…', async () => { const ok = await T.say(t); shut(); ui.toast(ok ? 'Отправлено. Спасибо, посмотрю' : 'Связи нет. Отправлю, когда появится'); }); } }); }
/** кадры валятся подряд: путь сохранён, предложить перезапуск */
export function fell() { win(`<h2>Игра споткнулась</h2><p>Путь сохранён, отчёт об ошибке отправлен. Перезапусти, и продолжишь с того же места.</p><div class="bs"><button class="b r" data-q="r">Перезапустить</button></div>`, { r: () => location.reload() }); }

// ── раздел в «Ещё» ──
const btn = (a, t, c = '') => `<button class="b ${c}" data-a="${a}">${t}</button>`;
const state = () => C.st.e === 'net' || C.st.e === 'busy' ? 'нет связи, сохраню позже' : C.st.e === 'no' ? 'пароль сменили, войди заново' : C.st.e === 'two' ? 'с другого телефона ушли дальше' : C.st.t ? 'сохранён в облаке ' + ago(C.st.t) : 'ещё не в облаке';
export function block() {
  const o = ST.S.opt, inv = `${btn('acc:inv', 'Позвать друга', 'r')}`; if (!C.able) return `<div class="ak"><div class="bs">${inv}</div></div>`; const a = C.acc;
  return `<div class="ak"><h2>${a ? esc(a.n) : 'Аккаунт'}</h2><p class="dm">${a ? `Путь ${state()}. Логин и пароль откроют его на любом телефоне и компьютере.` : 'Придумай логин и пароль, почта не нужна. Путь не потеряется и откроется на любом телефоне и компьютере.'}</p><div class="bs">${a ? C.st.e === 'no' ? btn('acc:again', 'Войти заново', 'g') : btn('acc:save', 'Сохранить сейчас') + btn('acc:ren', 'Сменить логин или пароль') + btn('acc:out', outs ? 'Точно выйти?' : 'Выйти') : btn('acc:new', 'Регистрация', 'g') + btn('acc:in', 'Войти')}${inv}</div><h3>Сторожа</h3><div class="pls"><span class="dm">Смотрю, кто играет…</span></div><div class="bs">${btn('acc:bug', 'Сообщить об ошибке')}${btn('tog:rep', `Отчёты автору: ${o.rep !== 0 ? 'да' : 'нет'}`)}</div></div>`;
}
let outs = 0;
/** нажатие в разделе */
export async function act(k, m) {
  if (k === 'new' || k === 'in' || k === 'bug' || k === 'ren') return show(k); if (k === 'again') { C.forget(); return show('in'); }
  if (k === 'inv') { const d = { title: 'Могила Клинков', text: 'Играю в «Могилу Клинков». Заходи, сторожей не хватает', url: LINK }; T.ev('позвал'); try { if (navigator.share) return await navigator.share(d); await navigator.clipboard.writeText(LINK); ui.toast('Ссылка скопирована. Отправь её другу'); } catch (x) { if (x?.name !== 'AbortError') prompt('Ссылка для друга', LINK); } return; }
  if (k === 'save') { const ok = await C.push({ force: 1 }); if (m.on && m.tab === 'opts') m.draw(1); return ui.toast(ok ? 'Путь в облаке' : word({ k: C.st.e })); }
  if (k === 'out') { if (!outs) { outs = 1; m.draw(1); setTimeout(() => { outs = 0; if (m.on && m.tab === 'opts') m.draw(1); }, 4000); return; } outs = 0; ui.g.keep(); if (await C.leave()) return location.reload(); ui.toast('Связи нет: путь не ушёл в облако, поэтому выходить рано'); }
}
/** кто играет: имена чужие, поэтому только текстом */
export async function fill(r) {
  const b = r.querySelector('.pls'); if (!b) return; try { const L = await C.players(); if (!b.isConnected) return; b.textContent = ''; if (!L.length) b.textContent = 'Пока никого. Позови друга'; for (const p of L.slice(0, 30)) { const d = document.createElement('p'), i = (t, c) => { const s = document.createElement('span'); s.textContent = t; if (c) s.className = c; d.append(s); }; i(p.n, 'a-n' + (C.acc?.id === p.id ? ' a-me' : '')); i(p.l + ' ур.'); i(dur(p.m)); i(Date.now() - p.t < 18e4 ? 'играет' : ago(p.t), Date.now() - p.t < 18e4 ? 'a-on' : 'dm'); b.append(d); } } catch { b.textContent = 'Нет связи, список не загрузился'; }
}
