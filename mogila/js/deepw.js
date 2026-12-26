// Дно: зал за дверью под холмом. Строится самым последним и ничего в старом мире не сдвигает
import { set, AIR, BG, W, TS, ents, lib } from './world.js?v=2612260828';
const { ent } = lib;
/** дверь стоит на дне Бездны ровно под вершиной холма; зал в стороне, туда попадают только через неё */
export const GATE = { x: 1256, y: 316 }, HALL = { a: 2006, b: 2118, top: 256, y: 292, in: 2026, m: 2062, end: 2092 };
/** цель «дверь»: с карты можно попросить искру довести */
export const DOORQ = { k: 'soul', id: 'door9', t: 'Дверь с девятью замками', how: 'Самый низ Бездны, ровно под вершиной холма. В Бездну ведут доски в полу старого склепа.', x: GATE.x, y: GATE.y };
export function buildDeep() {
  for (let x = HALL.a; x < HALL.b; x++) { const e = Math.min(x - HALL.a + 1, HALL.b - x), r = e < 9 ? Math.round((1 - Math.sqrt(1 - (1 - e / 9) ** 2)) * 12) : 0; for (let y = HALL.top + r; y < HALL.y; y++) { set(x, y, AIR); BG[y * W + x] = 0; } }
  /* у двери пусто: ни врагов, ни кристаллов поперёк */ for (let i = ents.length - 1; i >= 0; i--) { const e = ents[i], x = e.x / TS, y = e.y / TS; if (y > 300 && (e.k === 'mob' && Math.abs(x - GATE.x) < 16 || e.k === 'prop' && Math.abs(x - GATE.x) < 9)) ents.splice(i, 1); }
  ent('gate9', GATE.x * TS, GATE.y * TS, {}); ent('back9', HALL.in * TS, HALL.y * TS, {}); ent('boss', HALL.m * TS, HALL.y * TS, { id: 'god' }); ent('rest9', HALL.end * TS, HALL.y * TS, {});
}
