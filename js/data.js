// Контент и формулы игры «Пепел Девяти Небес».
// Всё, что можно крутить в балансе, лежит в этом файле.

export const G = l => Math.pow(1.085, l);                       // общий рост чисел с уровнем
export const xpNeed = l => Math.round((9 + 2.6 * l + l * l * 0.07) * G(l) * 10);
export const MAX_LEVEL_PER_REALM = 10;

export const REALMS = [
  { name: 'Смертный', bonus: 0 },
  { name: 'Слуга Пепла', bonus: .10 },
  { name: 'Открытые Каналы', bonus: .22 },
  { name: 'Тихое Пламя', bonus: .36 },
  { name: 'Стальная Кровь', bonus: .52 },
  { name: 'Звёздное Ядро', bonus: .72 },
  { name: 'Владыка Склона', bonus: .96 },
  { name: 'Ступивший на Небо', bonus: 1.25 },
  { name: 'Небесный Демон', bonus: 1.65 },
];
// что нужно для прорыва в следующий предел
export const realmCost = r => ({ level: (r + 1) * MAX_LEVEL_PER_REALM, hearts: 2 + r * 2, silver: Math.round(360 * G((r + 1) * 10)) });

export const RAR = [
  { name: 'Обычное', col: '#b3a89d', mul: 1, aff: 0 },
  { name: 'Редкое', col: '#62bfae', mul: 1.22, aff: 1 },
  { name: 'Эпическое', col: '#b892e6', mul: 1.5, aff: 2 },
  { name: 'Легендарное', col: '#eda43f', mul: 1.9, aff: 3 },
  { name: 'Звёздное', col: '#ffd3ea', mul: 2.45, aff: 4 },
];

export const SLOTS = [
  { id: 'weapon', name: 'Клинок', main: 'atk', base: 9, names: ['Клинок', 'Тесак', 'Язык колокола', 'Коготь', 'Лезвие'] },
  { id: 'robe', name: 'Одеяние', main: 'hp', base: 78, names: ['Одеяние', 'Плащ', 'Халат', 'Панцирь'] },
  { id: 'bracers', name: 'Наручи', main: 'def', base: 8, names: ['Наручи', 'Обмотки', 'Перчатки'] },
  { id: 'boots', name: 'Сапоги', main: 'def', base: 5.5, names: ['Сапоги', 'Сандалии', 'Поножи'] },
  { id: 'ring', name: 'Кольцо', main: 'atk', base: 3.6, names: ['Кольцо', 'Перстень', 'Печатка'] },
  { id: 'amulet', name: 'Подвеска', main: 'hp', base: 36, names: ['Подвеска', 'Чётки', 'Бубенец'] },
];

export const AFFIX = {
  atkP: { name: 'Атака', min: 3, max: 8, pct: 1 },
  hpP: { name: 'Здоровье', min: 3, max: 9, pct: 1 },
  defP: { name: 'Защита', min: 4, max: 10, pct: 1 },
  crit: { name: 'Шанс крита', min: 1.5, max: 4, pct: 1 },
  critD: { name: 'Сила крита', min: 6, max: 15, pct: 1 },
  haste: { name: 'Скорость', min: 1.5, max: 4.5, pct: 1 },
  leech: { name: 'Похищение жизни', min: .3, max: .9, pct: 1 },
  skill: { name: 'Урон искусств', min: 4, max: 10, pct: 1 },
  boss: { name: 'Урон боссам', min: 4, max: 11, pct: 1 },
  gold: { name: 'Серебро', min: 6, max: 16, pct: 1 },
  luck: { name: 'Удача', min: 3, max: 9, pct: 1 },
};
export const STAT_NAME = { atk: 'Атака', hp: 'Здоровье', def: 'Защита' };

// Наитие: особый эффект легендарных и звёздных вещей
export const INSIGHT = {
  wave: 'Каждый четвёртый удар клинком выпускает волну',
  needle: 'Крит с шансом 25% выпускает иглу роя',
  bell: 'Рывок оставляет удар колокола',
  lotus: 'Убитый враг с шансом 20% взрывается лепестками',
  vamp: 'При здоровье ниже 35% похищение жизни утроено',
  echo: 'Искусство с шансом 20% не уходит в откат',
  star: 'Облик Демона длится на 4 секунды дольше',
  stone: 'После рывка получаемый урон снижен на 40% на 2 секунды',
};

