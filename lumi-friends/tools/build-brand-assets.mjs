// LUMI & FRIENDS — generador reproducible de recursos de marca.
// Uso:  node lumi-friends/tools/build-brand-assets.mjs
// Genera SVG editables y PNG (vía Playwright/Chromium) en 03-identidad-visual/.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';
import { pathToFileURL } from 'node:url';

const require = createRequire(import.meta.url);
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const OUT = path.join(ROOT, '03-identidad-visual');
const FONTS = path.join(OUT, 'fuentes');
const b64 = (f) => fs.readFileSync(path.join(FONTS, f)).toString('base64');

// ---------- Paleta oficial (ver manual de marca) ----------
export const C = {
  orange: '#FF8A3D', orangeDeep: '#E8692A', cream: '#FFF1D9', creamShade: '#F6DDB6',
  turq: '#22B8B0', turqLight: '#7FE0D6', turqDeep: '#138A85',
  lavender: '#B9A3E3', lavenderDeep: '#8E74C9', white: '#FFFFFF', whiteShade: '#ECE6F5',
  yellow: '#FFD23F', yellowDeep: '#F0B31A', ink: '#2D2A4A', panda: '#33304D',
  blush: '#FF9E8A', gold: '#FFC94D', night: '#1C2A4F', nightDeep: '#121C38',
  sky: '#9ED8F0', leaf: '#7BC67E', leafDeep: '#4FA65A', pink: '#FFB7C9',
};

const fontCSS = () => `
@font-face{font-family:'Fredoka';font-weight:700;src:url(data:font/woff2;base64,${b64('fredoka-latin-700-normal.woff2')}) format('woff2');}
@font-face{font-family:'Fredoka';font-weight:600;src:url(data:font/woff2;base64,${b64('fredoka-latin-600-normal.woff2')}) format('woff2');}
@font-face{font-family:'Nunito';font-weight:800;src:url(data:font/woff2;base64,${b64('nunito-latin-800-normal.woff2')}) format('woff2');}
@font-face{font-family:'Nunito';font-weight:600;src:url(data:font/woff2;base64,${b64('nunito-latin-600-normal.woff2')}) format('woff2');}`;

// ---------- Rostros parametrizados (expresiones) ----------
// Cada expresión devuelve ojos + boca centrados en (cx, cy) con separación d.
function eyes(cx, cy, d, expr, color = C.ink, r = 1) {
  const L = cx - d, R = cx + d;
  const open = (x) => `<ellipse cx="${x}" cy="${cy}" rx="${9 * r}" ry="${12 * r}" fill="${color}"/>
    <circle cx="${x + 3 * r}" cy="${cy - 5 * r}" r="${3.6 * r}" fill="#fff"/><circle cx="${x - 3 * r}" cy="${cy + 4 * r}" r="${1.6 * r}" fill="#fff"/>`;
  const happy = (x) => `<path d="M${x - 9 * r} ${cy + 2} Q${x} ${cy - 11 * r} ${x + 9 * r} ${cy + 2}" stroke="${color}" stroke-width="${4.5 * r}" fill="none" stroke-linecap="round"/>`;
  const sleepy = (x) => `<path d="M${x - 9 * r} ${cy} Q${x} ${cy + 8 * r} ${x + 9 * r} ${cy}" stroke="${color}" stroke-width="${4 * r}" fill="none" stroke-linecap="round"/>`;
  const big = (x) => `<ellipse cx="${x}" cy="${cy}" rx="${10.5 * r}" ry="${14 * r}" fill="${color}"/>
    <circle cx="${x + 3.5 * r}" cy="${cy - 6 * r}" r="${4.4 * r}" fill="#fff"/><circle cx="${x - 3.5 * r}" cy="${cy + 5 * r}" r="${2 * r}" fill="#fff"/>`;
  const sad = (x, s) => open(x) + `<path d="M${x - 10 * r} ${cy - 16 * r - s * 3} L${x + 10 * r} ${cy - 16 * r + s * 3}" stroke="${color}" stroke-width="${3 * r}" stroke-linecap="round"/>`;
  switch (expr) {
    case 'happy': return happy(L) + happy(R);
    case 'sleepy': return sleepy(L) + sleepy(R);
    case 'surprised': return big(L) + big(R);
    case 'sad': return sad(L, -1) + sad(R, 1);
    case 'wink': return open(L) + happy(R);
    default: return open(L) + open(R);
  }
}
function mouth(cx, cy, expr, color = C.ink, r = 1) {
  switch (expr) {
    case 'happy': case 'wink':
      return `<path d="M${cx - 10 * r} ${cy - 2} Q${cx} ${cy + 12 * r} ${cx + 10 * r} ${cy - 2} Z" fill="${color}"/><path d="M${cx - 5 * r} ${cy + 4 * r} Q${cx} ${cy + 9 * r} ${cx + 5 * r} ${cy + 4 * r}" fill="#FF7E8A"/>`;
    case 'surprised': return `<ellipse cx="${cx}" cy="${cy + 3 * r}" rx="${5 * r}" ry="${6.5 * r}" fill="${color}"/>`;
    case 'sad': return `<path d="M${cx - 7 * r} ${cy + 5 * r} Q${cx} ${cy - 2 * r} ${cx + 7 * r} ${cy + 5 * r}" stroke="${color}" stroke-width="${3 * r}" fill="none" stroke-linecap="round"/>`;
    case 'sleepy': return `<ellipse cx="${cx}" cy="${cy + 2 * r}" rx="${3.5 * r}" ry="${2.5 * r}" fill="${color}"/>`;
    default: return `<path d="M${cx - 8 * r} ${cy} Q${cx} ${cy + 8 * r} ${cx + 8 * r} ${cy}" stroke="${color}" stroke-width="${3.4 * r}" fill="none" stroke-linecap="round"/>`;
  }
}

