# -*- coding: utf-8 -*-
"""Empaqueta los datos del proyecto en 17-dashboard/data/seed.js (window.LUMI_SEED) para que el dashboard funcione sin servidor.
Ejecutar después de build_docs.py y build_pilots.py.
"""
import csv, glob, json, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
P = lambda *a: os.path.join(ROOT, *a)
seed = json.load(open(P('17-dashboard', 'data', 'seed.json'), encoding='utf-8'))

seed['characters'] = [
 dict(id='lumi', nombre='Lumi', especie='Zorro', rol='Protagonista: descubre y motiva', personalidad='Curioso, aventurero, creativo, amable, valiente', debilidad='Impaciente',
      colores=['#FF8A3D', '#FFF1D9', '#22B8B0', '#E8692A'], accesorio='Pañuelo turquesa', frase='«¡Vamos a descubrirlo!»', escala='1,00',
      prompt="LUMI, a small cute baby fox character, chibi proportions (head 50% of height), bright orange fur (#FF8A3D), cream muzzle, chest and tail tip, very large pointed ears with rounded tips and pale cream inner ears, three-point fur tuft on forehead, big oval dark navy eyes with two white highlights, small dark nose, soft rosy cheeks, mitten-like paws without visible fingers, a turquoise cotton neckerchief (#22B8B0) knotted on its left side, big fluffy teardrop tail, premium plush-like short fur, soft rounded shapes, warm friendly expression, high-end 3D animated feature film style, original character design"),
 dict(id='nuba', nombre='Nuba', especie='Coneja', rol='Encuentra pistas y soluciones', personalidad='Inteligente, observadora, imaginativa, paciente', debilidad='Tímida',
      colores=['#FFFFFF', '#B9A3E3', '#8E74C9', '#F48FB1'], accesorio='Mochila lavanda y pinza de estrella', frase='«Mirad… ¡una pista!»', escala='0,98 (1,30 con orejas)',
      prompt="NUBA, a small cute white bunny character, chibi proportions, soft white fur with cool lavender shading, very long upright ears with lavender inner ears (left ear slightly tilted outward), round face, big oval deep purple eyes with two white highlights, tiny pink nose, rosy cheeks, mitten-like paws, a lavender star hair clip near the top of her head, thin lavender scarf collar, a lavender canvas backpack with lighter lavender straps, fluffy cotton tail, calm curious expression, high-end 3D animated feature film style, original character design"),
 dict(id='bombo', nombre='Bombo', especie='Panda', rol='Humor visual y ternura', personalidad='Divertido, cariñoso, espontáneo, algo torpe', debilidad='Se distrae con la comida',
      colores=['#FFFFFF', '#33304D', '#FFD23F', '#E8692A'], accesorio='Peto amarillo', frase='«¡Uy! … ¡Pero no pasa nada!»', escala='0,96 (el más ancho)',
      prompt="BOMBO, a small round cute baby panda character, chibi proportions, the roundest and widest of the group, fluffy white fur with soft charcoal-purple (#33304D) ears, teardrop eye patches tilted outward, arms and feet, big friendly eyes inside the patches with white highlights, small dark nose, rosy cheeks, mitten-like paws, wearing bright yellow (#FFD23F) dungarees with a darker yellow front pocket and two small orange buttons, joyful goofy expression, high-end 3D animated feature film style, original character design"),
 dict(id='pixel', nombre='Pixel', especie='Robot', rol='Explica fenómenos y resuelve misterios', personalidad='Ingenioso, curioso, amable, resolutivo', debilidad='Todo al pie de la letra',
      colores=['#22B8B0', '#0F2840', '#7FF5E8', '#FFC94D'], accesorio='Antena dorada y corazón en el pecho', frase='«¡Bip-bop! ¡Dato curioso!»', escala='0,92 (1,08 con antena)',
      prompt="PIXEL, a small friendly robot character, chibi proportions, glossy-matte turquoise (#22B8B0) toy-like plastic body shaped like a rounded capsule, wide rounded TV-like head with a dark navy screen face showing simple glowing cyan eyes and smile, small side ear-bolts, a thin antenna with a softly glowing golden ball, light turquoise round hands, a light panel on its chest with a small golden heart, short stubby legs, cheerful curious expression, high-end 3D animated feature film style, original character design, no text"),
]
seed['locations'] = [dict(n=i + 1, nombre=n, luz=l, uso=u) for i, (n, l, u) in enumerate([
 ('Pueblo de Lumi', 'Mañana dorada', 'Inicio y regreso'), ('Bosque Musical', 'Rayos de sol entre hojas', 'Naturaleza y animales'),
 ('Montaña de las Estrellas', 'Atardecer violeta / noche', 'Misterios del cielo'), ('Biblioteca Mágica', 'Lámparas cálidas', 'Conocimiento y portales'),
 ('Taller de Pixel', 'Turquesa suave', 'Inventos'), ('Casa de Bombo', 'Interior cálido', 'Rutinas y humor'), ('Jardín de las Emociones', 'Pastel cambiante', 'Emociones'),
 ('Tren de los Colores', 'Variable', 'Transiciones, números y colores'), ('Valle de los Dinosaurios', 'Mediodía soleado', 'Baile y animales'),
 ('Isla de los Animales', 'Sol tropical', 'Animales y diversidad'), ('Océano Brillante', 'Rayos bajo el agua / bioluminiscencia', 'Mar y cuidado'),
 ('Ciudad de los Robots', 'Atardecer neón suave', 'Tecnología, formas'), ('Planeta de los Sueños', 'Azul noche', 'LUMI DREAMS'), ('Reino de las Nubes', 'Cielo pastel', 'Clima y estaciones')])]
seed['pilots'] = []
for f in sorted(glob.glob(P('10-guiones-storyboards', 'csv', '*-planos.json'))):
    d = json.load(open(f, encoding='utf-8')); base = os.path.basename(f).replace('-planos.json', '')
    d['guion'] = f'../10-guiones-storyboards/{base}.md'; d['prompts'] = f'../11-prompts/{base}-prompts.md'
    d['storyboards'] = sorted(os.path.relpath(x, P('17-dashboard')) for x in glob.glob(P('10-guiones-storyboards', 'storyboards', base + '-p*.png')))
    d['planos'] = [{k: r[k] for k in ('plano_n', 'tc_in', 'dur_s', 'plano', 'camara', 'posiciones_accion', 'audio', 'prompt_img_ini', 'prompt_img_fin', 'prompt_anim')} for r in d['planos']]
    seed['pilots'].append(d)
seed['calendar'] = list(csv.DictReader(open(P('18-calendario', 'calendario-editorial.csv'), encoding='utf-8')))
seed['expenses'] = []; seed['licenses'] = []
seed['settings'] = dict(rpm_sim=0.5, ypp_subs=1000, ypp_hours=4000, budget_month=50)
js = 'window.LUMI_SEED = ' + json.dumps(seed, ensure_ascii=False) + ';\n'
open(P('17-dashboard', 'data', 'seed.js'), 'w', encoding='utf-8').write(js)
print('seed.js', round(len(js) / 1024), 'KB')
