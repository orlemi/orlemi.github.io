#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pipeline determinista de «El Valle Luminoso».

Hace lo que NO necesita criterio creativo ni créditos: validar, calcular tiempos, subtítulos, plan de costes,
metadatos, montaje con FFmpeg y control de la revisión humana. Lo creativo (guion, imágenes, voces, música)
lo hace Claude Code con las skills y conectores instalados (ver CLAUDE.md y pipeline/INVENTARIO_HERRAMIENTAS.md).

Uso:  python3 lumi-friends/pipeline/lumi_pipeline.py <comando> <id-episodio> [opciones]

  nuevo <pilar> <titulo>    Crea scripts/<id>.json y las carpetas del episodio
  validar <id>              Reglas del canal (ritmo, duración, vocabulario, campos)
  tiempos <id>              Calcula inicio/fin de cada escena (episodes/<id>/timeline.json)
  srt <id>                  Subtítulos output/<id>/<id>.es.srt
  plan <id>                 Manifiesto de assets, prompts compuestos y coste estimado
  montar <id> [--rapido] [--zoom] [--sin-subs]   Vídeo (previsualización o 1080p) con ducking
  metadata <id>             output/<id>/metadata.md (títulos, descripción, capítulos, etiquetas)
  revision <id>             Crea la checklist de revisión humana
  firmar <id> --nombre X    Firma solo si la checklist está completa
  estado <id>               Resumen del estado

