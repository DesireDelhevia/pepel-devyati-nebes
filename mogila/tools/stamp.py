#!/usr/bin/env python3
"""Поставить новый номер версии. Запуск из любого места: python3 mogila/tools/stamp.py
Файлы игры правятся прямо в mogila/. Скрипт считает содержимое картинок и звуков, обновляет все ?v=…,
номер в index.html, список для игры без сети в sw.js и v.txt. По v.txt телефоны узнают, что вышла обнова."""
import hashlib, os, re, sys, time
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); rd = lambda f: open(f'{D}/{f}', encoding='utf8').read()
def wr(f, s):
    if rd(f) != s: open(f'{D}/{f}', 'w', encoding='utf8', newline='\n').write(s)
old = rd('v.txt').strip(); V = sys.argv[1] if len(sys.argv) > 1 else time.strftime('%y%m%d%H%M', time.gmtime(time.time() + 5 * 3600))
if len(sys.argv) < 2 and int(V) <= int(old): V = str(int(old) + 1)          # телефоны сравнивают номера как числа: новый обязан быть больше
F = [os.path.relpath(f'{r}/{f}', D).replace(os.sep, '/') for d in ('a', 'c', 's', 'f', 'i', 'lib', 'js') for r, _, L in os.walk(f'{D}/{d}') for f in L if not f.startswith('.')]
H = {f: hashlib.sha1(open(f'{D}/{f}', 'rb').read()).hexdigest()[:8] for f in F if not f.startswith('js/')}
def one(rx, new, s, what): s, n = re.subn(rx, lambda m: new, s); assert n == 1, f'не нашёл {what}'; return s
imp = lambda m: f"{m[1]}{m[2]}?v={H['lib/' + os.path.basename(m[2])] if '/lib/' in m[2] else V}'"
for f in F:
    if f.startswith('js/') and f.endswith('.js'): wr(f, re.sub(r"((?:from|import)\s*\(?')(\.{1,2}/[\w./-]+\.js)(?:\?v=\w+)?'", imp, rd(f)))
wr('style.css', re.sub(r'url\(((?:a|c|f|i)/[\w./-]+)(?:\?v=\w+)?\)', lambda m: f'url({m[1]}?v={H[m[1]]})', rd('style.css')))
s = re.sub(r"((?:from|import)\s*\(?')(\.{1,2}/[\w./-]+\.js)(?:\?v=\w+)?'", imp, rd('index.html')); s = re.sub(r'(src|href)="((?:js|lib)/[\w./-]+\.js|style\.css|i/[\w-]+\.png)(?:\?v=\w+)?"', lambda m: f'{m[1]}="{m[2]}?v={H.get(m[2], V)}"', s)
s = one(r"window\.VER='[^']*'", f"window.VER='{V}'", s, 'номер версии'); wr('index.html', one(r'window\.VH=\{[^}]*\}', 'window.VH={' + ','.join(f"'{k}':'{h}'" for k, h in sorted(H.items()) if k[0] in 'acs' and k[1] == '/') + '}', s, 'список картинок'))
L = [f"'./{p}?v={H.get(p, V)}'" for p in sorted(F + ['style.css']) if not p.endswith('.mp3') and not os.path.basename(p).startswith(('icon-512', 'share'))]
L = ["'./'", "'./index.html'"] + sorted(L, key=lambda q: 2 if '/k_' in q else 1 if q.startswith(("'./c/", "'./s/")) else 0)   # без сети: сначала сама игра, облики последними
wr('sw.js', one(r"const V = 'mogila-\w+', CORE = \[[^\]]*\];", f"const V = 'mogila-{V}', CORE = [{','.join(L)}];", rd('sw.js'), 'список файлов')); wr('v.txt', V); print('версия', V, 'была', old, 'файлов', len(F))