export const SETS = {
  bell: { name: 'Погребальный звон', zone: 0, two: { hpP: 12 }, four: { defP: 25, hpP: 15 }, t2: 'Здоровье +12%', t4: 'Защита +25%, здоровье +15%' },
  cinnabar: { name: 'Киноварная клятва', zone: 1, two: { crit: 6 }, four: { critD: 45 }, t2: 'Шанс крита +6%', t4: 'Сила крита +45%' },
  frost: { name: 'Дыхание инея', zone: 2, two: { defP: 15 }, four: { skill: 30 }, t2: 'Защита +15%', t4: 'Урон искусств +30%' },
  moon: { name: 'Утонувшая луна', zone: 3, two: { leech: 1.2 }, four: { haste: 12, atkP: 12 }, t2: 'Похищение жизни +1,2%', t4: 'Скорость +12%, атака +12%' },
  star: { name: 'Кожа звезды', zone: 4, two: { atkP: 14 }, four: { boss: 35, atkP: 14 }, t2: 'Атака +14%', t4: 'Урон боссам +35%, атака +14%' },
};
export const SET_BY_ZONE = ['bell', 'cinnabar', 'frost', 'moon', 'star'];
export const SET_ADJ = { bell: 'погребального звона', cinnabar: 'киновари', frost: 'инея', moon: 'утонувшей луны', star: 'звёздной кожи' };

// ─── Искусства ──────────────────────────────────────────────────────────
export const SKILLS = [
  { id: 'crescent', name: 'Рассечение Полумесяца', lvl: 1, cd: 4.5, mul: 2.6, icon: 'crescent', desc: 'Волна клинка летит вперёд и проходит сквозь врагов.' },
  { id: 'whirl', name: 'Перламутровый Вихрь', lvl: 3, cd: 7, mul: .95, icon: 'whirl', desc: 'Шесть быстрых ударов вокруг себя. Можно двигаться.' },
  { id: 'needles', name: 'Рой Звёздных Игл', lvl: 6, cd: 8, mul: .8, icon: 'needles', desc: 'Девять самонаводящихся игл из живого пепла.' },
  { id: 'dome', name: 'Купол Безмолвия', lvl: 10, cd: 14, mul: 1.6, icon: 'dome', desc: 'Отбрасывает врагов и даёт щит на 25% здоровья.' },
  { id: 'bellfall', name: 'Падение Колокола', lvl: 15, cd: 11, mul: 5.2, icon: 'bell', desc: 'Призрачный колокол падает в точку прицела и оглушает.' },
  { id: 'mirrors', name: 'Тысяча Отражений', lvl: 22, cd: 13, mul: 1.15, icon: 'mirrors', desc: 'Восемь мгновенных выпадов по врагам рядом. Во время них ты неуязвим.' },
  { id: 'lotus', name: 'Чёрный Лотос', lvl: 30, cd: 16, mul: .75, icon: 'lotus', desc: 'Цветок стягивает врагов и ранит их 5 секунд.' },
  { id: 'harvest', name: 'Жатва Звонаря', lvl: 38, cd: 18, mul: 8.5, icon: 'harvest', desc: 'Огромный взмах. По врагам ниже 30% здоровья урон удвоен, лечит.' },
];
export const ULT = { id: 'avatar', name: 'Облик Небесного Демона', icon: 'demon', desc: 'На 10 секунд за спиной встаёт восьмирукий призрак. Урон +60%, удары бьют по площади.' };
export const skillCost = l => ({ scrolls: 1 + Math.floor(l * .8), silver: Math.round(120 * G(l * 2.6)) });

export const MERIDIANS = [
  { id: 'atkP', name: 'Меридиан Клыка', per: 1.2, icon: 'sword' },
  { id: 'hpP', name: 'Меридиан Корня', per: 1.4, icon: 'heart' },
  { id: 'defP', name: 'Меридиан Камня', per: 1.5, icon: 'shield' },
  { id: 'crit', name: 'Меридиан Искры', per: .35, icon: 'spark', max: 60 },
  { id: 'critD', name: 'Меридиан Грома', per: 1.8, icon: 'bolt' },
  { id: 'haste', name: 'Меридиан Ветра', per: .4, icon: 'wind', max: 50 },
  { id: 'skill', name: 'Меридиан Реки', per: 1.4, icon: 'wave' },
  { id: 'luck', name: 'Меридиан Звезды', per: 1.2, icon: 'star' },
];