// ---------- Personajes (vista frontal, lienzo 200x260, pies en y≈250) ----------
// Escala relativa oficial (altura total sin antena/orejas): Lumi 1.00 · Nuba 0.98 (1.30 con orejas) · Bombo 0.96 · Pixel 0.92 (1.08 con antena)
export function lumi(expr = 'neutral') {
  return `<g class="lumi">
  <path d="M126 236 C176 238 202 200 190 166 C186 154 174 150 168 158 C176 184 162 206 124 214 Z" fill="${C.orange}"/>
  <path d="M190 166 C186 154 174 150 168 158 C171 166 172 174 171 182 C180 180 188 174 192 170 Z" fill="${C.cream}"/>
  <ellipse cx="78" cy="244" rx="17" ry="9" fill="${C.orangeDeep}"/><ellipse cx="122" cy="244" rx="17" ry="9" fill="${C.orangeDeep}"/>
  <ellipse cx="100" cy="204" rx="44" ry="42" fill="${C.orange}"/>
  <ellipse cx="100" cy="214" rx="27" ry="28" fill="${C.cream}"/>
  <ellipse cx="58" cy="204" rx="11" ry="19" transform="rotate(18 58 204)" fill="${C.orangeDeep}"/>
  <ellipse cx="142" cy="204" rx="11" ry="19" transform="rotate(-18 142 204)" fill="${C.orangeDeep}"/>
  <path d="M60 166 Q100 186 140 166 L141 180 Q100 202 59 180 Z" fill="${C.turq}"/>
  <path d="M106 184 L126 214 L104 208 Z" fill="${C.turqDeep}"/><circle cx="106" cy="186" r="7" fill="${C.turq}"/>
  <path d="M50 92 L38 20 Q40 10 50 14 L96 58 Z" fill="${C.orange}"/><path d="M54 80 L46 30 L82 62 Z" fill="${C.creamShade}"/>
  <path d="M150 92 L162 20 Q160 10 150 14 L104 58 Z" fill="${C.orange}"/><path d="M146 80 L154 30 L118 62 Z" fill="${C.creamShade}"/>
  <ellipse cx="100" cy="108" rx="64" ry="56" fill="${C.orange}"/>
  <path d="M88 56 Q100 40 112 56 Q100 62 88 56 Z" fill="${C.orange}"/>
  <path d="M40 118 Q72 104 100 120 Q128 104 160 118 Q156 162 100 165 Q44 162 40 118 Z" fill="${C.cream}"/>
  ${eyes(100, 102, 25, expr)}
  <ellipse cx="62" cy="130" rx="9" ry="5.5" fill="${C.blush}" opacity=".55"/><ellipse cx="138" cy="130" rx="9" ry="5.5" fill="${C.blush}" opacity=".55"/>
  <ellipse cx="100" cy="124" rx="8" ry="5.5" fill="${C.ink}"/><circle cx="102" cy="122.5" r="2" fill="#fff" opacity=".7"/>
  ${mouth(100, 136, expr)}
</g>`;
}
export function nuba(expr = 'neutral') {
  const o = C.whiteShade;
  return `<g class="nuba">
  <rect x="52" y="172" width="22" height="50" rx="10" fill="${C.lavenderDeep}"/><rect x="126" y="172" width="22" height="50" rx="10" fill="${C.lavenderDeep}"/>
  <ellipse cx="80" cy="245" rx="16" ry="8.5" fill="${C.white}" stroke="${o}" stroke-width="2"/><ellipse cx="120" cy="245" rx="16" ry="8.5" fill="${C.white}" stroke="${o}" stroke-width="2"/>
  <ellipse cx="100" cy="206" rx="40" ry="40" fill="${C.white}" stroke="${o}" stroke-width="2.5"/>
  <path d="M74 178 L82 236" stroke="${C.lavender}" stroke-width="7" stroke-linecap="round"/><path d="M126 178 L118 236" stroke="${C.lavender}" stroke-width="7" stroke-linecap="round"/>
  <ellipse cx="62" cy="206" rx="10" ry="17" transform="rotate(16 62 206)" fill="${C.white}" stroke="${o}" stroke-width="2"/>
  <ellipse cx="138" cy="206" rx="10" ry="17" transform="rotate(-16 138 206)" fill="${C.white}" stroke="${o}" stroke-width="2"/>
  <g transform="rotate(-9 76 40)"><ellipse cx="76" cy="38" rx="15" ry="46" fill="${C.white}" stroke="${o}" stroke-width="2.5"/><ellipse cx="76" cy="42" rx="7" ry="34" fill="${C.lavender}" opacity=".75"/></g>
  <g transform="rotate(12 124 44)"><ellipse cx="124" cy="40" rx="15" ry="46" fill="${C.white}" stroke="${o}" stroke-width="2.5"/><ellipse cx="124" cy="44" rx="7" ry="34" fill="${C.lavender}" opacity=".75"/></g>
  <ellipse cx="100" cy="114" rx="56" ry="52" fill="${C.white}" stroke="${o}" stroke-width="2.5"/>
  <path d="M120 66 l5 10 11 1.5 -8 7.5 2 11 -10 -5.5 -10 5.5 2 -11 -8 -7.5 11 -1.5 z" fill="${C.lavender}" stroke="${C.lavenderDeep}" stroke-width="1.5"/>
  ${eyes(100, 110, 22, expr, '#3D3366')}
  <ellipse cx="66" cy="134" rx="8" ry="5" fill="${C.pink}" opacity=".7"/><ellipse cx="134" cy="134" rx="8" ry="5" fill="${C.pink}" opacity=".7"/>
  <path d="M94 126 Q100 122 106 126 Q100 133 94 126 Z" fill="#F48FB1"/>
  ${mouth(100, 138, expr, '#3D3366', .85)}
  <path d="M68 166 Q100 178 132 166" stroke="${C.lavender}" stroke-width="8" fill="none" stroke-linecap="round"/>
</g>`;
}
export function bombo(expr = 'neutral') {
  return `<g class="bombo">
  <ellipse cx="76" cy="245" rx="19" ry="10" fill="${C.panda}"/><ellipse cx="124" cy="245" rx="19" ry="10" fill="${C.panda}"/>
  <ellipse cx="100" cy="200" rx="54" ry="48" fill="${C.white}" stroke="${C.whiteShade}" stroke-width="2"/>
  <path d="M48 206 Q50 246 100 248 Q150 246 152 206 Z" fill="${C.yellow}"/>
  <rect x="72" y="182" width="56" height="36" rx="10" fill="${C.yellow}"/>
  <rect x="88" y="192" width="24" height="16" rx="5" fill="${C.yellowDeep}"/>
  <path d="M74 186 L66 160" stroke="${C.yellow}" stroke-width="9" stroke-linecap="round"/><path d="M126 186 L134 160" stroke="${C.yellow}" stroke-width="9" stroke-linecap="round"/>
  <circle cx="78" cy="188" r="4.5" fill="${C.orangeDeep}"/><circle cx="122" cy="188" r="4.5" fill="${C.orangeDeep}"/>
  <ellipse cx="46" cy="196" rx="13" ry="21" transform="rotate(22 46 196)" fill="${C.panda}"/>
  <ellipse cx="154" cy="196" rx="13" ry="21" transform="rotate(-22 154 196)" fill="${C.panda}"/>
  <circle cx="50" cy="62" r="22" fill="${C.panda}"/><circle cx="150" cy="62" r="22" fill="${C.panda}"/>
  <circle cx="50" cy="62" r="10" fill="#4A4668"/><circle cx="150" cy="62" r="10" fill="#4A4668"/>
  <ellipse cx="100" cy="106" rx="64" ry="54" fill="${C.white}" stroke="${C.whiteShade}" stroke-width="2"/>
  <ellipse cx="74" cy="104" rx="17" ry="21" transform="rotate(28 74 104)" fill="${C.panda}"/>
  <ellipse cx="126" cy="104" rx="17" ry="21" transform="rotate(-28 126 104)" fill="${C.panda}"/>
  ${eyes(100, 104, 25, expr, '#fff', .82).replace(/fill="#fff"\/>/g, `fill="${C.panda}"/>`)}
  <ellipse cx="60" cy="134" rx="9" ry="5.5" fill="${C.blush}" opacity=".5"/><ellipse cx="140" cy="134" rx="9" ry="5.5" fill="${C.blush}" opacity=".5"/>
  <ellipse cx="100" cy="128" rx="9" ry="6" fill="${C.panda}"/>
  ${mouth(100, 140, expr, C.panda)}
</g>`;
}
export function pixel(expr = 'neutral') {
  const scr = '#0F2840', glow = '#7FF5E8';
  let face;
  switch (expr) {
    case 'happy': case 'wink':
      face = `<path d="M64 108 Q76 94 88 108" stroke="${glow}" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M112 108 Q124 94 136 108" stroke="${glow}" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M86 124 Q100 138 114 124" stroke="${glow}" stroke-width="5" fill="none" stroke-linecap="round"/>`; break;
    case 'surprised':
      face = `<circle cx="76" cy="104" r="11" fill="none" stroke="${glow}" stroke-width="5"/><circle cx="124" cy="104" r="11" fill="none" stroke="${glow}" stroke-width="5"/><circle cx="100" cy="130" r="5" fill="${glow}"/>`; break;
    case 'sad':
      face = `<rect x="68" y="98" width="16" height="12" rx="5" fill="${glow}"/><rect x="116" y="98" width="16" height="12" rx="5" fill="${glow}"/><path d="M88 132 Q100 122 112 132" stroke="${glow}" stroke-width="5" fill="none" stroke-linecap="round"/>`; break;
    case 'sleepy':
      face = `<path d="M66 106 L86 106" stroke="${glow}" stroke-width="5" stroke-linecap="round"/><path d="M114 106 L134 106" stroke="${glow}" stroke-width="5" stroke-linecap="round"/><text x="140" y="84" font-family="Fredoka" font-weight="700" font-size="16" fill="${glow}">z</text>`; break;
    default:
      face = `<rect x="66" y="92" width="20" height="24" rx="9" fill="${glow}"/><rect x="114" y="92" width="20" height="24" rx="9" fill="${glow}"/><path d="M88 126 Q100 134 112 126" stroke="${glow}" stroke-width="5" fill="none" stroke-linecap="round"/>`;
  }
  return `<g class="pixel">
  <ellipse cx="80" cy="245" rx="15" ry="8" fill="${C.turqDeep}"/><ellipse cx="120" cy="245" rx="15" ry="8" fill="${C.turqDeep}"/>
  <rect x="62" y="166" width="76" height="76" rx="34" fill="${C.turq}"/>
  <rect x="80" y="186" width="40" height="30" rx="12" fill="${C.turqLight}"/>
  <path d="M100 210 C88 200 90 192 96 192 C99 192 100 195 100 196 C100 195 101 192 104 192 C110 192 112 200 100 210 Z" fill="${C.gold}"/>
  <path d="M62 196 Q46 200 44 214" stroke="${C.turqDeep}" stroke-width="9" fill="none" stroke-linecap="round"/><circle cx="44" cy="218" r="9" fill="${C.turqLight}"/>
  <path d="M138 196 Q154 200 156 214" stroke="${C.turqDeep}" stroke-width="9" fill="none" stroke-linecap="round"/><circle cx="156" cy="218" r="9" fill="${C.turqLight}"/>
  <path d="M100 52 L100 22" stroke="${C.turqDeep}" stroke-width="5" stroke-linecap="round"/>
  <circle cx="100" cy="18" r="12" fill="${C.gold}" opacity=".35"/><circle cx="100" cy="18" r="8" fill="${C.gold}"/>
  <rect x="38" y="52" width="124" height="112" rx="44" fill="${C.turq}"/>
  <circle cx="38" cy="108" r="11" fill="${C.turqDeep}"/><circle cx="162" cy="108" r="11" fill="${C.turqDeep}"/>
  <rect x="52" y="70" width="96" height="78" rx="30" fill="${scr}"/>
  <path d="M60 80 Q70 74 84 74" stroke="#ffffff" stroke-opacity=".18" stroke-width="5" fill="none" stroke-linecap="round"/>
  ${face}
</g>`;
}
const CHARS = { lumi, nuba, bombo, pixel };