No llama a ninguna API. No sube nada a YouTube.
"""
import argparse, json, math, os, re, subprocess, sys, textwrap, shutil, datetime

BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
P = lambda *a: os.path.join(BASE, *a)

PILARES = {  # (min_seg, max_seg, color de luz, palabras por segundo, pausa entre escenas)
    'music': (120, 190, 'warm golden light, orange and yellow palette', 2.0, 3),
    'adventures': (240, 380, 'bright daylight, turquoise and green palette', 1.8, 4),
    'dreams': (480, 730, 'soft moonlight, deep blue and lavender palette, calm and dim', 1.3, 8),
}
MIN_ESCENA = {'music': 3, 'adventures': 3, 'dreams': 8}
PROHIBIDAS = ['monstruo', 'matar', 'muerte', 'morir', 'sangre', 'pelea', 'golpe', 'grit', 'terror', 'miedo', 'asust', 'peligro',
              'odio', 'tonto', 'estúpid', 'feo', 'cocomelon', 'peppa', 'bluey', 'baby shark', 'disney']
ETIQUETAS_SEGURAS_PROHIBIDAS = ['cocomelon', 'peppa', 'bluey', 'baby shark', 'disney', 'pixar', 'paw patrol']
DISCLAIMER = ("Contenido original creado con dirección creativa humana y herramientas de IA, "
              "revisado íntegramente por una persona antes de publicarse.")
CREDITOS = {'higgsfield_imagen': 2, 'vidiq_imagen': 22, 'vidiq_voz_por_1000': 28, 'vidiq_musica': 25}  # ver INVENTARIO


def cargar(id_):
    f = P('scripts', id_ + '.json')
    if not os.path.exists(f):
        sys.exit(f'No existe {f}')
    return json.load(open(f, encoding='utf-8'))


def guardar(id_, d):
    json.dump(d, open(P('scripts', id_ + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def pers():
    return {c['id']: c for c in json.load(open(P('bible', 'characters.json'), encoding='utf-8'))['personajes']}


def fmt(s, ms=False):
    s = max(0, s); h, r = divmod(int(s), 3600); m, sec = divmod(r, 60)
    return f'{h:02d}:{m:02d}:{sec:02d},{int((s % 1) * 1000):03d}' if ms else (f'{h}:{m:02d}:{sec:02d}' if h else f'{m:02d}:{sec:02d}')


def palabras(t): return len(re.findall(r'\w+', t or '', re.U))


def duracion_minima(d, esc):
    """Duración mínima de la escena según su texto, el pilar y la pausa del pilar."""
    _, _, _, pps, pausa = PILARES[d['pilar']]
    return math.ceil(palabras(esc.get('texto_narrador', '')) / pps + pausa)


def tiempos(d):
    t, out = 0.0, []
    for e in d['escenas']:
        dur = float(e['duracion_estimada_seg'])
        out.append({'id': e['id'], 'inicio': round(t, 2), 'fin': round(t + dur, 2), 'duracion': dur})
        t += dur
    return out, t


# ---------------------------------------------------------------- comandos
def c_nuevo(a):
    pilar = a.id.lower()
    if pilar not in PILARES:
        sys.exit('Pilar: music | adventures | dreams')
    n = 1 + len([f for f in os.listdir(P('scripts')) if f.startswith(pilar + '-') and f.endswith('.json')])
    id_ = f'{pilar}-{n:02d}'
    d = {'id': id_, 'pilar': pilar, 'titulo': ' '.join(a.resto), 'idioma': 'es', 'duracion_objetivo_seg': PILARES[pilar][0],
         'tema': '', 'valor': '', 'ritmo': {'palabras_por_seg': PILARES[pilar][3], 'pausa_escena_seg': PILARES[pilar][4]},
         'escenas': [], 'metadata': {'titulos': [], 'intro_descripcion': '', 'tags': []}}
    guardar(id_, d)
    for sub in ('episodes', 'assets', 'output'):
        os.makedirs(P(sub, id_), exist_ok=True)
    for sub in ('img', 'audio/narracion', 'audio/sfx', 'clips'):
        os.makedirs(P('assets', id_, sub), exist_ok=True)
    print(f'Creado {id_}: scripts/{id_}.json (rellénalo con /generar-guion)')


def c_validar(a):
    d = cargar(a.id); err, av = [], []
    pil = d.get('pilar')
    if pil not in PILARES: sys.exit('pilar inválido')
    mn, mx = PILARES[pil][0], PILARES[pil][1]
    req = ['id', 'texto_narrador', 'personaje_que_habla', 'emocion', 'duracion_estimada_seg', 'prompt_visual_consistente',
           'notas_musica_sfx', 'imagen', 'personajes_en_escena']
    conocidos = set(pers()) | {'narradora'}
    ids = set()
    for i, e in enumerate(d['escenas'], 1):
        for k in req:
            if k not in e or e[k] in (None, ''): err.append(f"{e.get('id', i)}: falta «{k}»")
        if e.get('id') in ids: err.append(f"{e.get('id')}: id repetido")
        ids.add(e.get('id'))
        dur = e.get('duracion_estimada_seg', 0)
        if dur < 3: err.append(f"{e['id']}: dura {dur}s (mínimo absoluto 3 s)")
        if dur < MIN_ESCENA[pil]: av.append(f"{e['id']}: {dur}s; en {pil} se recomienda ≥ {MIN_ESCENA[pil]} s")
        if 'texto_narrador' in e and dur < duracion_minima(d, e):
            err.append(f"{e['id']}: {dur}s no alcanza para leer el texto con calma (mínimo {duracion_minima(d, e)} s)")
        if str(e.get('personaje_que_habla', '')).lower() not in conocidos:
            err.append(f"{e['id']}: personaje «{e.get('personaje_que_habla')}» no está en la biblia")
        for p in e.get('personajes_en_escena', []):
            if p not in pers(): err.append(f"{e['id']}: personaje en escena «{p}» no existe")
        txt = (e.get('texto_narrador', '') or '').lower()
        for w in PROHIBIDAS:
            if w in txt: av.append(f"{e['id']}: vocabulario a revisar «{w}»")
        for fr in re.split(r'[.!?]\s+', e.get('texto_narrador', '')):
            if palabras(fr) > 20: av.append(f"{e['id']}: frase de {palabras(fr)} palabras (máx. recomendado 20)")
    _, total = tiempos(d)
    if not (mn <= total <= mx): err.append(f'duración total {fmt(total)} fuera del rango de {pil}: {fmt(mn)}–{fmt(mx)}')
    m = d.get('metadata', {})
    if len(m.get('titulos', [])) != 5: err.append('metadata.titulos debe tener 5 títulos')
    for t in m.get('titulos', []):
        if len(t) > 60: av.append(f'título de {len(t)} caracteres (máx. 60): {t[:40]}…')
    for tg in m.get('tags', []):
        if tg.lower() in ETIQUETAS_SEGURAS_PROHIBIDAS: err.append(f'etiqueta prohibida: {tg}')
    caps = [e for e in d['escenas'] if e.get('capitulo')]
    if len(caps) < 3: err.append('hacen falta al menos 3 escenas con «capitulo»')
    print(f"Escenas: {len(d['escenas'])} · duración total {fmt(total)} ({total:.0f}s) · rango {fmt(mn)}–{fmt(mx)}")
    for x in av: print('  AVISO ', x)
    for x in err: print('  ERROR ', x)
    print('RESULTADO:', 'NO VÁLIDO' if err else 'VÁLIDO' + (' (con avisos)' if av else ''))
    sys.exit(1 if err else 0)


def c_tiempos(a):
    d = cargar(a.id); tl, total = tiempos(d)
    os.makedirs(P('episodes', a.id), exist_ok=True)
    json.dump({'total_seg': total, 'escenas': tl}, open(P('episodes', a.id, 'timeline.json'), 'w'), indent=1)
    print(f'{len(tl)} escenas, total {fmt(total)}')


def trozos(texto, maxc=42):
    out = []
    for fr in re.split(r'(?<=[.!?…])\s+', texto.strip()):
        if not fr: continue
        l = textwrap.wrap(fr, maxc) or [fr]
        for i in range(0, len(l), 2): out.append('\n'.join(l[i:i + 2]))
    return out


def c_srt(a):
    d = cargar(a.id); tl, _ = tiempos(d); os.makedirs(P('output', a.id), exist_ok=True)
    cues, n = [], 1
    for e, t in zip(d['escenas'], tl):
        ch = trozos(e.get('texto_narrador', ''))
        if not ch: continue
        _, _, _, pps, pausa = PILARES[d['pilar']]
        cur = t['inicio'] + 1.0; limite = t['fin'] - 0.5
        for c in ch:  # cada subtítulo dura lo que tarda en decirse (ritmo del pilar), con un mínimo de lectura
            dur = max(palabras(c) / pps, 2.0)
            fin = min(cur + dur, limite)
            if fin - cur < 1.0: break
            cues.append((n, cur, fin - 0.1, c)); n += 1; cur = fin + 0.15
    with open(P('output', a.id, f'{a.id}.es.srt'), 'w', encoding='utf-8') as f:
        for n, s, e_, c in cues: f.write(f'{n}\n{fmt(s, True)} --> {fmt(e_, True)}\n{c}\n\n')
    print(f'{len(cues)} subtítulos → output/{a.id}/{a.id}.es.srt  (tiempos ESTIMADOS: reajustar con las locuciones reales)')


def prompt_escena(d, e, pj):
    cfg = json.load(open(P('bible', 'characters.json'), encoding='utf-8'))
    bloques = '; '.join(pj[p]['prompt_base'] for p in e['personajes_en_escena'])
    luz = PILARES[d['pilar']][2]
    return (f"{e['prompt_visual_consistente']}. Characters: {bloques}. {luz}. 16:9. {cfg['estilo_global']}. "
            f"Negative: {cfg['negativos']}")


def c_plan(a):
    d = cargar(a.id); pj = pers(); os.makedirs(P('episodes', a.id), exist_ok=True)
    imgs = {}
    for e in d['escenas']:
        im = imgs.setdefault(e['imagen'], {'imagen': e['imagen'], 'escenas': [], 'personajes': set(), 'prompt': None})
        im['escenas'].append(e['id']); im['personajes'] |= set(e['personajes_en_escena'])
        if im['prompt'] is None: im['prompt'] = prompt_escena(d, e, pj)
    refs = {k: pj[k]['referencia_imagen'] for k in pj}
    man = {'episodio': a.id, 'generado': str(datetime.date.today()), 'imagenes': [], 'voces': [], 'musica': {}, 'sfx': []}
    for k, im in imgs.items():
        man['imagenes'].append({'archivo': f'assets/{a.id}/img/{k}.png', 'escenas': im['escenas'], 'referencias': [refs[p] for p in sorted(im['personajes'])],
                                'prompt': im['prompt']})
    chars_voz = 0
    for e in d['escenas']:
        if e.get('texto_narrador'):
            man['voces'].append({'archivo': f"assets/{a.id}/audio/narracion/{e['id']}.mp3", 'personaje': e['personaje_que_habla'],
                                 'emocion': e['emocion'], 'texto': e['texto_narrador']})
            chars_voz += len(e['texto_narrador'])
        if e.get('notas_musica_sfx'): man['sfx'].append({'escena': e['id'], 'nota': e['notas_musica_sfx']})
    _, total = tiempos(d)
    man['musica'] = {'archivo': f'assets/{a.id}/audio/musica.mp3', 'duracion_seg': math.ceil(total), 'estilo': d.get('musica', {})}
    json.dump(man, open(P('episodes', a.id, 'manifest.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    n = len(imgs); bloques = math.ceil(chars_voz / 1000)
    c_h = n * CREDITOS['higgsfield_imagen']; c_v = n * CREDITOS['vidiq_imagen']
    c_voz = bloques * CREDITOS['vidiq_voz_por_1000']; c_mus = math.ceil(total / 180) * CREDITOS['vidiq_musica']
    md = f"""# Plan de producción · {a.id} · {d['titulo']}