// ─── Враги ──────────────────────────────────────────────────────────────
// look — описание внешности для models.js
export const MOBS = {
  walker: { name: 'Пепельный ходок', kind: 'human', hp: 1, atk: 1, spd: 3.1, ai: 'melee', range: 1.7, look: { skin: '#8d8580', hair: '#5b5350', robe: '#6d625f', robe2: '#3a3233', trim: '#a4653d', pants: '#2c2627', weapon: 'cleaver', style: 'bald', eyes: '#ff8a4a', hunch: .3 } },
  hound: { name: 'Могильный пёс', kind: 'beast', hp: .75, atk: .9, spd: 5.4, ai: 'charge', range: 1.6, look: { fur: '#5a4d4c', fur2: '#8b7b74', eyes: '#ff8a4a', scale: .95 } },
  mourner: { name: 'Фонарь-плакальщик', kind: 'wisp', hp: .7, atk: 1.1, spd: 2.6, ai: 'ranged', range: 9, look: { cloth: '#766a78', cloth2: '#3b3140', glow: '#ffb05e', mask: '#d9cfc4' } },
  bandit: { name: 'Разбойник Алой Повязки', kind: 'human', hp: 1.1, atk: 1, spd: 3.9, ai: 'melee', range: 1.7, look: { skin: '#c99a7a', hair: '#2b2324', robe: '#7c5b3c', robe2: '#4a3427', trim: '#d2452f', pants: '#39302c', weapon: 'sabre', style: 'topknot', band: '#d2452f' } },
  archer: { name: 'Лучница Бамбука', kind: 'human', hp: .75, atk: 1.15, spd: 3.4, ai: 'ranged', range: 10, look: { skin: '#dcb394', hair: '#3a2a28', robe: '#386a5c', robe2: '#1f3f39', trim: '#d8a24a', pants: '#2b2b29', weapon: 'bow', style: 'pony', female: 1, hat: 'straw' } },
  spider: { name: 'Бамбуковый паук', kind: 'spider', hp: .9, atk: 1, spd: 4.4, ai: 'melee', range: 1.6, look: { body: '#8a2f2a', body2: '#e09a4e', legs: '#3b2022', eyes: '#c8ff9a' } },
  wolf: { name: 'Ледяной волк', kind: 'beast', hp: .85, atk: 1, spd: 5.8, ai: 'charge', range: 1.7, look: { fur: '#a9bccb', fur2: '#eef4f6', eyes: '#6fd6ff', scale: 1.12 } },
  spearman: { name: 'Копейщик Перевала', kind: 'human', hp: 1.2, atk: 1.1, spd: 3.6, ai: 'melee', range: 2.6, look: { skin: '#cfa78f', hair: '#232028', robe: '#4f6480', robe2: '#2c3a50', trim: '#e6e2da', pants: '#25282f', weapon: 'spear', style: 'helm', helm: '#7d8797', armor: '#8b96a6' } },
  rimegolem: { name: 'Инеевый голем', kind: 'golem', hp: 2.4, atk: 1.6, spd: 2.2, ai: 'slam', range: 2.6, look: { rock: '#8fa9bd', rock2: '#dfeaf0', core: '#6fd6ff', scale: 1.15 } },
  priestess: { name: 'Лотосовая жрица', kind: 'human', hp: .9, atk: 1.25, spd: 3.2, ai: 'ranged', range: 10, look: { skin: '#c9d3d6', hair: '#1f2a3b', robe: '#d9d3e6', robe2: '#6f78a8', trim: '#ef8fae', pants: '#3a3f58', weapon: 'staff', style: 'long', female: 1, eyes: '#8ff0ff' } },
  pondguard: { name: 'Страж пруда', kind: 'human', hp: 1.6, atk: 1.2, spd: 3.3, ai: 'slam', range: 2.4, look: { skin: '#6b8f92', hair: '#20343a', robe: '#285560', robe2: '#16323b', trim: '#c9a65a', pants: '#16262c', weapon: 'hammer', style: 'helm', helm: '#b88a42', armor: '#3b7078', scale: 1.18 } },
  drowned: { name: 'Утопленный огонёк', kind: 'wisp', hp: .7, atk: 1.15, spd: 3.2, ai: 'ranged', range: 9, look: { cloth: '#3e5f7a', cloth2: '#1b2c44', glow: '#8ff0ff', mask: '#e8eef2' } },
  shard: { name: 'Звёздный осколок', kind: 'wisp', hp: .8, atk: 1.3, spd: 3.8, ai: 'ranged', range: 9, look: { cloth: '#5b4a63', cloth2: '#2a2030', glow: '#ffc4ea', mask: '#ffffff', nacre: 1 } },
  nacreguard: { name: 'Перламутровый страж', kind: 'golem', hp: 2.6, atk: 1.7, spd: 2.5, ai: 'slam', range: 2.7, look: { rock: '#3b3037', rock2: '#6a5661', core: '#ffc4ea', nacre: 1, scale: 1.25 } },
  fallen: { name: 'Падший мастер', kind: 'human', hp: 1.3, atk: 1.3, spd: 4.4, ai: 'charge', range: 2, look: { skin: '#a08f98', hair: '#e2d8dd', robe: '#40303c', robe2: '#1e161d', trim: '#ffc4ea', pants: '#1a1418', weapon: 'sabre', style: 'long', eyes: '#ffc4ea', cape: '#4a3040' } },
};

