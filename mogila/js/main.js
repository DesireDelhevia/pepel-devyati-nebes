import Phaser from '../lib/phaser.js?v=425fc6d0';
import * as WD from './world.js?v=2612251807'; import './places.js?v=2612251807'; import * as TR from './terrain.js?v=2612251807';
import { Game } from './game.js?v=2612251807'; import { UI } from './ui.js?v=2612251807'; import * as ST from './state.js?v=2612251807';
// ── экран: целое число физических точек на арт-пиксель, в портрете поворот ──
const app = document.getElementById('app'), q = new URLSearchParams(location.search); export const view = { w: 699, h: 322, p: 1.3333, rot: false };
export function layout() {
  if (view.hold) return;
  const vw = innerWidth, vh = innerHeight, dpr = devicePixelRatio || 1, rot = vh > vw * 1.05; const cw = rot ? vh : vw, ch = rot ? vw : vh; let s = Math.max(1, Math.min(8, Math.floor(ch * dpr / 268))) || 1; if (ch * dpr / s > 400) s++; const P = s / dpr; view.rot = rot; view.p = P; view.w = Math.ceil(cw / P / 2) * 2; view.h = Math.ceil(ch / P / 2) * 2; view.cw = cw; view.ch = ch;
  app.className = rot ? 'rot' : ''; app.style.width = cw + 'px'; app.style.height = ch + 'px'; app.style.transform = rot ? `translateX(${vw}px) rotate(90deg)` : ''; app.style.setProperty('--p', P + 'px'); app.style.setProperty('--b', (P <= 1.6 ? P : Math.max(1, Math.floor(1.5 * dpr)) / dpr) + 'px');
  if (view.game) { view.game.scale.resize(view.w, view.h); const c = view.game.canvas; c.style.width = view.w * P + 'px'; c.style.height = view.h * P + 'px'; }
}
export const toApp = e => view.rot ? { x: e.clientY, y: innerWidth - e.clientX } : { x: e.clientX, y: e.clientY };
const boot = async () => {
  layout(); let last = 0; const re = () => { clearTimeout(last); last = setTimeout(layout, 60); }; addEventListener('resize', re); addEventListener('orientationchange', () => { re(); setTimeout(layout, 400); });
  for (const e of ['gesturestart', 'gesturechange', 'dblclick', 'contextmenu']) document.addEventListener(e, v => v.preventDefault(), { passive: false }); document.addEventListener('touchmove', v => { if (!v.target.closest?.('.scroll')) v.preventDefault(); }, { passive: false });
  const gl = document.createElement('canvas').getContext('webgl2') || document.createElement('canvas').getContext('webgl'); if (!gl) window.noGL = 1; const g = view.game = new Phaser.Game({ type: gl ? Phaser.WEBGL : Phaser.CANVAS, width: view.w, height: view.h, canvas: document.getElementById('game'), backgroundColor: '#07050c', pixelArt: true, roundPixels: true, powerPreference: 'high-performance', scale: { mode: Phaser.Scale.NONE }, input: { mouse: false, touch: false, keyboard: false, gamepad: false }, audio: { noAudio: true }, banner: false, fps: { smoothStep: false }, scene: [Game] });
  g.registry.set('view', view); g.events.once('ready', layout); window.__v = view; if (q.has('dev')) window.__dev = 1;
};
boot();