Duración: **{fmt(total)}** · Escenas: **{len(d['escenas'])}** · Imágenes únicas: **{n}** · Caracteres de locución: **{chars_voz}**

## Coste estimado (precios observados el 29-11 y 12-12-2026; **verificar con estimate_* antes de gastar**)
| Concepto | Higgsfield | vidIQ |
|---|---|---|
| {n} imágenes | {c_h} créditos (≈2/imagen, Nano Banana Pro) | {c_v} créditos (22/imagen) |
| Locuciones ({chars_voz} caracteres) | consultar `estimate_audio_cost` | hasta {c_voz} créditos (28 por 1.000 caracteres) |
| Música ({math.ceil(total / 180)} pista/s de ≤180 s, instrumental) | consultar `estimate_audio_cost` | {c_mus} créditos |
| Clips de animación (opcional) | consultar `estimate_video_cost` | — |

Saldo conocido: Higgsfield 0,25 créditos · vidIQ 37 créditos (12-12-2026). **Nada se genera sin cita previa y aprobación.**

## Imágenes necesarias
""" + '\n'.join(f"- `{x['archivo']}` ← escenas {', '.join(x['escenas'])}" for x in man['imagenes']) + """

## Siguiente paso
`/producir-escenas` (con aprobación de gasto) → `/montar-video` → `/paquete-youtube` → revisión humana.
"""
    open(P('episodes', a.id, 'plan.md'), 'w', encoding='utf-8').write(md)
    print(md.split('## Imágenes')[0])


def tarjeta(path, d, im, escenas_txt, pj, w, h):
    from PIL import Image, ImageDraw, ImageFont
    img = Image.new('RGB', (w, h), (27, 42, 74)); dr = ImageDraw.Draw(img)
    for y in range(h):  # degradado azul noche
        c = int(27 + 25 * y / h); dr.line([(0, y), (w, y)], fill=(c, c + 15, 74 + int(30 * y / h)))
    def fuente(tam):
        for ruta in ('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'):
            if os.path.exists(ruta): return ImageFont.truetype(ruta, tam)
        return ImageFont.load_default(size=tam)
    f1 = fuente(max(14, h // 22)); f2 = fuente(max(11, h // 34))
    dr.text((w * .05, h * .06), f'MARCADOR · {im}', fill=(255, 230, 160), font=f1)
    dr.text((w * .05, h * .06 + h / 12), 'Aún no hay imagen generada para este plano', fill=(190, 200, 230), font=f2)
    y = h * .27
    for l in textwrap.wrap(escenas_txt, 58)[:9]:
        dr.text((w * .05, y), l, fill=(230, 235, 250), font=f2); y += h / 22
    x = w * .05
    for p in sorted(set(pj_ for pj_ in escenas_pers.get(im, []))):
        ref = os.path.join(BASE, pers()[p]['referencia_imagen'])
        if os.path.exists(ref):
            t = Image.open(ref).convert('RGB'); t.thumbnail((int(h * .22), int(h * .22))); img.paste(t, (int(x), int(h * .72))); x += t.width + 12
    img.save(path)


escenas_pers = {}


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: sys.exit('ffmpeg falló:\n' + r.stderr[-1500:])


def c_montar(a):
    d = cargar(a.id); pj = pers(); tl, total = tiempos(d)
    w, h, fps = (640, 360, 12) if a.rapido else (1920, 1080, 25)
    tmp = P('output', a.id, '_tmp'); shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
    faltan, hay_voz = set(), False
    for e in d['escenas']: escenas_pers.setdefault(e['imagen'], [])
    for e in d['escenas']: escenas_pers[e['imagen']] = sorted(set(escenas_pers[e['imagen']]) | set(e['personajes_en_escena']))
    segs, auds = [], []
    for k, (e, t) in enumerate(zip(d['escenas'], tl)):
        dur = t['duracion']; src = None
        for ext in ('png', 'jpg', 'jpeg'):
            c = P('assets', a.id, 'img', f"{e['imagen']}.{ext}")
            if os.path.exists(c): src = c; break
        if not src:
            faltan.add(e['imagen']); src = os.path.join(tmp, f"{e['imagen']}.png")
            if not os.path.exists(src): tarjeta(src, d, e['imagen'], e['prompt_visual_consistente'], pj, w, h)
        seg = os.path.join(tmp, f's{k:03d}.mp4')
        vf = f'scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:color=0x1B2A4A'
        if a.zoom and not a.rapido:
            vf = f"scale=2*{w}:2*{h}:force_original_aspect_ratio=decrease,pad=2*{w}:2*{h}:(ow-iw)/2:(oh-ih)/2:color=0x1B2A4A," \
                 f"zoompan=z='1+0.00006*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={w}x{h}:fps={fps}"
        fade = 1.0
        vf += f',fade=t=in:st=0:d={fade},fade=t=out:st={dur - fade:.2f}:d={fade},format=yuv420p'
        run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-framerate', str(fps), '-t', f'{dur:.2f}', '-i', src, '-vf', vf, '-r', str(fps),
             '-c:v', 'libx264', '-preset', 'ultrafast' if a.rapido else 'medium', '-crf', '28' if a.rapido else '20', seg])
        segs.append(seg)
        wav = os.path.join(tmp, f'a{k:03d}.wav'); voz = None
        for ext in ('mp3', 'wav', 'm4a'):
            c = P('assets', a.id, 'audio', 'narracion', f"{e['id']}.{ext}")
            if os.path.exists(c): voz = c; break
        if voz:
            hay_voz = True
            run(['ffmpeg', '-y', '-v', 'error', '-i', voz, '-af', f'adelay=1000|1000,apad=whole_dur={dur:.2f}', '-t', f'{dur:.2f}', '-ar', '44100', '-ac', '2', wav])
        else:
            run(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', f'anullsrc=r=44100:cl=stereo', '-t', f'{dur:.2f}', wav])
        auds.append(wav)
    lista = os.path.join(tmp, 'v.txt'); open(lista, 'w').write(''.join(f"file '{s}'\n" for s in segs))
    run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lista, '-c', 'copy', os.path.join(tmp, 'video.mp4')])
    lista = os.path.join(tmp, 'a.txt'); open(lista, 'w').write(''.join(f"file '{s}'\n" for s in auds))
    run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lista, '-c', 'copy', os.path.join(tmp, 'voz.wav')])
    mus = None
    for ext in ('mp3', 'wav', 'm4a'):
        c = P('assets', a.id, 'audio', f'musica.{ext}')
        if os.path.exists(c): mus = c
    if mus:
        run(['ffmpeg', '-y', '-v', 'error', '-stream_loop', '-1', '-i', mus, '-t', f'{total:.2f}', '-af', 'volume=0.5', os.path.join(tmp, 'mus.wav')])
    else:  # tono guía de marcador: acorde suave y lento
        run(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', 'sine=f=110:d=%d' % math.ceil(total), '-f', 'lavfi', '-i', 'sine=f=164.81:d=%d' % math.ceil(total),
             '-f', 'lavfi', '-i', 'sine=f=220:d=%d' % math.ceil(total), '-filter_complex', '[0][1][2]amix=inputs=3,tremolo=f=0.15:d=0.4,volume=0.08', '-t', f'{total:.2f}',
             os.path.join(tmp, 'mus.wav')])
    mezcla = os.path.join(tmp, 'mezcla.wav')
    lufs = '-18' if d['pilar'] == 'dreams' else '-14'
    run(['ffmpeg', '-y', '-v', 'error', '-i', os.path.join(tmp, 'mus.wav'), '-i', os.path.join(tmp, 'voz.wav'), '-filter_complex',
         '[0][1]sidechaincompress=threshold=0.03:ratio=8:attack=50:release=800[m];[m][1]amix=inputs=2:normalize=0,'
         f'loudnorm=I={lufs}:TP=-1.5:LRA=7', '-ar', '44100', mezcla])
    srt = P('output', a.id, f'{a.id}.es.srt')
    nombre = f"{a.id}_{'previsualizacion' if a.rapido else '1080p'}.mp4"; salida = P('output', a.id, nombre)
    vf = None
    if not a.sin_subs and os.path.exists(srt):
        est = 'FontName=DejaVu Sans,FontSize=%d,PrimaryColour=&H00FFFFFF&,OutlineColour=&H00402010&,BorderStyle=1,Outline=1,Shadow=0,MarginV=%d' % (14 if a.rapido else 30, 14 if a.rapido else 50)
        vf = f"subtitles='{srt}':force_style='{est}'"
    cmd = ['ffmpeg', '-y', '-v', 'error', '-i', os.path.join(tmp, 'video.mp4'), '-i', mezcla]
    if vf: cmd += ['-vf', vf, '-c:v', 'libx264', '-preset', 'ultrafast' if a.rapido else 'medium', '-crf', '28' if a.rapido else '20', '-pix_fmt', 'yuv420p']
    else: cmd += ['-c:v', 'copy']
    cmd += ['-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', salida]
    run(cmd); shutil.rmtree(tmp, ignore_errors=True)
    print(f'Hecho: output/{a.id}/{nombre} ({fmt(total)})')
    if faltan: print('  Marcadores de posición (sin imagen generada):', ', '.join(sorted(faltan)))
    if not hay_voz: print('  SIN locuciones reales: la pista de voz es silencio y la música es un tono guía de marcador.')
    if not mus: print('  SIN música real.')
    print('  NO es un vídeo publicable hasta tener todos los assets reales y la revisión humana firmada.')


def c_metadata(a):
    d = cargar(a.id); tl, total = tiempos(d); m = d['metadata']
    caps = [(t['inicio'], e['capitulo']) for e, t in zip(d['escenas'], tl) if e.get('capitulo')]
    if caps and caps[0][0] != 0: caps[0] = (0, caps[0][1])
    ok = len(caps) >= 3 and all(caps[i + 1][0] - caps[i][0] >= 10 for i in range(len(caps) - 1))
    md = f"# Metadatos · {d['titulo']} ({a.id})\n\n> Borrador para revisión humana. Duración: {fmt(total)}.\n\n## Títulos (elige uno; ≤ 60 caracteres)\n"
    md += ''.join(f'{i}. {t}  _({len(t)} car.)_\n' for i, t in enumerate(m['titulos'], 1))
    md += f"\n## Descripción\n```\n{m['intro_descripcion']}\n\n"
    md += 'En este vídeo:\n' + '\n'.join(f'{fmt(s)} {n}' for s, n in caps) + '\n\n'
    md += f"👨‍👩‍👧 Para familias y educadores: {d.get('consejo_familias', 'Úsalo en la rutina de antes de dormir, con luz baja y volumen suave.')}\n\n"
    md += 'El Valle Luminoso: un mundo de música, magia y aventuras con Lumi, Nuba, Bombo y Pixel.\n' + DISCLAIMER + '\n\n#cuentosparadormir #valleluminoso #cuentosinfantiles\n```\n'
    md += f"\n## Capítulos {'(válidos)' if ok else '(REVISAR: mínimo 3 y 10 s entre cada uno)'}\n```\n" + '\n'.join(f'{fmt(s)} {n}' for s, n in caps) + '\n```\n'
    md += '\n## Etiquetas\n```\n' + ', '.join(m['tags']) + '\n```\n'
    md += '\n## Ajustes de subida (obligatorios)\n- Visibilidad: **Privado** hasta la firma de la revisión humana\n- Audiencia: **«Sí, es contenido para niños»**\n- Contenido alterado o sintético: revisar la declaración (animación no realista; mantener la frase de IA en la descripción)\n'
    md += '- Lista: LUMI DREAMS · Idioma: español · Categoría: Educación\n- Subir el SRT revisado (los tiempos de la maqueta son estimados)\n- Comentarios, tarjetas y pantallas finales: no disponibles en contenido infantil\n'
    open(P('output', a.id, 'metadata.md'), 'w', encoding='utf-8').write(md)
    print(f'metadata.md ✔ · capítulos: {"válidos" if ok else "REVISAR"}')


CHECK = """# Revisión humana · {id} · {titulo}