export const BOSSES = {
  ringer: { name: 'Звонарь Без Лица', title: 'Хранитель погоста', kind: 'human', r: 1.1, spd: 3, moves: ['cone', 'ring', 'rain'], look: { skin: '#4a4244', hair: '#2a2426', robe: '#4b4147', robe2: '#241d21', trim: '#c9713a', pants: '#1c1719', weapon: 'bellhammer', style: 'hood', hood: '#3a3136', mask: '#cfc3b6', eyes: '#ff8a4a', cape: '#33292f', scale: 2.1 }, set: 'bell' },
  needles: { name: 'Госпожа Тысячи Игл', title: 'Хозяйка бамбука', kind: 'human', r: .9, spd: 4.6, moves: ['barrage', 'charge', 'lines', 'cone'], look: { skin: '#ead0c2', hair: '#1e1516', robe: '#a52f2a', robe2: '#4e1518', trim: '#f0b75a', pants: '#2a1214', weapon: 'fan', style: 'crown', female: 1, cape: '#c4473a', scale: 1.75 }, set: 'cinnabar' },
  general: { name: 'Генерал Белая Кость', title: 'Тот, кто держит перевал', kind: 'human', r: 1.2, spd: 3.6, moves: ['charge', 'cone', 'ring', 'summon'], look: { skin: '#dfe4e6', hair: '#f0f3f5', robe: '#3e5470', robe2: '#1e2b40', trim: '#dfe9f0', pants: '#1b2433', weapon: 'glaive', style: 'helm', helm: '#d9e2e8', armor: '#c3cfd8', horns: '#f0f3f5', eyes: '#6fd6ff', cape: '#54708f', scale: 2.2 }, set: 'frost' },
  abbot: { name: 'Настоятель Лунной Глади', title: 'Ушедший под воду', kind: 'human', r: 1, spd: 3.2, moves: ['rain', 'barrage', 'ring', 'lines', 'summon'], look: { skin: '#a9c0c4', hair: '#dfe8ee', robe: '#c9c6e4', robe2: '#4b568c', trim: '#f2a4bf', pants: '#2c3357', weapon: 'staff', style: 'hat', hat: 'abbot', eyes: '#8ff0ff', cape: '#7d88c2', beard: 1, scale: 2.1 }, set: 'moon' },
  vessel: { name: 'Первый Сосуд', title: 'Прежний Небесный Демон', kind: 'human', r: 1.2, spd: 4.8, moves: ['charge', 'cone', 'barrage', 'rain', 'ring', 'lines'], look: { skin: '#5f4c5a', hair: '#ffffff', robe: '#2a1e28', robe2: '#120c11', trim: '#ffc4ea', pants: '#0f0a0e', weapon: 'starblade', style: 'long', horns: '#ffd9f0', eyes: '#ffffff', nacre: 1, cape: '#3d2938', scale: 2.3 }, set: 'star' },
  imugi: { name: 'Имуги Чёрных Вод', title: 'Мировой босс', kind: 'imugi', r: 2, spd: 6, moves: ['rain', 'barrage', 'ring', 'lines'], look: {}, set: null },
};

