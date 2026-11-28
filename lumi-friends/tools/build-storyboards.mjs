// Genera storyboards (páginas PNG de 12 viñetas) a partir de las listas de planos JSON de los pilotos.
// Uso: node lumi-friends/tools/build-storyboards.mjs   (requiere haber ejecutado build_pilots.py)
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import { C, lumi, nuba, bombo, pixel, star, sparkle, fontCSS } from './build-brand-assets.mjs';

const require = createRequire(import.meta.url);
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SRC = path.join(ROOT, '10-guiones-storyboards', 'csv');
const OUT = path.join(ROOT, '10-guiones-storyboards', 'storyboards');
fs.mkdirSync(OUT, { recursive: true });

const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const trunc = (s, n) => (s.length > n ? s.slice(0, n - 1) + '…' : s);

const dino = (body, belly, extra = '') => (expr) => `<g>
  <ellipse cx="100" cy="200" rx="58" ry="44" fill="${body}"/><ellipse cx="100" cy="212" rx="34" ry="26" fill="${belly}"/>
  <ellipse cx="72" cy="242" rx="14" ry="9" fill="${body}"/><ellipse cx="128" cy="242" rx="14" ry="9" fill="${body}"/>
  <circle cx="100" cy="128" r="48" fill="${body}"/>${extra}
  <ellipse cx="84" cy="124" rx="7" ry="9" fill="${C.ink}"/><ellipse cx="116" cy="124" rx="7" ry="9" fill="${C.ink}"/>
  <circle cx="86" cy="120" r="2.5" fill="#fff"/><circle cx="118" cy="120" r="2.5" fill="#fff"/>
  <path d="M88 146 Q100 ${expr === 'sad' ? 140 : 154} 112 146" stroke="${C.ink}" stroke-width="3" fill="none" stroke-linecap="round"/></g>`;
const FN = {
  LUMI: lumi, NUBA: nuba, BOMBO: bombo, PIXEL: pixel,
  TRICI: dino('#A8E6C1', '#FFF2B3', `<path d="M70 92 l6 -22 8 20Z M96 84 l4 -24 6 24Z M122 92 l8 -20 4 22Z" fill="#FFF2B3"/>`),
  LONCHI: dino('#C9B6EE', '#EDE4FB', `<rect x="88" y="40" width="24" height="70" rx="12" fill="#C9B6EE"/>`),
  PTERA: dino('#FFC7A8', '#FFE6D6', `<path d="M42 190 Q10 160 30 140 Q60 170 60 190Z M158 190 Q190 160 170 140 Q140 170 140 190Z" fill="#FFB08A"/>`),
  CHISPA: (expr) => `<g transform="translate(100 170)"><circle r="60" fill="${C.gold}" opacity=".25"/>${star(0, 0, 5.2, C.gold)}
    <circle cx="-9" cy="4" r="3.5" fill="${C.ink}"/><circle cx="9" cy="4" r="3.5" fill="${C.ink}"/>
    <path d="M-6 13 Q0 ${expr === 'sad' ? 9 : 18} 6 13" stroke="${C.ink}" stroke-width="2.2" fill="none" stroke-linecap="round"/></g>`,
};
const ORDER = ['LUMI', 'NUBA', 'BOMBO', 'PIXEL', 'TRICI', 'LONCHI', 'PTERA', 'CHISPA'];

function exprFor(name, text) {
  const m = new RegExp(`${name[0]}${name.slice(1).toLowerCase()}:\\s*([^;]+)`, 'i').exec(text) || /Todos:\s*([^;]+)/i.exec(text) || [null, text];
  const t = (m[1] || '').toLowerCase();
  if (/dormid|sueño/.test(t)) return 'sleepy';
  if (/sorpresa|asombro/.test(t)) return 'surprised';
  if (/trist|miedo|duda|preocup|nostalg|cansancio|timidez/.test(t)) return 'sad';
  if (/alegr|risa|felic|orgull|emoci|ilusi|payaso|ternura/.test(t)) return 'happy';
  return 'neutral';
}
function bg(luz, escenario) {
  const l = (luz + ' ' + escenario).toLowerCase();
  if (/fondo crema|plana/.test(l) && /fondo/.test(escenario.toLowerCase())) return [C.cream, '#FFE3BD', null];
  if (/noche|luna/.test(l)) return ['#24345F', C.nightDeep, '#2E4A3A'];
  if (/crepúsculo|atardecer/.test(l)) return ['#F7B27A', '#8D7BC4', '#5E8F63'];
  return ['#BFE6F5', '#FFF0D6', C.leaf];
}
const SCALE = (pl) => /Gran plano general/.test(pl) ? .42 : /Plano general|Plano alto|cenital|Plano fijo/.test(pl) ? .62 : /Primer plano/.test(pl) ? 1.55 : /detalle/i.test(pl) ? 1.9 : .95;