> Una persona debe ver el vídeo COMPLETO, con sonido, de principio a fin. No se automatiza. Marca cada casilla con [x] solo cuando lo hayas comprobado.

## A. Seguridad y bienestar infantil
- [ ] Sin sustos, persecuciones, villanos ni sensación de peligro
- [ ] Sin conductas peligrosas imitables
- [ ] Sin destellos (> 3 por segundo) ni patrones parpadeantes
- [ ] Ningún plano dura menos de 3 s (DREAMS: 8 s o más) y las transiciones son suaves
- [ ] Volumen estable (DREAMS ≈ −18 LUFS; otros ≈ −14), sin picos ni sonidos estridentes
- [ ] Mensaje positivo y final tranquilo; sin técnicas de retención manipuladoras
- [ ] Sin publicidad, marcas ni llamadas a comprar o suscribirse dirigidas a niños

## B. Coherencia de personajes
- [ ] Lumi, Nuba, Bombo y Pixel mantienen forma, color y accesorio fijo en TODAS las imágenes
- [ ] Voces coherentes con la ficha de cada personaje y siempre la misma voz
- [ ] Sin texto ilegible ni artefactos en las imágenes

## C. Audio
- [ ] Locución clara, pausada y sin cortes ni errores de pronunciación
- [ ] Música suave que no tapa la voz (ducking correcto)
- [ ] Sin silencios largos ni clics al unir escenas

