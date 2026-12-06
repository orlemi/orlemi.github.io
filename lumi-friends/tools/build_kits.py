#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera un kit de producción por vídeo a partir de los documentos del proyecto.

Lee: 06/07/08 temporada-1.md (fichas), 13-miniaturas-seo (títulos y texto de miniatura),
04-personajes/biblia-de-personajes.md (prompts maestros) y 18-calendario (orden de publicación).
Escribe: produccion/kits/KIT_<ID>.md y produccion/kits/INDEX.md.

Uso: python3 lumi-friends/tools/build_kits.py
No llama a ninguna API ni gasta créditos. Los fotogramas clave salen de la escaleta de cada ficha:
son una PROPUESTA que hay que revisar antes de generar imágenes.
"""
import csv, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
CREDITOS_IMAGEN = 22  # créditos de vidIQ por imagen (precio observado el 29-11-2026; verificar)
MAX_FOTOGRAMAS = 12

STYLE = ('high-end 3D animated feature film style, original character design, soft rounded shapes, premium plush and fabric '
         'textures, soft cinematic lighting, sharp focus, no text, no logos, mitten hands without fingers')
NEG = ('Negative: no text, no watermark, no extra fingers, no deformed limbs, no realistic animal anatomy, no sharp teeth, '
       'no scary expression, no flashing lights, no franchise characters, no clothing changes')
LUZ = {'MUS': 'warm golden light, orange and yellow palette', 'ADV': 'bright daylight, turquoise and green palette',
       'DRM': 'soft night light, deep blue and lavender palette, calm'}
CONSEJO = {'MUS': 'ponla en la rutina diaria o para cantar y bailar juntos',
           'ADV': 'después de verlo, pregúntale qué haría él o ella en el lugar de los personajes',
           'DRM': 'ponlo en el momento tranquilo antes de dormir, con luz baja y volumen suave'}
BASE_TAGS = ['canciones infantiles', 'cuentos infantiles', 'dibujos animados para niños', 'valle luminoso', 'lumi',
             'preescolar', 'música infantil']


def leer(*p):
    with open(os.path.join(ROOT, *p), encoding='utf-8') as f:
        return f.read()


def fichas():
    out = {}
    for f in ('06-lumi-music', '07-lumi-adventures', '08-lumi-dreams'):
        t = leer(f, 'temporada-1.md')
        for m in re.finditer(r'^### ((?:MUS|ADV|DRM)-\d+) · (.+?)$(.*?)(?=^---|\Z)', t, re.S | re.M):
            campos = dict(re.findall(r'^- \*\*([^:*]+):\*\* (.+)$', m.group(3), re.M))
            mc = re.search(r'\*\*Coste estimado:\*\* ([^·\n]+)', m.group(3))
            if mc:
                campos['Coste estimado'] = mc.group(1).strip()
            campos['titulo'] = re.sub(r'\s*—?\s*⭐.*$', '', m.group(2)).strip()
            out[m.group(1)] = campos
    return out


def titulos():
    out = {}
    for line in leer('13-miniaturas-seo', 'titulos-miniaturas-seo.md').splitlines():
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        if len(c) == 5 and re.match(r'(MUS|ADV|DRM)-\d+$', c[0]):
            out[c[0]] = c[1:]
    return out


def personajes():
    t = leer('04-personajes', 'biblia-de-personajes.md')
    out = {}
    for n in ('LUMI', 'NUBA', 'BOMBO', 'PIXEL'):
        m = re.search(r'`(' + n + r', .+?)`', t)
        if m:
            out[n] = m.group(1)
    return out


def orden():
    ids = []
    for r in csv.DictReader(open(os.path.join(ROOT, '18-calendario', 'calendario-editorial.csv'), encoding='utf-8')):
        if r['formato'].startswith('Largo') and r['id'] not in [i for i, _ in ids]:
            ids.append((r['id'], r['fecha']))
    return ids


PILOTO = {'MUS-02': 'piloto-1', 'ADV-01': 'piloto-2', 'DRM-01': 'piloto-3'}


def pasos_piloto(i):
    d = os.path.join(ROOT, '10-guiones-storyboards', 'csv')
    f = [x for x in os.listdir(d) if x.startswith(PILOTO[i]) and x.endswith('.csv')]
    if not f:
        return []
    vistos, out = set(), []
    for r in csv.DictReader(open(os.path.join(d, f[0]), encoding='utf-8')):
        if r['seccion'] not in vistos:
            vistos.add(r['seccion'])
            out.append(f"{r['seccion']}: {r['posiciones_accion']}")
    return out


def pasos(escaleta):
    p = [x.strip(' .') for x in re.split(r'\s*→\s*', escaleta) if x.strip()]
    if len(p) > MAX_FOTOGRAMAS - 2:  # se reserva sitio para portada y cierre
        paso = len(p) / (MAX_FOTOGRAMAS - 2)
        p = [p[int(i * paso)] for i in range(MAX_FOTOGRAMAS - 2)]
    return p


def kit(i, fecha, f, t, pj):
    col = i[:3]
    titulo = f['titulo']
    quienes = [n for n in pj if n.capitalize() in f.get('Personajes', '') or n in f.get('Personajes', '').upper()]
    if 'Los 4' in f.get('Personajes', '') or not quienes:
        quienes = list(pj)
    chispa = 'Chispa' in f.get('Personajes', '')
    bloque = '; '.join(pj[n] for n in quienes)
    esc = f.get('Guion (escaleta)', f.get('Storyboard', titulo))
    escenas = (pasos_piloto(i) if esc.startswith('Ver guion') and i in PILOTO else pasos(esc))
    if len(escenas) > MAX_FOTOGRAMAS - 2:
        paso = len(escenas) / (MAX_FOTOGRAMAS - 2)
        escenas = [escenas[int(k * paso)] for k in range(MAX_FOTOGRAMAS - 2)]
    marcos = ['Portada: los personajes principales, mirando a cámara, fondo del escenario principal'] + escenas + \
             ['Cierre: los personajes se despiden con una sonrisa tranquila']
    cuerpo = []
    for n, m in enumerate(marcos, 1):
        cuerpo.append(f'{n}. **{m}**\n   ```\n   {m}. Characters: {bloque}. {LUZ[col]}. {STYLE}. {NEG}\n   ```')
    nimg = len(marcos)
    tags = list(dict.fromkeys([k.strip() for k in f.get('Palabras clave', '').split(',') if k.strip()] + BASE_TAGS))
    desc = (f"{t[0]} — {f.get('Sinopsis', '')}\n\n🎵 En este vídeo: {f.get('Aprendizaje / valor', '')}\n"
            f"👨‍👩‍👧 Para familias y educadores: {CONSEJO[col]}.\n\n"
            "Lumi y el Valle Luminoso: un mundo de música, magia y aventuras con Lumi, Nuba, Bombo y Pixel.\n"
            "Contenido original creado con dirección creativa humana y herramientas de IA, revisado íntegramente por una persona antes de publicarse.\n\n"
            f"📚 Más: lista de reproducción de la colección\n#cancionesinfantiles #valleluminoso")
    md = f"""# KIT {i} · {titulo}