// ---------- Decorados ----------
const star = (x, y, s, fill = C.gold, op = 1) => `<path transform="translate(${x} ${y}) scale(${s})" d="M0 -10 L2.9 -3.1 10 -3.1 4.3 1.4 6.5 8.5 0 4.3 -6.5 8.5 -4.3 1.4 -10 -3.1 -2.9 -3.1 Z" fill="${fill}" opacity="${op}"/>`;
const sparkle = (x, y, s, fill = '#fff', op = .9) => `<path transform="translate(${x} ${y}) scale(${s})" d="M0 -10 Q1.5 -1.5 10 0 Q1.5 1.5 0 10 Q-1.5 1.5 -10 0 Q-1.5 -1.5 0 -10Z" fill="${fill}" opacity="${op}"/>`;
const hills = (w, h, c1, c2) => `<path d="M0 ${h * .72} Q${w * .2} ${h * .56} ${w * .42} ${h * .7} T${w} ${h * .64} V${h} H0Z" fill="${c1}"/><path d="M0 ${h * .82} Q${w * .3} ${h * .7} ${w * .6} ${h * .84} T${w} ${h * .8} V${h} H0Z" fill="${c2}"/>`;

function wordmark(x, y, s = 1, onDark = false) {
  const main = onDark ? C.cream : C.orange; const sub = onDark ? C.turqLight : C.turq; const shadow = onDark ? C.nightDeep : C.orangeDeep;
  return `<g transform="translate(${x} ${y}) scale(${s})">
  <text x="4" y="6" font-family="Fredoka" font-weight="700" font-size="150" fill="${shadow}" opacity=".35" letter-spacing="4">LUMI</text>
  <text x="0" y="0" font-family="Fredoka" font-weight="700" font-size="150" fill="${main}" letter-spacing="4">LUMI</text>
  ${star(318, -122, 2.1)}
  <text x="6" y="70" font-family="Fredoka" font-weight="600" font-size="37" fill="${sub}" letter-spacing="1">y el Valle Luminoso</text>
</g>`;
}
const svgDoc = (w, h, body, bg = '') => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${w} ${h}" width="${w}" height="${h}"><style>${fontCSS()}</style>${bg}${body}</svg>`;
const place = (fn, x, y, s, expr) => `<g transform="translate(${x} ${y}) scale(${s})">${fn(expr)}</g>`;

