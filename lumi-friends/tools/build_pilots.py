# -*- coding: utf-8 -*-
"""Genera guiones técnicos, listas de planos (CSV/JSON) y prompts por plano de los 3 pilotos.
Uso:  python3 lumi-friends/tools/build_pilots.py
"""
import csv, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from pilots_data import PILOTS, CHAR_BLOCK, STYLE, NEG
from catalog_songs import PILOT1_LYRICS
from catalog_season import TITLES
PILOT_ID = {1: 'MUS-02', 2: 'ADV-01', 3: 'DRM-01'}

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
P = lambda *a: os.path.join(ROOT, *a)
os.makedirs(P('10-guiones-storyboards', 'csv'), exist_ok=True); os.makedirs(P('11-prompts'), exist_ok=True)

def tc(s):  # segundos -> m:ss
    return f"{int(s // 60)}:{int(s % 60):02d}"

PLANO_EN = {"Gran plano general": "extreme wide establishing shot", "Plano general": "wide shot", "Plano general frontal": "wide frontal shot",
            "Plano general lateral": "wide side tracking shot", "Plano medio": "medium shot", "Plano medio conjunto": "medium group shot",
            "Primer plano": "close-up", "Plano detalle": "detail insert shot", "Contrapicado": "gentle low-angle shot", "Contrapicado suave": "gentle low-angle shot",
            "Plano alto (no cenital)": "high angle shot (not top-down)", "Plano cenital suave": "soft high top-down shot", "Plano medio desde detrás": "medium shot from behind",
            "Plano medio interior": "medium interior shot", "Gran plano general cielo": "extreme wide sky shot", "Plano general cielo": "wide sky shot", "Plano fijo": "static wide shot"}
CAM_EN = lambda c: (c.replace("Dolly in muy lento", "very slow dolly in").replace("Dolly in lento", "slow dolly in").replace("Dolly in suave", "gentle dolly in")
                    .replace("Dolly out muy lento", "very slow dolly out").replace("Dolly out lento", "slow dolly out").replace("Fija", "static camera")
                    .replace("Paneo", "pan").replace("Grúa ascendente", "crane up").replace("Grúa hacia atrás", "crane back").replace("Órbita", "orbit")
                    .replace("Travelling", "tracking").replace("Tilt up", "tilt up").replace("lento", "slow"))

def chars_in(text):
    return [k for k in CHAR_BLOCK if re.search(r'\b' + k + r'\b', text)]

def frame_prompt(p, sec, shot, which):
    dur, plano, cam, pos, audio, expr, ini, fin, sfx = shot
    ch = chars_in(pos) or chars_in(audio)
    chars = "; ".join(CHAR_BLOCK[c] for c in ch) if ch else "no characters"
    moment = ini if which == "inicial" else fin
    ar = "16:9"
    return (f"{PLANO_EN.get(plano, plano)}, {ar}. Scene: {pos}. Frame moment: {moment}. Expressions: {expr}. "
            f"Characters: {chars}. Setting: {sec['escenario']}, in the original whimsical world of Glow Valley. "
            f"Lighting: {sec['luz']}. {STYLE}. Negative: {NEG}.")

def anim_prompt(sec, shot):
    dur, plano, cam, pos, audio, expr, ini, fin, sfx = shot
    d = min(dur, 10)
    return (f"Image-to-video, {d}s{' (generate in 2 parts and cut)' if dur > 10 else ''}. Start frame: «{ini}» → end frame: «{fin}». "
            f"Motion: {pos}. Camera: {CAM_EN(cam)}. Gentle, smooth, slow-in/slow-out animation, keep character designs exactly as reference images, "
            f"no morphing, no new characters, no text, no flashing, soft natural motion suitable for preschool children.")