## D. Subtítulos y metadatos
- [ ] SRT revisado y sincronizado con las locuciones reales
- [ ] Título, descripción, capítulos y etiquetas revisados; la descripción incluye la frase de IA
- [ ] «Creado para niños» marcado; subida en PRIVADO

## E. Derechos
- [ ] Herramientas usadas en un plan con uso comercial y términos guardados (19-politicas-licencias)
- [ ] Filas añadidas en el registro de licencias; costes anotados
- [ ] Nada se parece a personajes, canciones o voces ajenas

Revisado por: ____________   Fecha: ________   Decisión: ☐ Publicar ☐ Corregir ☐ Descartar
"""


def c_revision(a):
    d = cargar(a.id); f = P('episodes', a.id, 'REVISION_HUMANA.md')
    if os.path.exists(f): print('Ya existe', f); return
    os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'w', encoding='utf-8').write(CHECK.format(id=a.id, titulo=d['titulo']))
    print('Creada', f)


def c_firmar(a):
    f = P('episodes', a.id, 'REVISION_HUMANA.md')
    if not os.path.exists(f): sys.exit('Falta la checklist: ejecuta «revision» primero')
    t = open(f, encoding='utf-8').read(); pend = len(re.findall(r'^- \[ \]', t, re.M))
    if pend: sys.exit(f'No se puede firmar: quedan {pend} casillas sin marcar. La revisión es de una persona.')
    json.dump({'episodio': a.id, 'firmado_por': a.nombre, 'fecha': str(datetime.date.today())}, open(P('episodes', a.id, 'firma.json'), 'w'), ensure_ascii=False)
    print('Firmado por', a.nombre)


def c_estado(a):
    d = cargar(a.id); tl, total = tiempos(d)
    ex = lambda *x: os.path.exists(P(*x))
    n_img = len({e['imagen'] for e in d['escenas']})
    got = len([k for k in {e['imagen'] for e in d['escenas']} if any(ex('assets', a.id, 'img', f'{k}.{x}') for x in ('png', 'jpg', 'jpeg'))])
    voz = len([e for e in d['escenas'] if any(ex('assets', a.id, 'audio', 'narracion', f"{e['id']}.{x}") for x in ('mp3', 'wav', 'm4a'))])
    print(f"{a.id} · {d['titulo']} · {fmt(total)}\n  guion: {len(d['escenas'])} escenas\n  imágenes reales: {got}/{n_img}\n  locuciones reales: {voz}/{len(d['escenas'])}"
          f"\n  música real: {'sí' if any(ex('assets', a.id, 'audio', 'musica.' + x) for x in ('mp3', 'wav', 'm4a')) else 'no'}"
          f"\n  SRT: {'sí' if ex('output', a.id, a.id + '.es.srt') else 'no'} · metadata: {'sí' if ex('output', a.id, 'metadata.md') else 'no'}"
          f"\n  revisión humana: {'FIRMADA' if ex('episodes', a.id, 'firma.json') else 'pendiente'}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cmd'); ap.add_argument('id'); ap.add_argument('resto', nargs='*')
    ap.add_argument('--rapido', action='store_true'); ap.add_argument('--zoom', action='store_true')
    ap.add_argument('--sin-subs', action='store_true'); ap.add_argument('--nombre', default='')
    a = ap.parse_args()
    f = {'nuevo': c_nuevo, 'validar': c_validar, 'tiempos': c_tiempos, 'srt': c_srt, 'plan': c_plan, 'montar': c_montar,
         'metadata': c_metadata, 'revision': c_revision, 'firmar': c_firmar, 'estado': c_estado}.get(a.cmd)
    if not f: sys.exit('Comando desconocido. Mira --help')
    if a.cmd == 'firmar' and not a.nombre: sys.exit('Indica --nombre de la persona que revisa')
    f(a)


if __name__ == '__main__':
    main()