// ─── Зоны ───────────────────────────────────────────────────────────────
export const ZONES = [
  { id: 'grave', name: 'Погост Пепельных Колоколов', lv: [1, 10], mobs: ['walker', 'hound', 'mourner'], boss: 'ringer', bg: 'Здесь хоронили звонарей. Теперь звонят они.',
    th: { fog: '#8c7480', sky: '#c49a8f', ground: '#6b5a5c', hemiG: '#4a3a48', sun: '#ffc99a', sunI: 2.5, g1: '#77676a', g2: '#5a4b52', g3: '#8f7c78', path: '#a08d85', grass: '#8a6a5c', grass2: '#c48a5a', trees: 'persimmon', props: ['tomb', 'tomb', 'bellpost', 'lantern'], air: 'ash', root: 146.8 } },
  { id: 'bamboo', name: 'Киноварный Бамбук', lv: [10, 20], mobs: ['bandit', 'archer', 'spider'], boss: 'needles', bg: 'Бамбук покраснел в ту ночь, когда лес присягнул крови.',
    th: { fog: '#5f8a7c', sky: '#d9c79a', ground: '#4a6a55', hemiG: '#2c4a40', sun: '#ffe2ae', sunI: 2.7, g1: '#5c7355', g2: '#3f5a48', g3: '#8a8a58', path: '#b59a6c', grass: '#4f7a55', grass2: '#a8b060', trees: 'bamboo', props: ['lantern', 'rock', 'stump', 'rock'], air: 'leaf', root: 164.8 } },
  { id: 'pass', name: 'Перевал Спящего Инея', lv: [20, 30], mobs: ['wolf', 'spearman', 'rimegolem'], boss: 'general', bg: 'Армия замёрзла стоя. Приказа отступать не было.',
    th: { fog: '#a9c0d2', sky: '#e8eef2', ground: '#8fa6b8', hemiG: '#5a7088', sun: '#fff0dc', sunI: 2.3, g1: '#dbe6ec', g2: '#a9bfd0', g3: '#f4f8fa', path: '#93a7b5', grass: '#8ba6b0', grass2: '#dfeaf0', trees: 'pine', props: ['banner', 'rock', 'icespike', 'icespike'], air: 'snow', root: 130.8 } },
  { id: 'moon', name: 'Сады Утонувшей Луны', lv: [30, 45], mobs: ['priestess', 'pondguard', 'drowned'], boss: 'abbot', bg: 'Монахи хотели удержать отражение луны. Удержали.', water: 1,
    th: { fog: '#2c3a66', sky: '#7d8fd0', ground: '#2f4a5c', hemiG: '#1c2a4a', sun: '#c6d4ff', sunI: 2.2, g1: '#33505c', g2: '#263d50', g3: '#4c6a6a', path: '#7a86a0', grass: '#2f5a5e', grass2: '#6f9a8a', trees: 'willow', props: ['lantern', 'lotus', 'lotus', 'rock'], air: 'firefly', root: 138.6, night: 1 } },
  { id: 'crater', name: 'Кратер Упавшей Звезды', lv: [45, 60], mobs: ['shard', 'nacreguard', 'fallen'], boss: 'vessel', bg: 'Триста лет назад сюда упало то, что теперь живёт в тебе.',
    th: { fog: '#4a2f4a', sky: '#e0a8c8', ground: '#4a3444', hemiG: '#2c1a2c', sun: '#ffd0e4', sunI: 2.4, g1: '#41303b', g2: '#2b1f28', g3: '#5e4653', path: '#6e5564', grass: '#6a4a62', grass2: '#d9a0c4', trees: 'crystal', props: ['crystal', 'rock', 'crystal', 'rock'], air: 'star', root: 123.5, night: 1 } },
];
export const HUB = { id: 'hub', name: 'Двор Пепла', th: { fog: '#7c5a62', sky: '#f0b48c', ground: '#6a5358', hemiG: '#4a3444', sun: '#ffc08a', sunI: 2.7, g1: '#75625f', g2: '#5c4a4e', g3: '#8d7770', path: '#a99788', grass: '#7a6658', grass2: '#c98d58', trees: 'persimmon', props: ['lantern'], air: 'ash', root: 146.8 } };
export const RAID_TH = { ...ZONES[3].th, fog: '#1f3a48', sky: '#6fb0b8', sun: '#bfeee6', air: 'firefly', trees: 'willow', props: ['rock'], path: '#5a7a80', root: 110 };
export const TOWER_TH = { ...ZONES[4].th, trees: 'none', props: ['lantern'], fog: '#3a2f55', sky: '#b9a6e8', sun: '#ffe0c8', root: 155.6 };
export const ARENA_TH = { ...HUB.th, trees: 'none', props: ['banner'], fog: '#5a3a3a', root: 164.8 };

export const TOWER_AFFIX = [
  { id: 'swift', name: 'Стремительные', desc: 'враги на 35% быстрее' },
  { id: 'thick', name: 'Толстокожие', desc: 'здоровье врагов +50%' },
  { id: 'rage', name: 'Яростные', desc: 'урон врагов +40%' },
  { id: 'burst', name: 'Взрывные', desc: 'враги взрываются при смерти' },
  { id: 'horde', name: 'Орда', desc: 'врагов в полтора раза больше' },
];