// ---------- Piezas ----------
const assets = {};

assets['logo-principal'] = [760, 420, svgDoc(760, 420, `${place(lumi, 20, 40, 1.35, 'happy')}${wordmark(290, 250, 1)}`)];
assets['logo-principal-oscuro'] = [760, 420, svgDoc(760, 420, `${place(lumi, 20, 40, 1.35, 'happy')}${wordmark(290, 250, 1, true)}`, `<rect width="760" height="420" rx="40" fill="${C.night}"/>`)];
assets['logo-secundario-horizontal'] = [1400, 240, svgDoc(1400, 240, `
  <text x="30" y="160" font-family="Fredoka" font-weight="700" font-size="150" fill="${C.orange}">LUMI</text>
  <text x="440" y="160" font-family="Fredoka" font-weight="600" font-size="80" fill="${C.turq}">y el Valle Luminoso</text>${star(408, 52, 2.3)}`)];
assets['isotipo'] = [600, 600, svgDoc(600, 600, `
  <circle cx="300" cy="300" r="290" fill="${C.turq}"/><circle cx="300" cy="300" r="262" fill="${C.cream}"/>
  <g transform="translate(110 70) scale(1.9)"><clipPath id="hc"><rect x="0" y="0" width="200" height="168"/></clipPath><g clip-path="url(#hc)">${lumi('happy')}</g></g>
  ${star(470, 150, 3.2)}${sparkle(140, 150, 1.6, C.gold)}
  <path d="M120 470 Q300 560 480 470" stroke="${C.turq}" stroke-width="0" fill="none"/>`)];