function panel(sh, W, H) {
  const [c1, c2, ground] = bg(sh.luz, sh.escenario);
  const who = ORDER.filter((k) => new RegExp(`\\b${k}\\b`).test(sh.posiciones_accion) || (new RegExp(`^${k}|\\b${k}:`).test(sh.audio)));
  const s = SCALE(sh.plano) * (who.length > 4 ? .8 : 1);
  const cw = 200 * s, total = who.length * cw * .92;
  let x0 = (W - total) / 2;
  const yBase = /Primer plano|detalle/i.test(sh.plano) ? H * 0.95 : H * 0.92;
  const chars = who.map((k, i) => `<g transform="translate(${x0 + i * cw * .92} ${yBase - 250 * s}) scale(${s})">${FN[k](exprFor(k, sh.expresiones))}</g>`).join('');
  const night = c1 === '#24345F';
  const deco = night ? [[40, 30], [120, 60], [W - 80, 40], [W - 160, 80], [W / 2, 25]].map(([x, y]) => star(x, y, 1, C.gold, .8)).join('') : sparkle(W - 40, 36, 1.2, '#fff');
  const cam = /Dolly in|Aproximación/.test(sh.camara) ? '⇲ dolly in' : /Dolly out|hacia atrás/.test(sh.camara) ? '⇱ dolly out' : /Paneo|Travelling/.test(sh.camara) ? '⇄ ' + sh.camara.toLowerCase() : /Órbita/.test(sh.camara) ? '↻ órbita' : /Grúa|Tilt|Descenso|ascendente/.test(sh.camara) ? '⇅ ' + sh.camara.toLowerCase() : '';
  const graphic = /Gráfico/.test(sh.plano);
  return `<svg x="0" y="0" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">
    <defs><linearGradient id="g${sh.plano_n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${c1}"/><stop offset="1" stop-color="${c2}"/></linearGradient>
    <clipPath id="cp${sh.plano_n}"><rect width="${W}" height="${H}" rx="10"/></clipPath></defs>
    <g clip-path="url(#cp${sh.plano_n})"><rect width="${W}" height="${H}" fill="url(#g${sh.plano_n})"/>${deco}
    ${ground && !graphic ? `<path d="M0 ${H * .78} Q${W * .35} ${H * .66} ${W * .7} ${H * .78} T${W} ${H * .74} V${H} H0Z" fill="${ground}" opacity=".9"/>` : ''}
    ${graphic ? `<text x="${W / 2}" y="${H / 2}" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="56" fill="${night ? C.cream : C.orange}">LUMI</text>${star(W / 2 + 70, H / 2 - 50, 2)}` : chars}
    ${cam ? `<rect x="8" y="${H - 34}" width="${Math.min(W - 16, cam.length * 9 + 20)}" height="26" rx="13" fill="#000" opacity=".45"/><text x="18" y="${H - 16}" font-family="Nunito" font-weight="800" font-size="15" fill="#fff">${esc(trunc(cam, 40))}</text>` : ''}
    </g><rect width="${W}" height="${H}" rx="10" fill="none" stroke="${C.ink}" stroke-width="3"/></svg>`;
}

const { chromium } = require('playwright');
const browser = await chromium.launch();
const page = await browser.newPage();
const files = fs.readdirSync(SRC).filter((f) => f.endsWith('-planos.json'));
for (const f of files) {
  const data = JSON.parse(fs.readFileSync(path.join(SRC, f), 'utf8'));
  const base = f.replace('-planos.json', '');
  const per = 12, cols = 3, PW = 600, PH = 338, CAP = 150, PAD = 28, HEAD = 110;
  const pages = Math.ceil(data.planos.length / per);
  for (let pg = 0; pg < pages; pg++) {
    const shots = data.planos.slice(pg * per, pg * per + per);
    const rows = Math.ceil(shots.length / cols);
    const W = PAD + cols * (PW + PAD), H = HEAD + rows * (PH + CAP + PAD) + 20;
    const cells = shots.map((sh, i) => {
      const x = PAD + (i % cols) * (PW + PAD), y = HEAD + Math.floor(i / cols) * (PH + CAP + PAD);
      return `<g transform="translate(${x} ${y})">${panel(sh, PW, PH)}
        <text x="0" y="${PH + 28}" font-family="Fredoka" font-weight="700" font-size="22" fill="${C.ink}">#${sh.plano_n} · ${sh.tc_in}–${sh.tc_out} · ${sh.dur_s}s · ${esc(trunc(sh.plano, 26))}</text>
        <foreignObject x="0" y="${PH + 36}" width="${PW}" height="${CAP - 36}"><div xmlns="http://www.w3.org/1999/xhtml" style="font-family:Nunito;font-weight:600;font-size:15px;line-height:1.3;color:${C.ink}">
        <b>Acción:</b> ${esc(trunc(sh.posiciones_accion, 120))}<br/><b>Audio:</b> ${esc(trunc(sh.audio, 120))}</div></foreignObject></g>`;
    }).join('');
    const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}"><style>${fontCSS()}</style>
      <rect width="${W}" height="${H}" fill="#FBF7F0"/>
      <text x="${PAD}" y="58" font-family="Fredoka" font-weight="700" font-size="40" fill="${C.ink}">${esc(data.titulo)} — storyboard</text>
      <text x="${PAD}" y="92" font-family="Nunito" font-weight="800" font-size="20" fill="#6b6785">${esc(data.coleccion)} · ${data.codigo} · página ${pg + 1}/${pages} · animatic 2D de referencia (el render final es 3D)</text>${cells}</svg>`;
    await page.setViewportSize({ width: W, height: H });
    await page.setContent(`<html><body style="margin:0">${svg}</body></html>`);
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(150);
    await page.screenshot({ path: path.join(OUT, `${base}-p${pg + 1}.png`), clip: { x: 0, y: 0, width: W, height: H } });
  }
  console.log(`${base}: ${pages} páginas`);
}
await browser.close();