// ─── Отголоски (гача-спутники) ──────────────────────────────────────────
export const ECHOES = [
  { id: 'rok', name: 'Рок', title: 'Каменотёс', star: 3, role: 'tank', bonus: { defP: 4 }, look: { skin: '#b98a6c', hair: '#3b2e2a', robe: '#7a6a58', robe2: '#443a31', trim: '#c9b28a', pants: '#352d27', weapon: 'hammer', style: 'topknot', scale: 1.1 }, q: 'Стена тоже когда-то была горой.' },
  { id: 'sori', name: 'Сори', title: 'Травница', star: 3, role: 'heal', bonus: { hpP: 4 }, look: { skin: '#e8c4a8', hair: '#6a4630', robe: '#7da06a', robe2: '#46663f', trim: '#f3e2b0', pants: '#4a4a38', weapon: 'staff', style: 'pony', female: 1 }, q: 'Горькое помогает. Очень горькое помогает быстрее.' },
  { id: 'duk', name: 'Дук', title: 'Беглый стражник', star: 3, role: 'melee', bonus: { atkP: 3 }, look: { skin: '#c99a7a', hair: '#221d1c', robe: '#4a5a78', robe2: '#2a3448', trim: '#b0b8c4', pants: '#23262d', weapon: 'spear', style: 'helm', helm: '#6e7788', armor: '#7c8798' }, q: 'Я не сбежал. Я сменил пост.' },
  { id: 'nari', name: 'Нари', title: 'Воровка бумажных птиц', star: 3, role: 'ranged', bonus: { gold: 8 }, look: { skin: '#e0b494', hair: '#8a3a2c', robe: '#c98a3c', robe2: '#6a4420', trim: '#fff0d0', pants: '#40301f', weapon: 'fan', style: 'pony', female: 1, scale: .92 }, q: 'Кошелёк сам прыгнул. Я только подставила рукав.' },
  { id: 'mun', name: 'Мун', title: 'Слепой лучник', star: 3, role: 'ranged', bonus: { crit: 1.2 }, look: { skin: '#c7a184', hair: '#8d8a88', robe: '#565a66', robe2: '#30333d', trim: '#d9d4c8', pants: '#282a30', weapon: 'bow', style: 'long', band: '#e8e2d6' }, q: 'Мишень всегда громче лука.' },
  { id: 'pae', name: 'Пэ', title: 'Пепельный монах', star: 3, role: 'melee', bonus: { luck: 5 }, look: { skin: '#a88470', hair: '#a88470', robe: '#a4653d', robe2: '#5a3524', trim: '#e6c998', pants: '#3a2a22', weapon: 'staff', style: 'bald', beads: 1 }, q: 'Молчу девятый год. Ой.' },
  { id: 'hwaran', name: 'Хваран', title: 'Танцовщица с углями', star: 4, role: 'melee', bonus: { atkP: 6, haste: 2 }, look: { skin: '#e6b796', hair: '#3a1416', robe: '#d2562f', robe2: '#7a1f1e', trim: '#ffd27a', pants: '#4a1a1c', weapon: 'dual', style: 'crown', female: 1, cape: '#e8803c' }, q: 'Не гаси огонь. Пригласи его.' },
  { id: 'sohak', name: 'Сохак', title: 'Белый журавль', star: 4, role: 'heal', bonus: { hpP: 8, leech: .4 }, look: { skin: '#efd8c8', hair: '#f4f1ec', robe: '#f1ede6', robe2: '#9aa6b0', trim: '#d2452f', pants: '#4a4e55', weapon: 'fan', style: 'long', cape: '#ffffff' }, q: 'Я лечу раны. Гордость зашивайте сами.' },
  { id: 'cheolgu', name: 'Чхольгу', title: 'Железная черепаха', star: 4, role: 'tank', bonus: { defP: 8, hpP: 4 }, look: { skin: '#a47c62', hair: '#2a2422', robe: '#2f5a50', robe2: '#183630', trim: '#c9a65a', pants: '#1c2a27', weapon: 'hammer', style: 'helm', helm: '#4a7a6c', armor: '#3e6e62', scale: 1.22 }, q: 'Медленно? Зато один раз.' },
  { id: 'yeon', name: 'Ёнбин', title: 'Ледяная струна', star: 4, role: 'ranged', bonus: { crit: 2.5, critD: 8 }, look: { skin: '#e9e2ea', hair: '#9cc4dc', robe: '#b9d3e4', robe2: '#4f7596', trim: '#ffffff', pants: '#34495e', weapon: 'bow', style: 'long', female: 1, eyes: '#6fd6ff' }, q: 'Тише. Слышно, как трескается твой план.' },
  { id: 'kkachi', name: 'Каччи', title: 'Сорочий вестник', star: 4, role: 'melee', bonus: { luck: 8, gold: 10 }, look: { skin: '#d8ad8e', hair: '#17181f', robe: '#23242e', robe2: '#11121a', trim: '#f2f2f2', pants: '#15161c', weapon: 'dual', style: 'spiky', cape: '#e9e9ee', scale: .95 }, q: 'Две новости. Обе я уже продал.' },
  { id: 'arang', name: 'Аран', title: 'Невеста Колодца', star: 5, role: 'ranged', bonus: { skill: 14, crit: 3 }, look: { skin: '#d6e2e8', hair: '#14202c', robe: '#dfe9ee', robe2: '#3d7c8c', trim: '#ef8fae', pants: '#2a4a56', weapon: 'staff', style: 'crown', female: 1, eyes: '#8ff0ff', cape: '#a5dbe0' }, q: 'Я ждала на дне. Там удивительно хорошо думается.' },
  { id: 'bulgae', name: 'Пульгэ', title: 'Пёс, укусивший солнце', star: 5, role: 'melee', bonus: { atkP: 14, critD: 15 }, look: { skin: '#9a5a40', hair: '#ff9a3c', robe: '#5a1f1c', robe2: '#2a0f10', trim: '#ffb84a', pants: '#24100f', weapon: 'claws', style: 'spiky', horns: '#ffcf7a', eyes: '#ffd76a', cape: '#b03a22', scale: 1.08 }, q: 'Солнце горячее. Луна холодная. Ты — съедобный?' },
  { id: 'jangin', name: 'Чанъин', title: 'Кузнец, продавший тень', star: 5, role: 'tank', bonus: { defP: 14, hpP: 10 }, look: { skin: '#5a4a48', hair: '#d9d4cc', robe: '#38303a', robe2: '#1b161d', trim: '#ff9a5a', pants: '#171318', weapon: 'bellhammer', style: 'topknot', beard: 1, armor: '#6a5a66', eyes: '#ff9a5a', scale: 1.2 }, q: 'Тень мне не нужна. Я теперь сам — где темно.' },
  { id: 'byeol', name: 'Пёль', title: 'Дочь кратера', star: 5, role: 'heal', bonus: { hpP: 10, atkP: 8, luck: 8 }, look: { skin: '#f2dfe8', hair: '#ffd9ef', robe: '#6d5a8c', robe2: '#33264a', trim: '#ffffff', pants: '#2a2038', weapon: 'starblade', style: 'long', female: 1, nacre: 1, eyes: '#ffffff', cape: '#c9a6e0' }, q: 'Когда я упала, вы все ещё были обезьянами. Милыми.' },
];
export const ROLE = { tank: 'Защитник', heal: 'Лекарь', melee: 'Боец', ranged: 'Стрелок' };
export const GACHA = { cost: 160, five: .02, four: .13, pity5: 60, soft: 45, pity4: 10 };