// Foto de perfil (YouTube recomienda 800x800, se muestra circular)
assets['youtube-foto-perfil-800'] = [800, 800, svgDoc(800, 800, `
  <defs><radialGradient id="pg" cx="50%" cy="40%" r="70%"><stop offset="0" stop-color="#FFE7B8"/><stop offset="1" stop-color="${C.orange}"/></radialGradient></defs>
  <rect width="800" height="800" fill="url(#pg)"/>
  ${star(640, 170, 4)}${sparkle(150, 190, 2.4)}${sparkle(660, 560, 1.6)}
  <g transform="translate(130 100) scale(2.7)"><clipPath id="hc2"><rect x="0" y="0" width="200" height="200"/></clipPath><g clip-path="url(#hc2)">${lumi('happy')}</g></g>
  <rect x="190" y="586" width="420" height="104" rx="52" fill="${C.turq}"/>
  <text x="400" y="662" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="74" fill="#fff" letter-spacing="3">LUMI</text>`)];

// Banner YouTube 2560x1440; zona segura central 1546x423
const bannerBg = `<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BDE7F7"/><stop offset=".65" stop-color="#FFE9C9"/><stop offset="1" stop-color="#FFD9A8"/></linearGradient></defs>
  <rect width="2560" height="1440" fill="url(#sky)"/>
  <circle cx="2200" cy="330" r="150" fill="${C.gold}" opacity=".55"/>
  ${[[300, 260, 1.3], [880, 200, 1], [1700, 240, 1.2], [2350, 560, .9]].map(([x, y, s]) => `<g transform="translate(${x} ${y}) scale(${s})" fill="#fff" opacity=".9"><ellipse cx="0" cy="0" rx="120" ry="44"/><ellipse cx="-60" cy="10" rx="70" ry="36"/><ellipse cx="70" cy="12" rx="80" ry="34"/></g>`).join('')}
  ${hills(2560, 1440, C.leaf, C.leafDeep)}`;
