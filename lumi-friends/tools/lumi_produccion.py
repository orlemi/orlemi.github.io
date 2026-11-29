#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""LUMI & FRIENDS — utilidad de producción (tareas administrativas y repetitivas).
NO automatiza la revisión de contenido: la checklist final la firma siempre una persona.

Comandos:
  nuevo     ID "Título" COLECCION      Crea la estructura de carpetas, metadatos y registros de un episodio
  coste     ID HERRAMIENTA CREDITOS EUR HORAS "nota" [--regen N]   Añade una línea al registro de costes
  estado    ID ESTADO                  Cambia el estado (Idea, Guion, Música, Storyboard, Fotogramas, Animación, Voces, Edición, Revisión, Exportado, Publicado)
  nombre    ID TIPO PLANO VERSION EXT  Devuelve el nombre normalizado de un archivo
  metadatos ID                         Genera título, descripción y etiquetas a partir del catálogo
  informe                              Informe de costes, horas y estado de todas las producciones (Markdown + CSV para el dashboard)
Ejemplo:
  python3 lumi-friends/tools/lumi_produccion.py nuevo MUS-02 "El baile de los dinosaurios" MUSIC
"""
import csv, datetime as dt, json, os, re, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
PROD = os.path.join(ROOT, 'produccion')
SUB = ['01_guion', '02_musica', '03_storyboard', '04_fotogramas', '05_animacion', '06_voces', '07_edicion', '08_export', '09_metadatos', '10_licencias']
ESTADOS = ['Idea', 'Guion', 'Música', 'Storyboard', 'Fotogramas', 'Animación', 'Voces', 'Edición', 'Revisión', 'Exportado', 'Publicado']
COL = {'MUSIC': 'MUS', 'ADVENTURES': 'ADV', 'DREAMS': 'DRM'}

def slug(t): return re.sub(r'[^a-z0-9]+', '-', t.lower().translate(str.maketrans('áéíóúñü', 'aeiounu'))).strip('-')
def find(eid):
    if os.path.isdir(PROD):
        for d in os.listdir(PROD):
            if d.startswith(eid + '_'): return os.path.join(PROD, d)
    sys.exit(f'No existe la producción {eid}. Créala con: nuevo {eid} "Título" COLECCION')
def meta_path(d): return os.path.join(d, 'metadata.json')
def load(d): return json.load(open(meta_path(d), encoding='utf-8'))
def save(d, m): json.dump(m, open(meta_path(d), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

def nuevo(eid, titulo, col):
    col = col.upper(); assert col in COL, 'Colección: MUSIC, ADVENTURES o DREAMS'
    d = os.path.join(PROD, f'{eid}_{slug(titulo)}')
    if os.path.exists(d): sys.exit('Ya existe: ' + d)
    for s in SUB: os.makedirs(os.path.join(d, s))
    m = dict(id=eid, titulo=titulo, coleccion=col, estado='Idea', creado=dt.date.today().isoformat(), historial=[['Idea', dt.date.today().isoformat()]],
             revision_humana=dict(revisado_por='', fecha='', decision=''))
    save(d, m)
    with open(os.path.join(d, 'costes.csv'), 'w', newline='', encoding='utf-8') as f:
        csv.writer(f).writerow(['fecha', 'id', 'herramienta', 'creditos', 'eur', 'horas', 'regeneraciones', 'nota'])
    shutil.copy(os.path.join(ROOT, '19-politicas-licencias', 'checklist-publicacion.md'), os.path.join(d, '10_licencias', 'CHECKLIST-A-FIRMAR.md'))
    with open(os.path.join(d, '10_licencias', 'licencias.csv'), 'w', newline='', encoding='utf-8') as f:
        csv.writer(f).writerow(['herramienta', 'plan', 'fecha_generacion', 'captura_suscripcion', 'terminos_pdf', 'derechos_comerciales', 'propiedad', 'notas'])
    open(os.path.join(d, 'README.md'), 'w', encoding='utf-8').write(
        f"# {eid} · {titulo} ({col})\n\nNomenclatura: `{nombre(eid, col, 'TIPO', 1, 1, 'ext', ret=True)}`\n\n"
        "Flujo: Idea → Guion → Música → Storyboard → Fotogramas → Animación → Voces → Edición → **Revisión humana** → Exportado → Publicado\n")
    print('Creado', os.path.relpath(d, os.getcwd()))

def coste(eid, herramienta, creditos, eur, horas, nota, regen=0):
    d = find(eid)
    with open(os.path.join(d, 'costes.csv'), 'a', newline='', encoding='utf-8') as f:
        csv.writer(f).writerow([dt.date.today().isoformat(), eid, herramienta, creditos, eur, horas, regen, nota])
    print('Coste registrado')

def estado(eid, est):
    assert est in ESTADOS, f'Estados válidos: {ESTADOS}'
    d = find(eid); m = load(d)
    if est in ('Exportado', 'Publicado') and not m['revision_humana'].get('revisado_por'):
        sys.exit('BLOQUEADO: falta la revisión humana firmada. Edita metadata.json → revision_humana (revisado_por, fecha, decision="Publicar").')
    m['estado'] = est; m['historial'].append([est, dt.date.today().isoformat()]); save(d, m); print(eid, '→', est)

def nombre(eid, col_or_tipo, tipo, plano, version, ext, ret=False):
    n = f"LF_{eid.replace('-', '_')}_{tipo.upper()}_SH{int(plano):03d}_v{int(version):02d}.{ext.lower()}"
    if ret: return n
    print(n)

def metadatos(eid):
    d = find(eid); m = load(d)
    seed = json.load(open(os.path.join(ROOT, '17-dashboard', 'data', 'seed.json'), encoding='utf-8'))
    ep = next((e for e in seed['episodes'] if e['id'] == eid), None)
    if not ep: sys.exit('ID no encontrado en el catálogo (17-dashboard/data/seed.json)')
    kws = [k.strip() for k in ep['kw'].split(',')]
    lista = {'MUSIC': 'LUMI MUSIC', 'ADVENTURES': 'LUMI ADVENTURES', 'DREAMS': 'LUMI DREAMS'}[ep['coleccion']]
    sufijo = {'MUSIC': 'Canciones Infantiles', 'ADVENTURES': 'Cuentos Animados para Niños', 'DREAMS': 'Cuento para Dormir'}[ep['coleccion']]
    out = dict(titulo=(ep.get('titulo_yt') or f"{ep['titulo']} – {sufijo}")[:100], miniatura_texto=ep.get('miniatura_txt', ''),
               descripcion=f"{ep['sinopsis']}\n\nLumi y el Valle Luminoso: un mundo de música, magia y aventuras con Lumi, Nuba, Bombo y Pixel.\n"
                           f"Contenido original creado con dirección creativa humana y herramientas de IA, revisado íntegramente por una persona antes de publicarse.\n\n"
                           f"📚 Más en la lista {lista}\n#{slug(kws[0]).replace('-', '')} #valleluminoso",
               etiquetas=kws + ['valle luminoso', 'canciones infantiles', 'dibujos animados para niños'],
               audiencia='Creado para niños', idioma='es', lista=lista)
    p = os.path.join(d, '09_metadatos', 'youtube.json'); json.dump(out, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False, indent=1))

def informe():
    rows, resumen = [], []
    if os.path.isdir(PROD):
        for dname in sorted(os.listdir(PROD)):
            d = os.path.join(PROD, dname)
            if not os.path.isfile(meta_path(d)): continue
            m = load(d); eur = hrs = cred = regen = 0.0
            for r in csv.DictReader(open(os.path.join(d, 'costes.csv'), encoding='utf-8')):
                rows.append(r); eur += float(r['eur'] or 0); hrs += float(r['horas'] or 0); cred += float(r['creditos'] or 0); regen += float(r['regeneraciones'] or 0)
            resumen.append([m['id'], m['titulo'], m['coleccion'], m['estado'], round(cred), round(eur, 2), round(hrs, 1), int(regen), m['revision_humana'].get('revisado_por') or '—'])
    os.makedirs(os.path.join(ROOT, 'produccion'), exist_ok=True)
    with open(os.path.join(PROD, 'informe-produccion.md'), 'w', encoding='utf-8') as f:
        f.write(f"# Informe de producción — {dt.date.today().isoformat()}\n\n| ID | Título | Colección | Estado | Créditos | Coste € | Horas | Regen. | Revisado por |\n|---|---|---|---|---|---|---|---|---|\n")
        for r in resumen: f.write('| ' + ' | '.join(map(str, r)) + ' |\n')
        f.write(f"\n**Total:** {sum(r[5] for r in resumen):.2f} € · {sum(r[6] for r in resumen):.1f} h · {len(resumen)} producciones\n")
    with open(os.path.join(PROD, 'costes-todos.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['id', 'titulo', 'coleccion', 'estado', 'creditos', 'eur', 'horas', 'regeneraciones', 'revisado_por']); w.writerows(resumen)
    print(open(os.path.join(PROD, 'informe-produccion.md'), encoding='utf-8').read())

if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit()
    cmd, args = a[0], a[1:]
    regen = 0
    if '--regen' in args: i = args.index('--regen'); regen = int(args[i + 1]); args = args[:i] + args[i + 2:]
    {'nuevo': lambda: nuevo(*args), 'coste': lambda: coste(*args, regen=regen), 'estado': lambda: estado(*args),
     'nombre': lambda: nombre(args[0], None, *args[1:]), 'metadatos': lambda: metadatos(*args), 'informe': informe}.get(cmd, lambda: print(__doc__))()
