import Phaser from '../lib/phaser.js?v=425fc6d0';
import * as WD from './world.js?v=2612252337'; import './places.js?v=2612252337'; import * as TR from './terrain.js?v=2612252337';
import { Game } from './game.js?v=2612252337'; import { UI } from './ui.js?v=2612252337'; import * as ST from './state.js?v=2612252337';
// ── экран: целое число физических точек на арт-пиксель, в портрете поворот ──
const app = document.getElementById('app'), q = new URLSearchParams(location.search); export const view = { w: 699, h: 322, p: 1.3333, k: 1, top: 0, rot: false }; const TCH = matchMedia('(pointer:coarse)');
export function layout() {
  if (view.hold) return;
  const vw = innerWidth, vh = innerHeight, dpr = devicePixelRatio || 1, up = vh > vw * 1.05, rot = up && TCH.matches; const cw = rot ? vh : vw, ch = rot ? vw : up ? Math.round(vw * .6) : vh; let s = Math.max(1, Math.min(8, Math.floor(ch * dpr / 268))) || 1; if (ch * dpr / s > 400) s++; view.w = Math.ceil(cw * dpr / s / 2) * 2; view.h = Math.ceil(ch * dpr / s / 2) * 2;
  // K: интерфейс нарисован под телефон, на мониторе и планшете #app увеличен целиком, а все размеры внутри считаются в его точках
  const K = Math.max(1, Math.min(cw / 1120, ch / 520)), D = dpr * K, P = s / D; view.rot = rot; view.k = K; view.top = up && !rot ? (vh - ch) >> 1 : 0; view.p = P; view.cw = cw / K; view.ch = ch / K;
  app.className = rot ? 'rot' : ''; app.style.top = view.top + 'px'; app.style.width = view.cw + 'px'; app.style.height = view.ch + 'px'; app.style.transform = [rot && `translateX(${vw}px) rotate(90deg)`, K > 1 && `scale(${K})`].filter(Boolean).join(' '); document.documentElement.style.setProperty('--k', K); app.style.setProperty('--p', P + 'px'); app.style.setProperty('--b', (P <= 1.6 ? P : Math.max(1, K > 1 ? Math.round(1.45 * D) : Math.floor(1.5 * D)) / D) + 'px');
  if (view.game) { view.game.scale.resize(view.w, view.h); const c = view.game.canvas; c.style.width = view.w * P + 'px'; c.style.height = view.h * P + 'px'; }
}
export const toApp = e => view.rot ? { x: e.clientY / view.k, y: (innerWidth - e.clientX) / view.k } : { x: e.clientX / view.k, y: (e.clientY - view.top) / view.k };
const boot = async () => {
  layout(); let last = 0; const re = () => { clearTimeout(last); last = setTimeout(layout, 60); }; addEventListener('resize', re); addEventListener('orientationchange', () => { re(); setTimeout(layout, 400); });
  for (const e of ['gesturestart', 'gesturechange', 'dblclick', 'contextmenu']) document.addEventListener(e, v => v.preventDefault(), { passive: false }); document.addEventListener('touchmove', v => { if (!v.target.closest?.('.scroll')) v.preventDefault(); }, { passive: false });
  const gl = document.createElement('canvas').getContext('webgl2') || document.createElement('canvas').getContext('webgl'); if (!gl) window.noGL = 1; const g = view.game = new Phaser.Game({ type: gl ? Phaser.WEBGL : Phaser.CANVAS, width: view.w, height: view.h, canvas: document.getElementById('game'), backgroundColor: '#07050c', pixelArt: true, roundPixels: true, powerPreference: 'high-performance', scale: { mode: Phaser.Scale.NONE }, input: { mouse: false, touch: false, keyboard: false, gamepad: false }, audio: { noAudio: true }, banner: false, fps: { smoothStep: false }, scene: [Game] });
  g.registry.set('view', view); g.events.once('ready', layout); window.__v = view; if (q.has('dev')) window.__dev = 1;
};
boot();