assets['youtube-banner-2560x1440'] = [2560, 1440, svgDoc(2560, 1440, `
  ${place(nuba, 520, 540, 1.4, 'happy')}${place(lumi, 790, 544, 1.4, 'happy')}
  ${wordmark(1102, 688, 1.0)}
  <text x="1290" y="836" text-anchor="middle" font-family="Nunito" font-weight="800" font-size="40" fill="${C.ink}">Un mundo de música,</text>
  <text x="1290" y="886" text-anchor="middle" font-family="Nunito" font-weight="800" font-size="40" fill="${C.ink}">magia y aventuras</text>
  ${place(bombo, 1490, 548, 1.4, 'happy')}${place(pixel, 1770, 552, 1.38, 'happy')}
  ${sparkle(1060, 560, 1.8)}${star(2040, 560, 1.6)}${sparkle(500, 600, 1.4)}`, bannerBg)];

// Lineup de personajes con escala relativa
assets['personajes-lineup'] = [1600, 760, svgDoc(1600, 760, `
  <rect width="1600" height="760" fill="${C.cream}"/>
  ${[0, 1, 2, 3, 4].map(i => `<line x1="40" x2="1560" y1="${640 - i * 120}" y2="${640 - i * 120}" stroke="${C.creamShade}" stroke-width="2" stroke-dasharray="8 8"/>`).join('')}
  ${place(lumi, 70, 120, 2, 'neutral')}${place(nuba, 450, 124, 2, 'neutral')}${place(bombo, 830, 128, 2, 'neutral')}${place(pixel, 1210, 136, 2, 'neutral')}
  ${['LUMI · zorro', 'NUBA · coneja', 'BOMBO · panda', 'PIXEL · robot'].map((t, i) => `<text x="${270 + i * 380}" y="700" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="40" fill="${C.ink}">${t}</text>`).join('')}
  <text x="40" y="60" font-family="Nunito" font-weight="800" font-size="30" fill="${C.ink}">Lumi y el Valle Luminoso — Escala relativa oficial (vista frontal, pose neutra)</text>`)];

