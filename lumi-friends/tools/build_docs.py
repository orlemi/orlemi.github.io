# -*- coding: utf-8 -*-
"""Genera documentos y datos derivados del catálogo (canciones + temporada).
Uso:  python3 lumi-friends/tools/build_docs.py
"""
import csv, datetime as dt, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from catalog_songs import SONGS, PILOT1_LYRICS
from catalog_season import MUSIC_SONGS, MUSIC_EXTRA, ADVENTURES, DREAMS

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
P = lambda *a: os.path.join(ROOT, *a)
SONG = {s['n']: s for s in SONGS}
COLOR = {"MUSIC": "naranja/amarillo", "ADVENTURES": "turquesa", "DREAMS": "azul noche/lavanda"}

def w(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f: f.write(text)

# ---------------- 09 · Canciones ----------------
out = ["# 09 · Canciones originales (20)\n",
       "> Letras y concepto musical **originales** escritos para LUMI & FRIENDS. Las progresiones armónicas son combinaciones de uso común "
       "(no protegibles por sí solas); la identidad está en la melodía, el ritmo, la letra y el arreglo. **Antes de distribuir** cada canción: "
       "comprueba que la herramienta usada concede derechos comerciales en tu plan, guarda la prueba (captura + fecha) y no uses nombres de artistas en los prompts.\n",
       "> Los prompts musicales están en inglés porque las herramientas musicales suelen responder mejor así. Pega **tu letra** en el campo de letra (modo personalizado) para que la canción sea la que hemos escrito.\n",
       "| # | Título | Colección | Tema | Tempo | Tono | Duración |\n|---|---|---|---|---|---|---|"]
for s in SONGS:
    out.append(f"| {s['n']} | {s['titulo']} | {s['col']} | {s['tema']} | {s['tempo']} BPM | {s['tono']} | {s['duracion']} |")
for s in SONGS:
    letra = PILOT1_LYRICS if s['n'] == 2 else s['letra']
    out.append(f"""
---

## {s['n']}. {s['titulo']}  ·  LUMI {s['col']}

**Concepto:** {s['concepto']}

| Campo | Detalle |
|---|---|
| Estructura | {s['estructura']} |
| Tempo / compás | {s['tempo']} BPM · {s['compas']} |
| Tonalidad | {s['tono']} |
| Progresión armónica | {s['progresion']} |
| Instrumentación | {s['instrumentos']} |
| Melodía | {s['melodia']} |
| Voz | {s['voz']} |
| Coros | {s['coros']} |
| Duración | {s['duracion']} |
| Efectos sonoros | {s['sfx']} |
| Producción | Mezcla a {'-18' if s['col']=='DREAMS' else '-14'} LUFS, pico −1 dBTP; voz siempre por encima de la base; sin golpes ni agudos estridentes; fade-out suave. |
| Storyboard | {s['storyboard']} |
| Movimientos | {s['movimientos']} |
| Videoclip | Paleta de colección ({COLOR[s['col']]}); intro de marca de 4 s; letra en pantalla opcional (Nunito 800) para Shorts; outro de 8 s sin llamadas a suscribirse. |

**Prompt para herramienta musical:**
```
{s['prompt']}
```

**Letra:**
```
{letra}
```""")
w(P('09-canciones', 'canciones-originales.md'), "\n".join(out) + "\n")

# ---------------- Temporada ----------------
def music_item(n):
    s, x = SONG[n], MUSIC_EXTRA[n]
    return dict(id=f"MUS-{n:02d}", coleccion="MUSIC", titulo=s['titulo'], sinopsis=s['concepto'], dur=s['duracion'],
                objetivo=f"Enseñar/disfrutar: {s['tema']}", personajes="Los 4 (protagonismo según la letra)",
                escenarios=s['storyboard'], valor=s['tema'], musica=f"Canción original n.º {n}", complejidad=x['complejidad'],
                coste=x['coste'], potencial=x['potencial'], escaleta=s['storyboard'], kw=x['kw'], intl=x['intl'],
                piloto=1 if n == 2 else None, publico="3–6 años (+ familias)")
season = [music_item(n) for n in MUSIC_SONGS]
for i, a in enumerate(ADVENTURES, 1): season.append(dict(a, id=f"ADV-{i:02d}", coleccion="ADVENTURES", publico="3–6 años"))
for i, d in enumerate(DREAMS, 1): season.append(dict(d, id=f"DRM-{i:02d}", coleccion="DREAMS", publico="3–6 años, momento de antes de dormir"))

def titles(e):
    t, k = e['titulo'], e['kw'].split(',')[0].strip()
    if e['coleccion'] == 'MUSIC':
        return [f"{t} 🎵 Canciones Infantiles | LUMI & FRIENDS",
                f"{k[:1].upper()+k[1:]} – ¡{t}! | Lumi & Friends",
                f"{t} | Canta y baila con Lumi, Nuba, Bombo y Pixel"]
    if e['coleccion'] == 'ADVENTURES':
        return [f"{t} | Cuentos Animados para Niños | LUMI & FRIENDS",
                f"{t} ✨ Aventura con Lumi y sus amigos",
                f"{k[:1].upper()+k[1:]}: {t} | Lumi & Friends"]
    return [f"{t} 🌙 Cuento para Dormir | LUMI DREAMS",
            f"{t} | Cuento Relajante para Niños antes de Dormir",
            f"{k[:1].upper()+k[1:]} – {t} | Lumi & Friends"]

def thumbs(e):
    c = COLOR[e['coleccion']]
    return [f"A · Primer plano del protagonista con expresión clara + objeto clave del episodio; fondo {c}; 3 palabras máx.",
            f"B · Grupo en el escenario principal, plano general amplio; etiqueta de colección; título en 2 líneas.",
            f"C · Momento emocional (reacción) en plano medio; texto mínimo o sin texto (solo logotipo)."]

for col, folder, name in [("MUSIC", "06-lumi-music", "LUMI MUSIC"), ("ADVENTURES", "07-lumi-adventures", "LUMI ADVENTURES"), ("DREAMS", "08-lumi-dreams", "LUMI DREAMS")]:
    items = [e for e in season if e['coleccion'] == col]
    o = [f"# {name} — Temporada 1 ({len(items)} conceptos)\n",
         "> Distribución provisional (12 Music · 12 Adventures · 6 Dreams). Se ajusta tras analizar los pilotos (ver estrategia, sección 6). "
         "Coste estimado = herramientas de IA + regeneraciones, **sin contar horas** (las horas están en el modelo financiero).\n",
         "| ID | Título | Duración | Complejidad | Coste est. | Potencial |\n|---|---|---|---|---|---|"]
    o += [f"| {e['id']} | {e['titulo']}{' ⭐ PILOTO' if e.get('piloto') else ''} | {e['dur']} | {e['complejidad']} | {e['coste']} € | {e['potencial']} |" for e in items]
    for e in items:
        tt = titles(e); th = thumbs(e)
        o.append(f"""
---
### {e['id']} · {e['titulo']}{' — ⭐ PILOTO (guion completo en 10-guiones-storyboards)' if e.get('piloto') else ''}

- **Sinopsis:** {e['sinopsis']}
- **Público:** {e['publico']}
- **Objetivo narrativo:** {e['objetivo']}
- **Personajes:** {e['personajes']}
- **Escenarios:** {e['escenarios']}
- **Duración:** {e['dur']}
- **Aprendizaje / valor:** {e['valor']}
- **Música:** {e['musica']}
- **Guion (escaleta):** {e['escaleta']}
- **Complejidad:** {e['complejidad']} · **Coste estimado:** {e['coste']} € · **Potencial comercial:** {e['potencial']}
- **Palabras clave:** {e['kw']}
- **Adaptación internacional:** {e['intl']}
- **Títulos (3 alternativas):** 1) {tt[0]} · 2) {tt[1]} · 3) {tt[2]}
- **Miniatura (3 alternativas):** {th[0]} / {th[1]} / {th[2]}""")
    w(P(folder, 'temporada-1.md'), "\n".join(o) + "\n")
    for e in items: e['titulos'] = titles(e); e['miniaturas'] = thumbs(e)

# ---------------- 13 · SEO: títulos y miniaturas ----------------
o = ["# 13 · Títulos, miniaturas y SEO por vídeo\n",
     "Reglas: título ≤ 70 caracteres visibles, tema buscado al principio, sin nombres de franquicias ajenas, sin MAYÚSCULAS completas, máx. 1 emoji. "
     "La miniatura debe **representar fielmente** el vídeo. Probar variantes con «Probar y comparar» de YouTube cuando esté disponible para el canal.\n",
     "| ID | Título A | Título B | Título C |\n|---|---|---|---|"]
o += [f"| {e['id']} | {e['titulos'][0]} | {e['titulos'][1]} | {e['titulos'][2]} |" for e in season]
o.append("\n## Plantilla de descripción (español)\n```\n{TÍTULO} — {SINOPSIS EN 1–2 FRASES}\n\n🎵 En este vídeo: {QUÉ APRENDEN / DISFRUTAN}\n👨‍👩‍👧 Para familias y educadores: {CONSEJO DE USO: p. ej. «úsala en la rutina de la mañana»}\n\nLUMI & FRIENDS: un mundo de música, magia y aventuras con Lumi, Nuba, Bombo y Pixel.\nContenido original creado con dirección creativa humana y herramientas de IA, revisado íntegramente por una persona antes de publicarse.\n\n📚 Más: lista {COLECCIÓN}\n#cancionesinfantiles #{TEMA} #lumiandfriends\n```\n")
o.append("## Plantilla de descripción (inglés)\n```\n{TITLE} — {SYNOPSIS}\n\n🎵 In this video: {LEARNING}\n👨‍👩‍👧 For parents & teachers: {TIP}\n\nLUMI & FRIENDS: a world of music, magic and adventures with Lumi, Nuba, Bombo and Pixel.\nOriginal content made with human creative direction and AI tools, fully reviewed by a person before publishing.\n```\n")
w(P('13-miniaturas-seo', 'titulos-miniaturas-seo.md'), "\n".join(o))

# ---------------- 18 · Calendario editorial (90 días + estacional) ----------------
start = dt.date(2027, 1, 11)  # editable: lunes de inicio de la fase 2
plan = [("MUS-02", "Piloto 1"), ("ADV-01", "Piloto 2"), ("DRM-01", "Piloto 3"), ("MUS-07", ""), ("MUS-01", ""),
        ("DRM-02", ""), ("MUS-03", ""), ("ADV-04", ""), ("MUS-04", ""), ("DRM-03", "")]
by_id = {e['id']: e for e in season}
rows = []
for i, (eid, note) in enumerate(plan):
    d = start + dt.timedelta(days=7 * i)
    e = by_id[eid]
    rows.append([d.isoformat(), "Largo 16:9", eid, e['coleccion'], e['titulo'], note, "Idea"])
    rows.append([(d + dt.timedelta(days=2)).isoformat(), "Short 9:16", eid, e['coleccion'], f"{e['titulo']} — momento 1", "derivado", "Idea"])
    rows.append([(d + dt.timedelta(days=4)).isoformat(), "Short 9:16", eid, e['coleccion'], f"{e['titulo']} — momento 2", "derivado", "Idea"])
seasonal = [("2027-02-14", "Amistad (San Valentín familiar): «Amigos para siempre» (canción 14)"), ("2027-03-20", "Primavera: «El jardín de las flores» (12)"),
            ("2027-06-21", "Verano: «La aventura del océano» (13) / «Las cuatro estaciones» (15)"), ("2027-08-20", "Vuelta al cole: rutinas, «El reloj musical se paró»"),
            ("2027-09-25", "Otoño + Halloween amable (publicar a finales de septiembre): disfraces sin miedo, «El pequeño dragón» (16)"),
            ("2027-11-05", "Navidad (publicar a primeros de noviembre): especial de invierno en el Valle"), ("cualquiera", "Cumpleaños: «La gran fiesta de Lumi» (20) — evergreen")]
with open(P('18-calendario', 'calendario-editorial.csv'), 'w', newline='', encoding='utf-8') as f:
    cw = csv.writer(f); cw.writerow(["fecha", "formato", "id", "coleccion", "titulo", "nota", "estado"]); cw.writerows(rows)
    for d, t in seasonal: cw.writerow([d, "Estacional", "", "", t, "publicar 3–4 semanas antes de la fecha", "Planificado"])

# ---------------- 17 · Datos semilla del dashboard ----------------
seed = dict(
  brand="LUMI & FRIENDS", generated=dt.date.today().isoformat(),
  episodes=[dict(id=e['id'], coleccion=e['coleccion'], titulo=e['titulo'], dur=e['dur'], estado="Idea", coste_est=e['coste'],
                 coste_real=0, horas=0, creditos=0, views=0, subs=0, retencion=0, ctr=0, ingresos=0, fecha_pub="",
                 seguridad=False, licencias=False, sinopsis=e['sinopsis'], kw=e['kw']) for e in season],
  songs=[dict(n=s['n'], titulo=s['titulo'], col=s['col'], tempo=s['tempo'], tono=s['tono'], dur=s['duracion'], estado="Letra escrita",
              herramienta="", licencia_ok=False, distribuida=False) for s in SONGS],
)
w(P('17-dashboard', 'data', 'seed.json'), json.dumps(seed, ensure_ascii=False, indent=1))
print(f"OK: {len(SONGS)} canciones, {len(season)} conceptos, {len(rows)} entradas de calendario")