**Publicación prevista:** {fecha} (lunes) · **Colección:** {col} · **Duración:** {f.get('Duración', '?')} · **Coste estimado de producción (ficha):** {f.get('Coste estimado', '?')}

## 1. Ficha
- **Sinopsis:** {f.get('Sinopsis', '')}
- **Personajes:** {f.get('Personajes', '')}{' (Chispa no tiene prompt maestro en la biblia: hay que definirlo antes)' if chispa else ''}
- **Escenarios:** {f.get('Escenarios', '')}
- **Aprendizaje / valor:** {f.get('Aprendizaje / valor', '')}
- **Música:** {f.get('Música', '')}

## 2. Envase (de `13-miniaturas-seo`)
| | |
|---|---|
| Título A (recomendado) | {t[0]} |
| Título B | {t[1]} |
| Título C | {t[2]} |
| Texto de miniatura (≤3 palabras; se añade en el editor, nunca con IA) | {t[3]} |

## 3. Descripción lista para pegar
```
{desc}
```

## 4. Etiquetas
```
{', '.join(tags)}
```

## 5. Fotogramas clave propuestos ({nimg} imágenes ≈ {nimg * CREDITOS_IMAGEN} créditos de vidIQ)
> Propuesta automática desde la escaleta de la ficha. **Revisar y ajustar antes de generar.** Usar siempre la imagen de referencia de cada personaje (`04-personajes/irm-borradores/`) y fijar el mismo estilo.

{chr(10).join(cuerpo)}

## 6. Flujo para dejarlo listo
1. Generar los fotogramas aprobados (relación 16:9) y guardarlos como `LF_{i.replace('-', '_')}_FOTOGRAMA_SH0NN_v01`.
2. Música: ficha de `09-canciones` (o la narración de `{i}`); guardar la maqueta en `02_musica/`.
3. Montar con `python3 lumi-friends/tools/montar_video.py --imagenes <carpeta> --audio <mp3> --salida <mp4>` (movimiento de cámara suave, sin gasto).
4. Añadir en el editor: texto de miniatura, subtítulos SRT y, si procede, intro y outro de marca.
5. **Revisión humana completa con sonido** y firma de la checklist A–E (`19-politicas-licencias`).
6. Subir **en privado**, comprobar «Creado para niños», lista de reproducción, descripción y etiquetas; programar solo tras la firma.

> Aviso: un vídeo hecho solo con imágenes quietas puede considerarse contenido repetitivo o de baja calidad. Cada vídeo debería incluir movimiento de personaje (animación) en los momentos clave.
"""
    return md, nimg


def main():
    F, T, P = fichas(), titulos(), personajes()
    out = os.path.join(ROOT, 'produccion', 'kits')
    os.makedirs(out, exist_ok=True)
    filas, total = [], 0
    for i, fecha in orden():
        if i not in F or i not in T:
            print('Falta ficha o títulos para', i)
            continue
        md, n = kit(i, fecha, F[i], T[i], P)
        open(os.path.join(out, f'KIT_{i}.md'), 'w', encoding='utf-8').write(md)
        filas.append(f"| {fecha} | {i} | {F[i]['titulo']} | {n} | {n * CREDITOS_IMAGEN} |")
        total += n
    idx = ("# Kits de producción\n\nUno por vídeo largo del calendario. Se regeneran con `python3 lumi-friends/tools/build_kits.py`.\n\n"
           "| Fecha | ID | Título | Imágenes | Créditos (22/imagen) |\n|---|---|---|---|---|\n" + "\n".join(filas) +
           f"\n| | | **Total** | **{total}** | **{total * CREDITOS_IMAGEN}** |\n\n"
           "Los créditos son solo de imágenes (no incluyen música ni animación) y el precio por imagen debe verificarse.\n")
    open(os.path.join(out, 'INDEX.md'), 'w', encoding='utf-8').write(idx)
    print(idx)


if __name__ == '__main__':
    main()