// Hojas de expresiones por personaje
for (const [name, fn] of Object.entries(CHARS)) {
  const ex = ['neutral', 'happy', 'surprised', 'sad', 'sleepy', 'wink'];
  const lbl = { neutral: 'neutral', happy: 'alegría', surprised: 'sorpresa', sad: 'tristeza', sleepy: 'sueño', wink: 'guiño' };
  assets[`expresiones-${name}`] = [1500, 640, svgDoc(1500, 640, `
    <rect width="1500" height="640" fill="#FBF7F0"/>
    <text x="40" y="58" font-family="Fredoka" font-weight="700" font-size="40" fill="${C.ink}">${name.toUpperCase()} — hoja de expresiones</text>
    ${ex.map((e, i) => `${place(fn, 20 + i * 245, 120, 1.15, e)}<text x="${135 + i * 245}" y="440" text-anchor="middle" font-family="Nunito" font-weight="800" font-size="26" fill="${C.ink}">${lbl[e]}</text>`).join('')}
    <text x="40" y="560" font-family="Nunito" font-weight="600" font-size="22" fill="#6b6785">Referencia de diseño 2D para consistencia. El render 3D final debe respetar proporciones, colores y accesorios de esta hoja.</text>`)];
}

// Plantillas de miniatura 1280x720 por colección
const thumbs = {
  music: { bg: [C.yellow, C.orange], label: 'LUMI MUSIC', title: 'EL BAILE DE LOS DINOSAURIOS', chars: [[lumi, 'happy'], [bombo, 'happy']], accent: C.orangeDeep },
  adventures: { bg: [C.turqLight, C.turq], label: 'LUMI ADVENTURES', title: 'LA ESTRELLA PERDIDA', chars: [[lumi, 'surprised'], [pixel, 'surprised']], accent: C.turqDeep },
  dreams: { bg: ['#3A4B86', C.night], label: 'LUMI DREAMS', title: 'EL TREN DE LOS SUEÑOS', chars: [[lumi, 'sleepy'], [nuba, 'sleepy']], accent: C.lavender },
};
for (const [k, t] of Object.entries(thumbs)) {
  const dark = k === 'dreams';
  assets[`miniatura-plantilla-${k}`] = [1280, 720, svgDoc(1280, 720, `
    <defs><linearGradient id="tb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="${t.bg[0]}"/><stop offset="1" stop-color="${t.bg[1]}"/></linearGradient></defs>
    <rect width="1280" height="720" fill="url(#tb)"/>
    ${dark ? [[120, 90], [380, 160], [980, 80], [1180, 220], [700, 60], [260, 300]].map(([x, y]) => star(x, y, 1.6, C.gold, .85)).join('') + `<circle cx="1100" cy="130" r="70" fill="${C.cream}" opacity=".9"/><circle cx="1130" cy="110" r="62" fill="${C.night}"/>` : sparkle(1180, 90, 3) + sparkle(110, 620, 2)}
    ${place(t.chars[0][0], 560, 150, 2.4, t.chars[0][1])}${place(t.chars[1][0], 900, 210, 2.05, t.chars[1][1])}
    <rect x="40" y="40" width="${t.label.length * 27 + 60}" height="70" rx="35" fill="${dark ? C.lavenderDeep : '#fff'}"/>
    <text x="70" y="88" font-family="Fredoka" font-weight="700" font-size="40" fill="${dark ? '#fff' : t.accent}">${t.label}</text>
    <text x="50" y="${dark ? 560 : 560}" font-family="Fredoka" font-weight="700" font-size="74" fill="#fff" stroke="${dark ? C.nightDeep : t.accent}" stroke-width="10" paint-order="stroke">${t.title.split(' ').slice(0, 2).join(' ')}</text>
    <text x="50" y="650" font-family="Fredoka" font-weight="700" font-size="74" fill="#fff" stroke="${dark ? C.nightDeep : t.accent}" stroke-width="10" paint-order="stroke">${t.title.split(' ').slice(2).join(' ')}</text>`)];
}

