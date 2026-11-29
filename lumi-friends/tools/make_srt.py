# -*- coding: utf-8 -*-
"""Genera subtítulos SRT de un piloto a partir de su lista de planos (texto entre «…» de la columna audio).
Uso: python3 lumi-friends/tools/make_srt.py 1 [carpeta_salida]
Los planos marcados solo como «Estribillo» reciben el texto del estribillo. Revisa siempre el SRT contra el audio final.
"""
import json, os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
CHORUS = ["¡Dino, dino, baila, baila!", "Mueve la cola, mueve los pies,", "¡dino, dino, baila, baila!", "¡El baile de los dinosaurios es!"]

def tc(s):
    ms = int(round(s * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); sec, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{sec:02d},{ms:03d}"

def wrap(t, n=38):
    if len(t) <= n: return t
    mid = len(t) // 2  # corte equilibrado en el espacio más cercano al centro
    spaces = [i for i, c in enumerate(t) if c == ' ']
    cut = min(spaces, key=lambda i: abs(i - mid)) if spaces else n
    return t[:cut].strip() + '\n' + t[cut:].strip()

def build(n, outdir=None):
    f = [x for x in os.listdir(os.path.join(ROOT, '10-guiones-storyboards', 'csv')) if x.startswith(f'piloto-{n}-') and x.endswith('.json')][0]
    d = json.load(open(os.path.join(ROOT, '10-guiones-storyboards', 'csv', f), encoding='utf-8'))
    subs, t, chorus_i = [], 0.0, 0
    for p in d['planos']:
        dur = p['dur_s']; audio = p['audio']
        parts = [re.sub(r'\s+', ' ', x).strip() for x in re.findall(r'«([^»]+)»', audio)]
        if not parts and audio.startswith('Estribillo') and n == 1:
            parts = CHORUS[chorus_i % 4: chorus_i % 4 + 2]; chorus_i += 2
        if parts:
            step = dur / len(parts)
            for i, txt in enumerate(parts):
                subs.append((t + i * step + 0.1, t + (i + 1) * step - 0.1, wrap(txt)))
        t += dur
    out = outdir or os.path.join(ROOT, '10-guiones-storyboards')
    path = os.path.join(out, f"{d['codigo']}_SUBTITULOS_es.srt")
    with open(path, 'w', encoding='utf-8') as fh:
        for i, (a, b, txt) in enumerate(subs, 1):
            fh.write(f"{i}\n{tc(a)} --> {tc(b)}\n{txt}\n\n")
    print(f"{path}: {len(subs)} subtítulos, {tc(t)}")

if __name__ == '__main__':
    build(int(sys.argv[1]), sys.argv[2] if len(sys.argv) > 2 else None)
