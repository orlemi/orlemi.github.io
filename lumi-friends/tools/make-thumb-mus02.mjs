// Miniatura provisional 2D del piloto 1 (variante 1 del guion). Uso: node lumi-friends/tools/make-thumb-mus02.mjs <carpeta_salida>
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { C, lumi, star, sparkle, fontCSS } from './build-brand-assets.mjs';
const require = createRequire(import.meta.url);
const out = process.argv[2] || '.';
const trici = `<g>
  <path d="M150 210 Q200 200 196 168 Q186 190 150 192Z" fill="#8FD9AE"/>
  <ellipse cx="100" cy="200" rx="60" ry="44" fill="#A8E6C1"/><ellipse cx="100" cy="212" rx="36" ry="26" fill="#FFF2B3"/>
  <ellipse cx="70" cy="242" rx="15" ry="9" fill="#8FD9AE"/><ellipse cx="130" cy="242" rx="15" ry="9" fill="#8FD9AE"/>
  <path d="M40 120 Q100 40 160 120 Q100 100 40 120Z" fill="#FFD9A8"/>
  <circle cx="100" cy="132" r="48" fill="#A8E6C1"/>
  <path d="M70 96 l6 -26 8 22Z M96 86 l4 -30 6 30Z M122 96 l8 -22 4 26Z" fill="#FFF2B3"/>
  <path d="M78 128 Q86 118 94 128" stroke="${C.ink}" stroke-width="4.5" fill="none" stroke-linecap="round"/>
  <path d="M106 128 Q114 118 122 128" stroke="${C.ink}" stroke-width="4.5" fill="none" stroke-linecap="round"/>
  <ellipse cx="74" cy="146" rx="8" ry="5" fill="${C.blush}" opacity=".6"/><ellipse cx="126" cy="146" rx="8" ry="5" fill="${C.blush}" opacity=".6"/>
  <path d="M88 150 Q100 166 112 150Z" fill="${C.ink}"/></g>`;
const W = 1280, H = 720;
const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}"><style>${fontCSS()}</style>
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="${C.yellow}"/><stop offset="1" stop-color="${C.orange}"/></linearGradient></defs>
<rect width="${W}" height="${H}" fill="url(#bg)"/>
${[[60, 560, 1.2], [1180, 600, 1], [980, 120, .8]].map(([x, y, s]) => `<g transform="translate(${x} ${y}) scale(${s})" fill="${C.leafDeep}" opacity=".55"><path d="M0 0 Q-60 -120 0 -220 Q60 -120 0 0Z"/><path d="M0 0 Q-120 -80 -150 -170 Q-40 -110 0 0Z"/><path d="M0 0 Q120 -80 150 -170 Q40 -110 0 0Z"/></g>`).join('')}
<path d="M0 640 Q320 590 640 640 T1280 630 V720 H0Z" fill="${C.leafDeep}"/>
<g transform="translate(560 90) rotate(-6 200 260) scale(2.45)">${lumi('happy')}</g>
<g transform="translate(920 220) rotate(7 100 130) scale(1.9)">${trici}</g>
${sparkle(1210, 70, 3)}${star(520, 120, 3)}${sparkle(900, 140, 1.8)}
<rect x="40" y="40" width="300" height="70" rx="35" fill="#fff"/>
<text x="70" y="88" font-family="Fredoka" font-weight="700" font-size="40" fill="${C.orangeDeep}">LUMI MUSIC</text>
<text x="50" y="430" font-family="Fredoka" font-weight="700" font-size="130" fill="#fff" stroke="${C.orangeDeep}" stroke-width="16" paint-order="stroke" transform="rotate(-4 280 400)">¡A BAILAR!</text>
</svg>`;
const { chromium } = require('playwright');
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: W, height: H } });
await p.setContent(`<html><body style="margin:0">${svg}</body></html>`); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200);
fs.mkdirSync(out, { recursive: true });
const f = path.join(out, 'LF_MUS_02_MINIATURA_SH000_v01.png');
await p.screenshot({ path: f, clip: { x: 0, y: 0, width: W, height: H } }); await b.close();
fs.writeFileSync(f.replace('.png', '.svg'), svg);
console.log('OK', f);