// Mapa del Valle Luminoso
const places = [
  [640, 470, 'Pueblo de Lumi', C.orange], [380, 380, 'Bosque Musical', C.leafDeep], [900, 170, 'Montaña de las Estrellas', C.lavenderDeep],
  [520, 260, 'Biblioteca Mágica', C.lavender], [800, 400, 'Taller de Pixel', C.turq], [560, 560, 'Casa de Bombo', C.yellowDeep],
  [760, 590, 'Jardín de las Emociones', C.pink], [1000, 470, 'Tren de los Colores', C.orangeDeep], [210, 560, 'Valle de los Dinosaurios', C.leaf],
  [180, 760, 'Isla de los Animales', C.leafDeep], [520, 790, 'Océano Brillante', '#2F86C9'], [1180, 640, 'Ciudad de los Robots', C.turqDeep],
  [1220, 160, 'Planeta de los Sueños', C.night], [1180, 320, 'Reino de las Nubes', C.sky],
];
assets['mapa-valle-luminoso'] = [1440, 900, svgDoc(1440, 900, `
  <rect width="1440" height="900" fill="#BFE6F5"/>
  <path d="M60 700 Q40 420 260 330 Q420 120 760 110 Q1100 90 1260 300 Q1400 520 1220 720 Q1000 860 720 820 Q400 860 60 700Z" fill="#CFEBB0"/>
  <ellipse cx="190" cy="770" rx="130" ry="70" fill="#CFEBB0"/><ellipse cx="190" cy="770" rx="110" ry="54" fill="#A9D98A"/>
  <path d="M760 250 L900 80 L1040 250Z" fill="#B7A7D9"/><path d="M860 130 L900 80 L940 130 Q900 120 860 130Z" fill="#fff"/>
  <path d="M300 420 Q500 380 640 470 Q820 560 1000 470 Q1120 420 1180 640" stroke="#E7B97C" stroke-width="16" fill="none" stroke-linecap="round" stroke-dasharray="2 24"/>
  <path d="M1000 470 Q1100 380 1180 320 Q1220 240 1220 160" stroke="${C.orangeDeep}" stroke-width="6" fill="none" stroke-dasharray="14 10"/>
  ${[[330, 360], [370, 410], [420, 350], [300, 410], [440, 400]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="26" fill="${C.leafDeep}"/>`).join('')}
  <circle cx="1220" cy="160" r="60" fill="${C.night}"/>${star(1200, 140, 1.5)}${star(1250, 175, 1)}
  ${[[1120, 300], [1200, 330], [1270, 300]].map(([x, y]) => `<ellipse cx="${x}" cy="${y}" rx="60" ry="26" fill="#fff"/>`).join('')}
  ${places.map(([x, y, n, c]) => `<g><circle cx="${x}" cy="${y}" r="16" fill="${c}" stroke="#fff" stroke-width="5"/><text x="${x}" y="${y + 44}" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="24" fill="${C.ink}" stroke="#fff" stroke-width="6" paint-order="stroke">${n}</text></g>`).join('')}
  <text x="40" y="70" font-family="Fredoka" font-weight="700" font-size="52" fill="${C.ink}">Valle Luminoso</text>
  <text x="40" y="110" font-family="Nunito" font-weight="600" font-size="24" fill="${C.ink}">Mapa de referencia del universo de Lumi</text>`)];

// Paleta
const pal = [['Naranja Lumi', C.orange], ['Crema', C.cream], ['Turquesa', C.turq], ['Lavanda', C.lavender], ['Amarillo Bombo', C.yellow], ['Tinta', C.ink], ['Noche Dreams', C.night], ['Oro estrella', C.gold], ['Hoja', C.leaf], ['Cielo', C.sky]];
assets['paleta-cromatica'] = [1500, 420, svgDoc(1500, 420, `<rect width="1500" height="420" fill="#fff"/>
  ${pal.map(([n, c], i) => `<rect x="${30 + (i % 5) * 290}" y="${30 + Math.floor(i / 5) * 195}" width="270" height="120" rx="22" fill="${c}" stroke="#e5e1ec" stroke-width="2"/><text x="${42 + (i % 5) * 290}" y="${182 + Math.floor(i / 5) * 195}" font-family="Nunito" font-weight="800" font-size="24" fill="${C.ink}">${n} ${c}</text>`).join('')}`)];

// ---------- Escritura + render PNG (solo si se ejecuta directamente) ----------
export { star, sparkle, svgDoc, place, fontCSS };
if (import.meta.url === pathToFileURL(process.argv[1]).href) {
const svgDir = path.join(OUT, 'svg'), pngDir = path.join(OUT, 'png');
fs.mkdirSync(svgDir, { recursive: true }); fs.mkdirSync(pngDir, { recursive: true });
for (const [name, [, , svg]] of Object.entries(assets)) fs.writeFileSync(path.join(svgDir, `${name}.svg`), svg);

const { chromium } = require('playwright');
const browser = await chromium.launch();
const page = await browser.newPage();
for (const [name, [w, h, svg]] of Object.entries(assets)) {
  await page.setViewportSize({ width: w, height: h });
  await page.setContent(`<html><body style="margin:0;background:transparent">${svg}</body></html>`);
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(150);
  await page.screenshot({ path: path.join(pngDir, `${name}.png`), omitBackground: true, clip: { x: 0, y: 0, width: w, height: h } });
}
await browser.close();
console.log(`OK: ${Object.keys(assets).length} piezas en ${path.relative(process.cwd(), OUT)}`);
}