// ─── Сюжет ──────────────────────────────────────────────────────────────
export const NPC = {
  nine: { name: 'Девятая', who: 'голос в крови', look: null },
  hero: { name: '', who: '', look: 'hero' },
  bom: { name: 'Кузнец Бом', who: 'Двор Пепла', look: { skin: '#a97a5c', hair: '#4a4240', robe: '#6a4a38', robe2: '#33241d', trim: '#d98a4a', pants: '#2b211d', weapon: 'hammer', style: 'bald', beard: 1, scale: 1.12 } },
  ok: { name: 'Писарь Ок', who: 'Двор Пепла', look: { skin: '#dcb79c', hair: '#2a2628', robe: '#4c7a72', robe2: '#28443f', trim: '#efe2c4', pants: '#2a2f2e', weapon: 'none', style: 'hat', hat: 'gat', female: 1 } },
  dan: { name: 'Старуха Дан', who: 'последняя монахиня Двора', look: { skin: '#c9a48c', hair: '#dcd6d0', robe: '#8b7c86', robe2: '#4c414b', trim: '#c9713a', pants: '#352d34', weapon: 'staff', style: 'topknot', female: 1, scale: .9 } },
};
export const STORY = {
  intro: [
    ['dan', 'Триста лет колокол этого двора молчал. А сегодня ночью ударил сам. И ты встал из-под его обломков.'],
    ['hero', 'Я чистил его от пепла. Потом он упал. На меня.'],
    ['nine', 'Уточнение: ты умер. На четыре минуты. Я исправила. Не благодари, мне нужны были ноги.'],
    ['hero', 'Кто это сказал?'],
    ['dan', 'Значит, она говорит с тобой. Звёздный пепел живой, мальчик. Девять осколков упали с неба. Восемь забрали сильные. Девятый проспал в колоколе.'],
    ['nine', 'Не проспал. Ждал приличного носителя. Дождался тебя. Бывает.'],
    ['dan', 'Когда-то наш двор звал своего главу Небесным Демоном. Девять Небес сожгли нас за одно это имя. Верни его.'],
    ['nine', 'План: собрать остальных меня, вырасти, стать самым страшным существом под небом. Начнём с кладбища за воротами.'],
  ],
  z0: [['nine', 'Погост. Мертвецы ходят по кругу, как посетители в чиновничьей приёмной. Бей, пока не остановятся.'], ['hero', 'Я звонарь, а не боец.'], ['nine', 'Ты махал колотушкой одиннадцать лет. Разница в мишени.']],
  b0: [['nine', 'Во мне стало больше меня. Приятно. Осколок звонаря был первым.'], ['hero', 'Он звонил и звонил. Он кого-то звал.'], ['nine', 'Тебя. Он узнал колокол в твоей руке. Не думай об этом. Думай о бамбуке.']],
  z1: [['ok', 'Лес к югу держит Госпожа Тысячи Игл. Сборщиков налогов она возвращает. По частям.'], ['nine', 'Мне нравится её отчётность.']],
  b1: [['hero', 'Она сказала, что Небеса обещали ей покой, если она удержит лес.'], ['nine', 'Небеса всем обещают покой. Это самый дешёвый товар: его не надо доставлять.']],
  z2: [['dan', 'На перевале стоит армия, которая шла нас спасать. Она опоздала на один снегопад.'], ['hero', 'Они живы?'], ['nine', 'Они исполнительны. Это хуже.']],
  b2: [['nine', 'Генерал отдал тебе честь, прежде чем рассыпаться. Я записала.'], ['hero', 'Зачем?'], ['nine', 'Учусь. У вас это, кажется, важно.']],
  z3: [['ok', 'Монастырь ушёл под воду вместе с монахами. По ночам оттуда приходят письма. Сухие.'], ['nine', 'Там два моих осколка. И один очень упрямый старик.']],
  b3: [['nine', 'Осталось одно место. Кратер. Место, где я упала.'], ['hero', 'Ты боишься?'], ['nine', 'Я считаю. Просто сейчас числа не сходятся.']],
  z4: [['nine', 'Там сидит Первый Сосуд. Прежний Небесный Демон. Он впустил звезду целиком и не оставил места себе.'], ['hero', 'А ты?'], ['nine', 'Я оставила. Видишь, споришь со мной — значит, ты ещё здесь.']],
  b4: [['hero', 'Он улыбался. Перед самым концом.'], ['nine', 'Он триста лет ждал, кому отдать имя. Теперь оно твоё. Почти.'], ['dan', 'Титул не берут с мёртвого тела. Башня Девяти Небес открыта. Поднимайся и бери.'], ['nine', 'У башни нет верхнего этажа. Я проверила. Нам понадобится больше риса.']],
};

