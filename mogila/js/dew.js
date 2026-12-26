// Утренняя роса: на рассвете клинки холма мокрые. Вытри, и клинок назовёт имя того, кто под ним лежит
import * as ST from './state.js?v=2612260755'; import { sfx } from './audio.js?v=2612260755'; import { OUT } from './sun.js?v=2612260755';
const R = (a, b) => a + Math.random() * (b - a), DAY = 7;
/** имя и то, что помнит его клинок */
export const NAMES = [
  ['Пак Чо, мечник', 'Проиграл один раз. Этого хватило.'], ['Сон Мён, копейщица', 'Держала мост. Мост стоит до сих пор.'], ['Ли Хван, старший', 'Ушёл за водой. Сказал, что быстро.'], ['Ли Хван, младший', 'Пошёл искать брата.'], ['Тётка Кым', 'Сорок лет рубила этим ножом капусту. А потом пришли они.'], ['Чан И, переписчик', 'Меч был чужой. А руки дрожали свои.'],
  ['Вдова Со', 'Пришла забрать мужа. Осталась рядом.'], ['Монах без имени', 'Обещал никого не убивать. Сдержал.'], ['Хон Гиль, вор', 'Украл этот меч. Вернул, как видишь.'], ['Близнецы Чи', 'Один меч на двоих. И место одно.'], ['У, армейский повар', 'Войско сыто. Остальное не моя забота.'], ['Кан Тэ, левша', 'Все ждали справа.'],
  ['Старик Пё, точильщик', 'Точил чужие мечи. Свой забыл.'], ['Мальчик с флажком', 'Флажок целый.'], ['Им Со Ра', 'Пела перед боем. После боя пели о ней.'], ['Ю Бом, охотник', 'Тигр тоже где-то тут.'], ['Тот, кто смеялся', 'Жаль, шутку не дослушали.'], ['Но Сук', 'Первый бой. Он же последний.'],
  ['Лекарь Бан', 'Перевязал всех. Себя не успел.'], ['Капитан девятой стражи', 'Рассвет в шесть. Проверь посты.'], ['Мастер О', 'Учил, что уходить надо вовремя. Ученики ушли.'], ['Невеста из Соронга', 'Платье в сундуке. Сундук под яблоней.'], ['Кузнец без клейма', 'Хорошему мечу клеймо ни к чему.'], ['Сон Чжин', 'Ждал письма. Если придёт, прочти вслух.'],
  ['Ма, игрок', 'Ставил на красное.'], ['Молчаливый Пу', '…'], ['Дозорный с сосны', 'Увидел их первым. Крикнул. Успели все, кроме меня.'], ['Рю Ын', 'Двенадцать побед. Тринадцатого жалко, молодой был.'], ['Дед Хон, барабанщик', 'Барабан слышно до сих пор. Приложи ухо.'], ['Человек из чужой страны', 'Имени никто не выговорил. Спасибо, что вытер.'],
  ['Кён, предатель', 'Я передумал. Поздно, но передумал.'], ['Мать троих', 'Их зовут Су, Ён и Бок. Дверь не запирайте.'], ['Двое с одной монетой', 'Кидали, кому идти первым. Монета встала на ребро.'], ['Ким, просто Ким', 'Ничего особенного. Жил, любил дождь.'], ['Сын мельника', 'Отец просил вернуться к жатве. Какой сейчас месяц?'],
  ['Сторож до тебя', 'Тряпка сохнет на третьей ветке.']];