all_index = []
for n, p in PILOTS.items():
    rows, t, k = [], 0.0, 0
    for sec in p['secciones']:
        for j, shot in enumerate(sec['shots']):
            k += 1
            dur, plano, cam, pos, audio, expr, ini, fin, sfx = shot
            rows.append(dict(plano_n=k, id=f"{p['codigo']}_SH{k:03d}", seccion=sec['nombre'], tc_in=tc(t), tc_out=tc(t + dur), dur_s=dur,
                             plano=plano, camara=cam, posiciones_accion=pos, audio=audio, expresiones=expr, fotograma_inicial=ini, fotograma_final=fin,
                             sfx=sfx, luz=sec['luz'], escenario=sec['escenario'], transicion=sec['trans_in'] if j == 0 else "Corte",
                             prompt_img_ini=frame_prompt(p, sec, shot, "inicial"), prompt_img_fin=frame_prompt(p, sec, shot, "final"), prompt_anim=anim_prompt(sec, shot)))
            t += dur
    total = t
    slug = re.sub(r'[^a-z0-9]+', '-', p['titulo'].lower().replace('í', 'i').replace('é', 'e').replace('ñ', 'n').replace('ó', 'o').replace('á', 'a')).strip('-')
    base = f"piloto-{n}-{slug}"
    # CSV + JSON
    with open(P('10-guiones-storyboards', 'csv', f"{base}-planos.csv"), 'w', newline='', encoding='utf-8') as f:
        cw = csv.DictWriter(f, fieldnames=list(rows[0].keys())); cw.writeheader(); cw.writerows(rows)
    with open(P('10-guiones-storyboards', 'csv', f"{base}-planos.json"), 'w', encoding='utf-8') as f:
        json.dump(dict(codigo=p['codigo'], titulo=p['titulo'], coleccion=p['coleccion'], duracion_s=total, planos=rows), f, ensure_ascii=False, indent=1)

    # Guion técnico
    o = [f"# Piloto {n} — {p['coleccion']}: «{p['titulo']}»\n",
         f"**Código:** `{p['codigo']}` · **Duración objetivo:** {p['objetivo_dur']} · **Duración calculada:** **{tc(total)}** ({total:.0f} s) · **Planos:** {len(rows)}\n",
         f"**Resumen:** {p['resumen']}\n",
         "Archivos asociados: lista de planos `csv/" + base + "-planos.csv` (importable en hojas de cálculo y en el dashboard), "
         f"storyboard visual `storyboards/{base}.png` y prompts por plano en `11-prompts/{base}-prompts.md`.\n",
         "## 1. Guion literario (diálogos exactos)\n", p['literario'], ""]
    if n == 1:
        o += ["## 2. Canción original — letra y tiempos\n", "*(Tiempos relativos al inicio de la canción; en el vídeo, la canción empieza en 0:04 tras la intro.)*\n",
              "```", PILOT1_LYRICS, "```", "", "Ficha musical completa: `09-canciones/canciones-originales.md` → canción n.º 2.\n"]
    elif p.get('cancion'):
        o += ["## 2. Canción original integrada\n", p['cancion'], ""]
    else:
        o += ["## 2. Música\n", "Canción «El mundo de los sueños» (n.º 19 del catálogo) + ambiente original: pad cálido, arpa y caja de música en Re y Fa mayor, a 60–66 BPM. "
              "Sin percusión. Mezcla a −18 LUFS. La voz narradora queda siempre 8–10 dB por encima de la música.\n"]
    o += ["## 3. Guion técnico y lista de planos\n",
          "| # | TC | Dur. | Plano | Cámara | Posiciones / acción | Audio (diálogo · letra · narración) | Expresiones | Fotograma inicial → final | SFX |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    cur = None
    for r in rows:
        if r['seccion'] != cur:
            cur = r['seccion']
            o.append(f"| | | | **{cur}** | | *Escenario:* {r['escenario']} | *Luz:* {r['luz']} | | *Transición de entrada:* {r['transicion']} | |")
        o.append(f"| {r['plano_n']} | {r['tc_in']} | {r['dur_s']} s | {r['plano']} | {r['camara']} | {r['posiciones_accion']} | {r['audio']} | {r['expresiones']} | {r['fotograma_inicial']} → {r['fotograma_final']} | {r['sfx']} |")
    dreams = p['coleccion'] == 'LUMI DREAMS'
    o += ["", "## 4. Continuidad",
          "- Posiciones de pantalla constantes dentro de cada escena (regla de los 180°): " + ("Lumi siempre a la izquierda de cámara en los planos conjuntos; Bombo a la derecha; Nuba y Pixel en el centro." if n != 3 else "Lumi mira siempre hacia la derecha de cámara en el viaje de ida y hacia la izquierda en el regreso."),
          "- Accesorios siempre visibles: pañuelo de Lumi, mochila de Nuba, peto de Bombo, antena de Pixel." + (" La mantita lavanda de Chispa la conserva desde la ESC. 5 hasta que sale volando." if n == 2 else "") + (" Lumi lleva el pañuelo y la mantita desde la ESC. 2 hasta el final." if n == 3 else ""),
          "- La luz evoluciona según el guion y nunca salta hacia atrás (" + ("mañana → mediodía → media tarde" if n == 1 else "atardecer → crepúsculo → noche" if n == 2 else "noche constante, cada vez más tenue") + ").",
          "- Cada fotograma final de un plano es la referencia del inicial del siguiente cuando hay continuidad de acción.", "",
          "## 5. Instrucciones de montaje",
          f"1. Proyecto a 1920×1080, 24 fps (exportación también a 3840×2160 si las fuentes lo permiten). Línea de tiempo según el CSV (TC exacto).",
          f"2. Colocar primero la **pista de audio maestra** ({'canción' if n == 1 else 'diálogos + canción' if n == 2 else 'narración + canción'}) y cortar al ritmo: " + ("cortes en el tiempo 1 del compás (118 BPM = 0,508 s por tiempo)." if n == 1 else "cortes en pausas de diálogo, nunca a mitad de frase." if n == 2 else "solo fundidos encadenados de 1,5–2 s; nada de cortes secos."),
          "3. Transiciones: las indicadas en cada sección; dentro de una sección, corte. " + ("Prohibido cualquier destello, zoom rápido o *shake*." if dreams else "Sin *whip pans* ni zooms bruscos."),
          "4. Etalonaje: aplicar una LUT de colección (cálida para MUSIC, turquesa-dorada para ADVENTURES, azul-lavanda con negros elevados para DREAMS). Saturación moderada.",
          f"5. Audio: diálogos y narración a −16/−18 LUFS de referencia; mezcla final a {'−18' if dreams else '−14'} LUFS integrados, pico −1 dBTP. Revisar el volumen relativo de los SFX (≤ −6 dB respecto a la voz).",
          "6. Subtítulos: crear un archivo SRT con los diálogos y la letra (accesibilidad y SEO). Estilo: Nunito 800 blanca con contorno.",
          "7. Revisión de seguridad infantil (19-politicas-licencias/checklist-publicacion.md) **antes** de exportar la versión final.",
          "8. Exportar a H.264 High, 1080p24, 16–20 Mbps, AAC 320 kbps 48 kHz. Nombre de archivo: `" + p['codigo'] + "_FINAL_v01_1080p.mp4`.", ""]
    if n == 3:
        o.append("**Nota sobre la ESC. 5 (canción):** las 16 secuencias de planos de la canción se generan como planos de 10–11 s con movimiento mínimo (flores que se mecen, estrellas que derivan, columpio). Se pueden reutilizar fondos con *parallax* en el editor (capas separadas de nubes y estrellas), lo que reduce el coste de vídeo IA un 50–60 %.\n")
    # Miniaturas, descripción y verticales
    th = {1: ["Lumi y Trici bailando, primer plano, Lumi con cara de alegría; texto «¡A BAILAR!»; fondo amarillo-naranja con helechos.",
              "Plano general de los 7 personajes bailando en el valle; título «El baile de los dinosaurios» en 2 líneas.",
              "Bombo sentado dentro de la huella gigante, riendo; texto «¿DE QUIÉN ES?»; Ptera arriba."],
          2: ["Lumi agachado mirando a Chispa con su brillo cálido bajo la hoja; texto «¡UNA ESTRELLA!»; fondo de bosque al crepúsculo.",
              "Los cuatro en la cima con Chispa en el columpio y el cielo estrellado; título «La estrella perdida».",
              "Chispa sonriendo y brillando, primer plano; logotipo pequeño, sin texto."],
          3: ["Lumi con los ojos entrecerrados en la ventana del tren de luz; luna; texto «A DORMIR 🌙».",
              "El tren de los sueños entre nubes bajo la luna; título «El tren de los sueños».",
              "Lumi en el columpio de la luna a contraluz, sin texto; etiqueta LUMI DREAMS."]}[n]
    desc = {1: "¡Pum, pum! ¿Quién hace ese ruido? Lumi, Nuba, Bombo y Pixel descubren el Valle de los Dinosaurios y aprenden el baile de Trici, Lonchi y Ptera. Una canción original para moverse, contar pasos y reír en familia.\n\n🦕 Pasos: el pisotón de Trici, el estiramiento de Lonchi y el vuelo de Ptera.\n👨‍👩‍👧 Para familias y educadores: perfecta para pausas activas en casa o en clase.",
            2: "Una estrellita llamada Chispa cae en el Bosque Musical y ha perdido su brillo. ¿Podrán Lumi y sus amigos devolverla al cielo? Una aventura sobre ayudar a quien tiene miedo y lo que conseguimos cuando cooperamos.\n\n✨ Valor: empatía y cooperación.\n👨‍👩‍👧 Para familias: preguntad después «¿cómo ayudó cada amigo a Chispa?».",
            3: "Lumi no se puede dormir… hasta que un tren de luz le invita a un viaje tranquilo por las nubes, un lago de estrellas y el Planeta de los Sueños. Un cuento narrado con música suave, sin sonidos repentinos, para el momento de antes de dormir.\n\n🌙 Incluye una pequeña respiración guiada.\n👨‍👩‍👧 Nota para familias: contenido de relajación pensado como parte de una rutina; no sustituye el consejo profesional sobre el sueño."}[n]
    vert = {1: ["Short 1 (30 s): estribillo completo (0:34–0:54 de la canción) + Bombo en la huella. Reencuadre 9:16 centrado en Lumi y Trici.",
                "Short 2 (35 s): Paso 1 «el pisotón de Trici» completo, con texto en pantalla «¡Hazlo conmigo!» (para adultos que lo ponen).",
                "Short 3 (25 s): Paso 3 «el vuelo de Ptera» con los brazos-alas."],
            2: ["Short 1 (40 s): el intento de Bombo (ESC. 4) — gag completo con final de risa.",
                "Short 2 (45 s): canción «Brilla, Chispa» completa.",
                "Short 3 (30 s): lanzamiento con el columpio + «¡Gracias, amigos!»."],
            3: ["Short 1 (45 s): respiración de las nubes (ESC. 3), versión autónoma.",
                "Short 2 (50 s): Lumi en el columpio de la luna + estrofa de la canción.",
                "Recomendación: DREAMS no se promociona de forma agresiva con Shorts; el Short invita al vídeo largo para la rutina de la noche."]}[n]
    tt, tx = TITLES[PILOT_ID[n]]
    o += ["## 6. Títulos (revisados con /yt-package)", *[f"{i+1}. {x}" for i, x in enumerate(tt)], f"Texto de la miniatura: **{tx}**", "",
          "## 6b. Miniaturas (3 alternativas)", *[f"{i+1}. {x}" for i, x in enumerate(th)],
          "Plantilla base: `03-identidad-visual/svg/miniatura-plantilla-" + {1: "music", 2: "adventures", 3: "dreams"}[n] + ".svg` (sustituir los personajes 2D por los renders 3D del episodio).", "",
          "## 7. Descripción para YouTube (español)", "```", desc, "", "Lumi y el Valle Luminoso: un mundo de música, magia y aventuras.",
          "Contenido original creado con dirección creativa humana y herramientas de IA, revisado íntegramente por una persona antes de publicarse.", "```", "",
          "## 8. Adaptaciones verticales (9:16)", *[f"- {x}" for x in vert],
          "- Reencuadre: las zonas seguras de los Shorts dejan libres los 250 px inferiores y los 120 px superiores. Recolocar los personajes en el tercio central.", ""]
    with open(P('10-guiones-storyboards', f"{base}.md"), 'w', encoding='utf-8') as f: f.write("\n".join(o))

    # Prompts por plano
    q = [f"# Prompts de producción — Piloto {n}: «{p['titulo']}»\n",
         "**Cómo usarlos:** 1) Genera el **fotograma inicial** con la herramienta de imagen, adjuntando la imagen de referencia maestra (IRM) de cada personaje que aparece. "
         "2) Genera el **fotograma final** partiendo del inicial (edición con la imagen como referencia). 3) Anima con *image-to-video* usando ambos fotogramas (si la herramienta admite fotograma final) y el prompt de animación. "
         "4) Registra en el dashboard los créditos consumidos y las regeneraciones.\n",
         "Los bloques fijos (personajes, estilo y negativos) están en inglés porque las herramientas de imagen y vídeo suelen interpretarlos mejor así. Las descripciones de acción y escenario se mantienen en español para que coincidan con el guion: casi todas las herramientas actuales las entienden, pero si una falla, traduce solo esa parte y **no toques los bloques fijos**.\n"]
    for r in rows:
        q += [f"## {r['id']} · {r['tc_in']}–{r['tc_out']} · {r['seccion']}", f"*{r['plano']} · {r['camara']} · {r['dur_s']} s*", "",
              "**Fotograma inicial**", "```", r['prompt_img_ini'], "```", "**Fotograma final**", "```", r['prompt_img_fin'], "```", "**Animación**", "```", r['prompt_anim'], "```", ""]
    with open(P('11-prompts', f"{base}-prompts.md"), 'w', encoding='utf-8') as f: f.write("\n".join(q))
    all_index.append((n, p['titulo'], tc(total), len(rows), base))
    print(f"Piloto {n}: {len(rows)} planos, {tc(total)}")
