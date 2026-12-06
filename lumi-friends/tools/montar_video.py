#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Monta un vídeo 16:9 con imágenes fijas y una pista de audio, con movimiento de cámara suave (zoom lento).

Uso:
  python3 lumi-friends/tools/montar_video.py --imagenes CARPETA --audio cancion.mp3 --salida video.mp4 [--segundos 60]

- Usa las imágenes de la carpeta (jpg/jpeg/png) por orden alfabético y reparte la duración a partes iguales.
- Fondo desenfocado a los lados para llenar la pantalla; fundido de entrada y de salida.
- Necesita ffmpeg. No llama a ninguna API ni gasta créditos.
- Es una herramienta de PRUEBA y de montaje base: un vídeo hecho solo con imágenes quietas no debería publicarse tal cual.
"""
import argparse, glob, os, subprocess, sys


def duracion(audio):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'default=nw=1:nk=1', audio],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--imagenes', required=True)
    ap.add_argument('--audio', required=True)
    ap.add_argument('--salida', required=True)
    ap.add_argument('--segundos', type=float, default=0, help='Duración total; por defecto, la del audio')
    ap.add_argument('--fps', type=int, default=30)
    a = ap.parse_args()
    imgs = sorted(sum((glob.glob(os.path.join(a.imagenes, e)) for e in ('*.jpg', '*.jpeg', '*.png')), []))
    if not imgs:
        sys.exit('No hay imágenes en ' + a.imagenes)
    total = a.segundos or duracion(a.audio)
    seg = total / len(imgs)
    fps = a.fps
    entradas, filtros = [], []
    for k, im in enumerate(imgs):
        entradas += ['-loop', '1', '-t', f'{seg:.3f}', '-i', im]
        z = (f"zoompan=z='1+0.0006*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1080:fps={fps}" if k % 2 == 0
             else f"zoompan=z='1.18-0.0006*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1080:fps={fps}")
        filtros.append(f"[{k}:v]split[a{k}][b{k}];[b{k}]scale=1920:1920,crop=1920:1080,boxblur=30:5,format=yuv420p[bg{k}];"
                       f"[a{k}]{z},format=yuv420p[fg{k}];[bg{k}][fg{k}]overlay=(W-w)/2:0[v{k}]")
    filtros.append(''.join(f'[v{k}]' for k in range(len(imgs))) +
                   f"concat=n={len(imgs)}:v=1:a=0,fade=t=in:st=0:d=1,fade=t=out:st={max(total - 1, 0):.2f}:d=1[v]")
    cmd = ['ffmpeg', '-y', '-v', 'error'] + entradas + ['-i', a.audio, '-filter_complex', ';'.join(filtros), '-map', '[v]',
           '-map', f'{len(imgs)}:a', '-t', f'{total:.2f}', '-af', f'afade=t=out:st={max(total - 2, 0):.2f}:d=2',
           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23', '-pix_fmt', 'yuv420p', '-r', str(fps),
           '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', a.salida]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr[-800:])
    print(f'Listo: {a.salida} ({total:.0f} s, {len(imgs)} imágenes)')


if __name__ == '__main__':
    main()