export const names = () => ST.S.nms ||= [];
export class Dew {
  constructor(g) { this.g = g; this.L = new Map(); this.n = 0; this.w = new Set(); this.tk = 0; this.t = 0; }
  get on() { const g = this.g; return g.region === 'tomb' && !!OUT.tomb && g.sun.ph() === 'd' && !g.under() && !g.tr && ST.S.q >= 2; }
  clear() { for (const o of [...this.L.values()]) o.destroy(); this.L.clear(); }
  update(dt) {
    const g = this.g; this.t += dt; if (!this.on) { if (this.L.size) this.clear(); if (g.sun.ph('tomb') !== 'd') { this.n = 0; this.w.clear(); } return; }
    if ((this.tk -= dt) <= 0) { this.tk = .5; for (const [i, o] of this.L) if (!g.live.has(i)) { o.destroy(); this.L.delete(i); } for (const i of g.live.keys()) { if (this.L.size + this.n >= DAY) break; const e = g.ents[i]; if (e.k !== 'prop' || !/^sw[1-6]$/.test(e.p) || this.L.has(i) || this.w.has(i) || i * 7919 % 7 > 2) continue; this.L.set(i, this.mk(e)); } }
    for (const o of this.L.values()) { o.gl.setAlpha(.20 + .10 * Math.sin(this.t * 2.4 + o.x)); if (Math.random() < dt * 3.4) { const q = g.fx.dot(o.x + R(-5, 5), o.y - R(8, 44), 0, R(6, 16), Math.random() < .5 ? 0xffffff : 0xbfe4ff, R(.4, .9), 30, 1); if (q) q.bl = 1; } }
  }
  mk(e) { const g = this.g, gl = g.add.image(e.x, e.y - 24, 'glows').setTint(0xa8dcff).setBlendMode(1).setDepth(13).setAlpha(.2).setScale(.8), o = { e: { k: 'dew', i: e.i }, x: e.x, y: e.y, gl, use: 'Стереть росу', destroy: () => { gl.destroy(); g.things.delete(o); } }; g.things.add(o); return o; }
  /** стёр: имя, если новое, и утренняя малость */
  wipe(o) {
    const g = this.g, S = ST.S, h = g.hero, N = names(), i = o.e.i, ic = k => g.ui.ic(k); o.destroy(); this.L.delete(i); this.w.add(i); this.n++; h.dir = Math.sign(o.x - h.x) || h.dir; h.do1('pick'); sfx('glim'); for (let k = 0; k < 18; k++) g.fx.dot(o.x + R(-7, 7), o.y - R(6, 46), R(-36, 36), R(-70, 10), k % 3 ? 0xa8dcff : 0xffffff, R(.4, .9), 420, k % 4 ? 1 : 2, 1);
    const last = NAMES.length - 1, free = NAMES.map((_, k) => k).filter(k => !N.includes(k) && (k !== last || N.length >= last)); if (free.length) { const k = free[Math.floor(R(0, free.length))], [n, t] = NAMES[k]; N.push(k); S.tears += 2; S.years += .2; g.ui.toast(`<div class="s-nt"><b>${n}</b>«${t}»</div>`); if (N.length === 1) g.time.delayedCall(4600, () => g.vox.say('Они говорят. Триста лет я думал, что это ветер.', 1)); for (const [m, v] of [[12, 15], [24, 25]]) if (N.length === m) g.time.delayedCall(1500, () => { S.silk += v; g.ui.toast(`Имён холма уже ${m} из ${NAMES.length}: ${ic('silk')} +${v}`); g.ui.dirty = 1; }); if (N.length === NAMES.length) g.time.delayedCall(2600, () => this.all()); } else { S.silver += 20 + S.lvl * 6; g.ui.gain('silver', 20 + S.lvl * 6); }
    ST.gainXp(ST.need(S.lvl) * .012, g); if (this.n === DAY) g.time.delayedCall(2200, () => g.ui.toast('Роса стёрта. Утро прошло не зря')); g.ui.dirty = 1; ST.save();
  }
  all() { const g = this.g, S = ST.S, ic = k => g.ui.ic(k); g.ui.talk([['', 'Последняя капля. Клинок под рукой холодный и очень знакомый.'], ['hero', '«Тряпка сохнет на третьей ветке». Это же я вешал.'], ['blade', 'Тридцать шесть. Я всегда знал, сколько их. А кто они, узнал от тебя.'], ['hero', 'Теперь мы оба знаем.'], ['blade', 'Теперь их можно звать по именам. Утром. Когда вытираешь.']], () => { S.years += 20; S.tears += 60; S.silk += 30; g.hero.refresh(); g.ui.toast(`Имена холма: ${ic('years')} +20 &nbsp; ${ic('tear')} +60 &nbsp; ${ic('silk')} +30`); sfx('realm'); g.fx.pillar('ice', g.hero.x, g.hero.y); g.ui.dirty = 1; ST.save(); }); }
}
