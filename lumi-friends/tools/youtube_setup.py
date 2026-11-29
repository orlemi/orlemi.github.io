#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Configura el canal «Lumi y el Valle Luminoso» con la API oficial de YouTube (Data API v3).

Autenticación (una de las dos):
  a) Secreto de red del entorno de Claude Code para www.googleapis.com (el proxy añade «Authorization: Bearer …»), o
  b) variable de entorno YT_TOKEN con un access token OAuth (scope https://www.googleapis.com/auth/youtube),
     p. ej. obtenido en https://developers.google.com/oauthplayground (caduca en 1 hora).

Uso:
  python3 lumi-friends/tools/youtube_setup.py --dry-run   # muestra lo que haría, sin llamar a la API
  python3 lumi-friends/tools/youtube_setup.py             # comprueba el canal y pide confirmación antes de escribir
  python3 lumi-friends/tools/youtube_setup.py --yes       # sin confirmación interactiva

Qué hace: descripción ES + traducción EN, palabras clave, idioma y país, «creado para niños», banner, marca de agua
y 6 listas de reproducción (sin duplicar las que ya existan). NO publica vídeos.
Qué NO permite la API (hazlo a mano en YouTube Studio, 2 min): foto de perfil e identificador (@handle).
"""
import argparse, json, os, sys
import requests

API = 'https://www.googleapis.com/youtube/v3'
UP = 'https://www.googleapis.com/upload/youtube/v3'
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
BANNER = os.path.join(ROOT, '03-identidad-visual', 'png', 'youtube-banner-2560x1440.png')
WATERMARK = os.path.join(ROOT, '03-identidad-visual', 'png', 'isotipo.png')

TITLE = 'Lumi y el Valle Luminoso'
DESC_ES = """¡Bienvenidos al Valle Luminoso! 🦊✨
Un mundo de música, magia y aventuras para niños de 3 a 6 años.
Lumi y sus amigos Nuba, Bombo y Pixel cantan canciones originales, viven aventuras llenas de amistad y cuentan cuentos tranquilos para la hora de dormir.

🎵 LUMI MUSIC – canciones originales para cantar y bailar
🌟 LUMI ADVENTURES – aventuras animadas sobre amistad, curiosidad y cooperación
🌙 LUMI DREAMS – cuentos relajantes para antes de dormir

Para familias y educadores: contenido original, con ritmo tranquilo y sin sobreestimulación, creado con dirección creativa humana y herramientas de IA, y revisado íntegramente por una persona antes de publicarse."""
TITLE_EN = 'Lumi & Glow Valley'
DESC_EN = """Welcome to Glow Valley! 🦊✨
A world of music, magic and adventures for children aged 3–6.
Lumi and friends Nuba, Bombo and Pixel sing original songs, share adventures about friendship and tell calm bedtime stories.

🎵 LUMI MUSIC – original songs to sing and dance
🌟 LUMI ADVENTURES – animated adventures about friendship, curiosity and teamwork
🌙 LUMI DREAMS – soothing bedtime stories

For parents and teachers: original, gently paced content made with human creative direction and AI tools, fully reviewed by a person before publishing."""
KEYWORDS = ['canciones infantiles', 'canciones para niños', 'cuentos para dormir', 'cuentos infantiles', 'dibujos animados para niños',
            'canciones originales', 'música infantil', 'preescolar', 'educación emocional', 'valle luminoso', 'lumi', 'kids songs', 'bedtime stories']
PLAYLISTS = [
    ('🎵 LUMI MUSIC – Canciones Infantiles Originales', 'Canciones originales para cantar, bailar y aprender con Lumi y sus amigos.'),
    ('🌟 LUMI ADVENTURES – Cuentos Animados', 'Aventuras sobre amistad, curiosidad y cooperación en el Valle Luminoso.'),
    ('🌙 LUMI DREAMS – Cuentos para Dormir', 'Historias tranquilas y música suave para la hora de dormir.'),
    ('🦕 Dinosaurios con Lumi', 'Canciones y aventuras con los dinosaurios bebé del valle.'),
    ('🪥 Rutinas del día', 'Canciones para lavarse los dientes, la mañana y la noche.'),
    ('💛 Emociones', 'Canciones e historias para reconocer y expresar emociones.'),
]


def kw_string(words):
    # YouTube guarda las palabras clave como texto separado por espacios; las de varias palabras van entre comillas.
    return ' '.join(f'"{w}"' if ' ' in w else w for w in words)


class YT:
    def __init__(self, dry):
        self.dry = dry
        self.s = requests.Session()
        tok = os.environ.get('YT_TOKEN')
        if tok:
            self.s.headers['Authorization'] = f'Bearer {tok}'

    def call(self, method, url, write=True, **kw):
        if self.dry and write:
            body = kw.get('json')
            print(f'  [simulado] {method} {url.split("?")[0]}' + (f'  {json.dumps(body, ensure_ascii=False)[:160]}…' if body else ''))
            return {}
        r = self.s.request(method, url, timeout=120, **kw)
        if r.status_code >= 400:
            msg = r.text[:600]
            if r.status_code in (401, 403):
                msg += ('\n→ Sin autorización: el token falta, ha caducado (1 h) o no tiene el permiso '
                        'https://www.googleapis.com/auth/youtube. Genera uno nuevo y vuelve a guardarlo.')
            raise SystemExit(f'ERROR {r.status_code} en {method} {url.split("?")[0]}:\n{msg}')
        return r.json() if r.content else {}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dry-run', action='store_true'); ap.add_argument('--yes', action='store_true')
    ap.add_argument('--country', default='ES')
    a = ap.parse_args()
    yt = YT(a.dry_run)

    print('1) Leyendo el canal de la cuenta autorizada…')
    if a.dry_run:
        ch = {'id': 'UC_SIMULADO', 'snippet': {'title': TITLE}, 'brandingSettings': {'channel': {}}, 'status': {}}
    else:
        items = yt.call('GET', f'{API}/channels?part=id,snippet,brandingSettings,status&mine=true', write=False).get('items', [])
        if not items: raise SystemExit('La cuenta autorizada no tiene canal. Inicia sesión con la cuenta del canal al generar el token.')
        ch = items[0]
    cid = ch['id']
    print(f'   Canal: «{ch["snippet"]["title"]}» ({cid})')
    if ch['snippet']['title'] != TITLE:
        print(f'   Aviso: el nombre actual no es «{TITLE}». El script lo cambiará.')
    if not (a.yes or a.dry_run) and input('¿Aplicar la configuración a ESTE canal? (s/N) ').strip().lower() != 's':
        raise SystemExit('Cancelado.')

    print('2) Nombre, descripción, palabras clave, idioma y país…')
    b = ch.get('brandingSettings', {})
    b.setdefault('channel', {}).update({'title': TITLE, 'description': DESC_ES, 'keywords': kw_string(KEYWORDS),
                                        'defaultLanguage': 'es', 'country': a.country})
    yt.call('PUT', f'{API}/channels?part=brandingSettings', json={'id': cid, 'brandingSettings': b})

    print('3) Traducción al inglés…')
    yt.call('PUT', f'{API}/channels?part=localizations', json={'id': cid, 'localizations': {'en': {'title': TITLE_EN, 'description': DESC_EN}}})

    print('4) Audiencia: contenido creado para niños…')
    yt.call('PUT', f'{API}/channels?part=status', json={'id': cid, 'status': {'selfDeclaredMadeForKids': True}})

    print('5) Banner…')
    with open(BANNER, 'rb') as f:
        res = yt.call('POST', f'{UP}/channelBanners/insert?uploadType=media', data=f.read(), headers={'Content-Type': 'image/png'})
    if not a.dry_run:
        b['image'] = {'bannerExternalUrl': res['url']}
        yt.call('PUT', f'{API}/channels?part=brandingSettings', json={'id': cid, 'brandingSettings': b})

    print('6) Marca de agua (esquina inferior derecha, todo el vídeo)…')
    meta = {'timing': {'type': 'offsetFromStart', 'offsetMs': 0, 'durationMs': 0},
            'position': {'type': 'corner', 'cornerPosition': 'bottomRight'}, 'targetChannelId': cid}
    boundary = 'lumi_boundary_7f3a'
    with open(WATERMARK, 'rb') as f:
        img = f.read()
    body = (f'--{boundary}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n{json.dumps(meta)}\r\n'
            f'--{boundary}\r\nContent-Type: image/png\r\n\r\n').encode() + img + f'\r\n--{boundary}--\r\n'.encode()
    yt.call('POST', f'{UP}/watermarks/set?channelId={cid}&uploadType=multipart', data=body,
            headers={'Content-Type': f'multipart/related; boundary={boundary}'})

    print('7) Listas de reproducción…')
    existing = set()
    if not a.dry_run:
        tok = ''
        while True:
            r = yt.call('GET', f'{API}/playlists?part=snippet&mine=true&maxResults=50' + (f'&pageToken={tok}' if tok else ''), write=False)
            existing |= {p['snippet']['title'] for p in r.get('items', [])}
            tok = r.get('nextPageToken')
            if not tok: break
    for t, d in PLAYLISTS:
        if t in existing:
            print(f'   ya existe: {t}'); continue
        yt.call('POST', f'{API}/playlists?part=snippet,status',
                json={'snippet': {'title': t, 'description': d, 'defaultLanguage': 'es'}, 'status': {'privacyStatus': 'public'}})
        print(f'   creada: {t}')

    print('\nHecho.' + (' (simulación: no se ha cambiado nada)' if a.dry_run else ''))
    print('Pendiente a mano en YouTube Studio → Personalización (2 min): foto de perfil '
          '(03-identidad-visual/png/youtube-foto-perfil-800.png) e identificador (@LumiValleLuminoso o alternativas).')
    print('Valores de subida predeterminados (visibilidad «Privado», categoría Educación): la API no los expone; '
          'configúralos en Studio → Configuración → Valores de subida predeterminados.')


if __name__ == '__main__':
    main()