export const DAILY = [
  { id: 'kill', text: 'Победить врагов', n: 120, tears: 60 },
  { id: 'elite', text: 'Победить элитных врагов', n: 5, tears: 40 },
  { id: 'boss', text: 'Победить боссов', n: 2, tears: 60 },
  { id: 'forge', text: 'Усилить вещи в кузне', n: 5, tears: 30 },
  { id: 'tower', text: 'Пройти этажи башни', n: 3, tears: 50 },
  { id: 'raid', text: 'Завершить рейд на Имуги', n: 1, tears: 80 },
  { id: 'arena', text: 'Победить на арене', n: 2, tears: 40 },
];
// бесконечные достижения: порог растёт, награда тоже
export const ACHIEVE = [
  { id: 'kill', name: 'Жнец', text: 'врагов побеждено', base: 100, grow: 2.2, tears: 60 },
  { id: 'boss', name: 'Охотник на владык', text: 'боссов побеждено', base: 5, grow: 1.8, tears: 90 },
  { id: 'elite', name: 'Гроза избранных', text: 'элитных побеждено', base: 10, grow: 2, tears: 60 },
  { id: 'tower', name: 'Восходящий', text: 'лучший этаж башни', base: 5, grow: 0, step: 5, tears: 120 },
  { id: 'raid', name: 'Укротитель', text: 'рейдов завершено', base: 2, grow: 1.9, tears: 100 },
  { id: 'arena', name: 'Дуэлянт', text: 'побед на арене', base: 3, grow: 1.8, tears: 80 },
  { id: 'forge', name: 'Подмастерье Бома', text: 'усилений в кузне', base: 10, grow: 2, tears: 50 },
  { id: 'legend', name: 'Коллекционер', text: 'легендарных и звёздных вещей найдено', base: 3, grow: 1.9, tears: 90 },
];

// ─── Симуляция других игроков ───────────────────────────────────────────
export const BOT_A = ['Ржавый', 'Тихий', 'Лунный', 'Злой', 'Старый', 'Бумажный', 'Рисовый', 'Сонный', 'Кривой', 'Мокрый', 'Голодный', 'Седьмой', 'Снежный', 'Вредный', 'Каменный', 'Медный', 'Ночной', 'Пьяный', 'Острый', 'Последний'];
export const BOT_B = ['Карп', 'Тигр', 'Журавль', 'Монах', 'Веер', 'Дракон', 'Кролик', 'Фонарь', 'Ястреб', 'Чайник', 'Гвоздь', 'Барсук', 'Мастер', 'Призрак', 'Кабан', 'Филин', 'Меч', 'Ворон', 'Лис', 'Корень'];
export const BOT_N = ['xKimchi', 'Vasya_Murim', 'sadlotus', 'Kolokol', 'GrindOrDie', 'Мамин_культиватор', 'НеТроньФарм', 'afk_na_pogoste', 'Дед_с_мечом', 'Pelmen', 'Нефритыч', 'ultra_monk', 'ЗаварилДошик', 'ProstoLex', 'Хочу_спать', '4aynik'];
export const GUILDS = ['Чай', 'Ночь', 'Сталь', 'Рис', 'Туман', 'Гром'];
export const CHAT = [
  'кто на имуги? нужен хил', 'дроп на перевале вообще живой или нет', 'опять слил +12, пойду подышу', 'продам наручи, недорого, почти целые',
  'звонарь в круге два бьёт больно, берегите рывок', 'подскажите куда вливать меридианы', 'в искру до 60 и не думай', 'три часа фарма и одно кольцо. красивое',
  'гайз а у башни есть потолок?', 'нет потолка, есть только боль', 'ищу гильдию, играю вечером, не токсик', 'лотос + вихрь это просто косилка',
  'выбил Каччи, он ворует мой опыт?', 'у кого сет киновари 4/4, как ощущения', 'критует так что мышка вспотела', 'генерал отдаёт честь перед смертью, я плакал',
  'кто оставил аутобой у босса, вы герой', 'го арена, ставлю репутацию', 'не го, у меня её нет', 'девятая сегодня опять хамит', 'обожаю её', 
  'копите слёзы до гаранта, не будьте мной', 'сколько мощи надо на кратер?', 'много', 'ночью в садах красиво, просто стою смотрю', 'пойду поем и вернусь на десять часов',
];
