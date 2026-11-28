# -*- coding: utf-8 -*-
"""Modelo financiero editable (XLSX con fórmulas vivas).
Uso: python3 lumi-friends/tools/build_finance.py
Todas las celdas amarillas son supuestos editables. NINGÚN valor es un dato real garantizado.
"""
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import LineChart, Reference
from openpyxl.utils import get_column_letter as L

OUT = os.path.join(os.path.dirname(__file__), '..', '16-modelo-financiero', 'modelo-financiero-lumi.xlsx')
wb = Workbook()
INP = PatternFill('solid', fgColor='FFF3C4'); HEAD = PatternFill('solid', fgColor='FF8A3D'); SUB = PatternFill('solid', fgColor='E8F7F6')
B = Font(bold=True); W = Font(bold=True, color='FFFFFF'); thin = Side(style='thin', color='DDDDDD')
EUR = '#,##0.00 €'; EUR0 = '#,##0 €'; NUM = '#,##0'; PCT = '0%'

def hdr(ws, row, vals, fill=HEAD, font=W):
    for i, v in enumerate(vals, 1):
        c = ws.cell(row, i, v); c.fill = fill; c.font = font; c.alignment = Alignment(wrap_text=True, vertical='center')

def widths(ws, ws_w):
    for i, w in enumerate(ws_w, 1): ws.column_dimensions[L(i)].width = w

# ---------------- Supuestos ----------------
s = wb.active; s.title = 'Supuestos'
s['A1'] = 'LUMI & FRIENDS — Supuestos (celdas amarillas editables). Verifica precios en las webs oficiales antes de usar.'; s['A1'].font = Font(bold=True, size=13)
rows = [
 ('Tipo de cambio USD→EUR', 0.92, 'verificar el día del pago'),
 ('Herramienta de imagen (USD/mes)', 10, 'p. ej. Midjourney Basic (~10 $)'),
 ('Herramienta de vídeo (USD/mes)', 10, 'p. ej. Kling Standard (~10 $, 660 créditos)'),
 ('Herramienta de música (USD/mes)', 10, 'p. ej. Suno Pro (~8–10 $)'),
 ('Voz (USD/mes)', 6, 'p. ej. ElevenLabs Starter (~6 $)'),
 ('Edición (EUR/mes)', 0, 'DaVinci Resolve gratuito'),
 ('Distribuidor musical (EUR/año)', 25, 'verificar tarifa del distribuidor elegido'),
 ('Otros: almacenamiento, dominio (EUR/mes)', 3, ''),
 ('Coste de vídeo IA por segundo generado (EUR)', 0.10, 'valor de los créditos y precio de recargas: entre Kling (~0,06–0,10) y Runway (~0,14 por s en plan)'),
 ('Segundos de vídeo IA incluidos en la suscripción al mes', 120, 'estimación para un plan básico; verificar en tu plan'),
 ('Imágenes incluidas en la suscripción al mes', 200, 'estimación; verificar'),
 ('Minutos de voz incluidos al mes', 30, 'ElevenLabs Starter ≈ 30.000 créditos (≈1 crédito/carácter)'),
 ('Factor de regeneración (generado / usado)', 2.2, 'medir en el piloto 1 y actualizar'),
 ('Coste por imagen generada (EUR)', 0.03, 'estimación prorrateada de la suscripción'),
 ('Imágenes generadas por plano (iteraciones)', 6, ''),
 ('Coste de voz por minuto narrado (EUR)', 0.15, 'estimación con plan de pago'),
 ('Valor de tu hora (EUR) — coste de oportunidad', 10, 'no es un gasto, sirve para medir rentabilidad'),
 ('Vídeos largos publicados al mes', 3, 'frecuencia sostenible para una persona'),
 ('Mezcla: % Music', 0.5, ''), ('Mezcla: % Adventures', 0.2, ''), ('Mezcla: % Dreams', 0.3, ''),
 ('Tipo impositivo orientativo sobre beneficio', 0.20, 'ORIENTATIVO: consulta con una gestoría (IRPF/IVA)'),
 ('Cuota de autónomo u otros fijos fiscales (EUR/mes)', 0, 'INTRODUCE TU CIFRA REAL: depende de tu situación'),
]
hdr(s, 2, ['Supuesto', 'Valor', 'Nota / fuente'])
R = {}
for i, (lab, val, note) in enumerate(rows, 3):
    s.cell(i, 1, lab); c = s.cell(i, 2, val); c.fill = INP; s.cell(i, 3, note)
    R[lab] = f"Supuestos!$B${i}"
widths(s, [52, 14, 70])
s.cell(len(rows) + 4, 1, 'Coste fijo mensual (EUR)').font = B
fix = s.cell(len(rows) + 4, 2, f"=({R['Herramienta de imagen (USD/mes)']}+{R['Herramienta de vídeo (USD/mes)']}+{R['Herramienta de música (USD/mes)']}+{R['Voz (USD/mes)']})*{R['Tipo de cambio USD→EUR']}+{R['Edición (EUR/mes)']}+{R['Distribuidor musical (EUR/año)']}/12+{R['Otros: almacenamiento, dominio (EUR/mes)']}+{R['Cuota de autónomo u otros fijos fiscales (EUR/mes)']}")
fix.number_format = EUR; fix.font = B
FIX = f"Supuestos!$B${len(rows) + 4}"

# ---------------- Coste por pieza ----------------
c = wb.create_sheet('Coste por pieza')
hdr(c, 1, ['Concepto', 'LUMI MUSIC', 'LUMI ADVENTURES', 'LUMI DREAMS', 'Nota'])
lines = [
 ('Duración (min)', [3, 5, 10], NUM, True, ''),
 ('Número de planos', [40, 50, 30], NUM, True, 'según pilotos'),
 ('% de planos animados con IA (resto: imagen fija + parallax en el editor)', [0.3, 0.4, 0.15], PCT, True, 'animación híbrida = control de costes'),
 ('Segundos animados con IA', ['=B2*60*B4', '=C2*60*C4', '=D2*60*D4'], NUM, False, ''),
 ('Segundos generados (con regeneraciones)', [f'=B5*{R["Factor de regeneración (generado / usado)"]}'.replace('B5', x + '5') for x in 'BCD'], NUM, False, ''),
 ('Valor de los créditos de vídeo consumidos (€)', [f'={x}6*{R["Coste de vídeo IA por segundo generado (EUR)"]}' for x in 'BCD'], EUR, False, ''),
 ('Valor de las imágenes consumidas (€)', [f'={x}3*{R["Imágenes generadas por plano (iteraciones)"]}*{R["Coste por imagen generada (EUR)"]}' for x in 'BCD'], EUR, False, ''),
 ('Minutos de voz sintética', [0.3, 2, 9], '0.0', True, 'Music: voces en la canción; Dreams: narración (0 si narras tú)'),
 ('Valor de la voz consumida (€)', [f'={x}9*{R["Coste de voz por minuto narrado (EUR)"]}' for x in 'BCD'], EUR, False, ''),
 ('COSTE VARIABLE POR PIEZA (€)', ['=B7+B8+B10', '=C7+C8+C10', '=D7+D8+D10'], EUR, False, 'valor de créditos consumidos; parte va incluida en las suscripciones'),
 ('Coste variable por minuto (€)', ['=B11/B2', '=C11/C2', '=D11/D2'], EUR, False, ''),
 ('Horas de trabajo por pieza', [12, 20, 12], NUM, True, 'medir en los pilotos'),
 ('Coste de oportunidad de las horas (€)', [f'={x}13*{R["Valor de tu hora (EUR) — coste de oportunidad"]}' for x in 'BCD'], EUR, False, ''),
 ('Coste total con horas (€)', ['=B11+B14', '=C11+C14', '=D11+D14'], EUR, False, ''),
 ('Coste total por minuto con horas (€)', ['=B15/B2', '=C15/C2', '=D15/D2'], EUR, False, ''),
]
for i, (lab, vals, fmt, inp, note) in enumerate(lines, 2):
    c.cell(i, 1, lab).font = B if lab.isupper() or 'COSTE VARIABLE' in lab else Font()
    for j, v in enumerate(vals, 2):
        cell = c.cell(i, j, v); cell.number_format = fmt
        if inp: cell.fill = INP
    c.cell(i, 5, note)
widths(c, [62, 16, 18, 16, 50])
c['A18'] = 'Coste variable medio ponderado por vídeo (€)'; c['A18'].font = B
c['B18'] = f"=B11*{R['Mezcla: % Music']}+C11*{R['Mezcla: % Adventures']}+D11*{R['Mezcla: % Dreams']}"; c['B18'].number_format = EUR
c['A19'] = 'Coste por canción (suscripción de música prorrateada, 4 canciones/mes) (€)'
c['B19'] = f"={R['Herramienta de música (USD/mes)']}*{R['Tipo de cambio USD→EUR']}/4"; c['B19'].number_format = EUR
WAVG = "'Coste por pieza'!$B$18"
mix = lambda r: f"(B{r}*{R['Mezcla: % Music']}+C{r}*{R['Mezcla: % Adventures']}+D{r}*{R['Mezcla: % Dreams']})"
c['A20'] = 'Segundos generados medios por vídeo'; c['B20'] = '=' + mix(6)
c['A21'] = 'Imágenes medias por vídeo'; c['B21'] = f"={mix(3)}*{R['Imágenes generadas por plano (iteraciones)']}"
c['A22'] = 'Minutos de voz medios por vídeo'; c['B22'] = '=' + mix(9)
c['A23'] = 'COSTE DE CAJA MENSUAL (suscripciones + recargas) (€)'; c['A23'].font = B
VPM = R['Vídeos largos publicados al mes']
c['B23'] = (f"={FIX}+MAX(0,{VPM}*B20-{R['Segundos de vídeo IA incluidos en la suscripción al mes']})*{R['Coste de vídeo IA por segundo generado (EUR)']}"
            f"+MAX(0,{VPM}*B21-{R['Imágenes incluidas en la suscripción al mes']})*{R['Coste por imagen generada (EUR)']}"
            f"+MAX(0,{VPM}*B22-{R['Minutos de voz incluidos al mes']})*{R['Coste de voz por minuto narrado (EUR)']}")
c['B23'].number_format = EUR; c['B23'].font = B
for a in ('B20','B21','B22'): c[a].number_format = '#,##0.0'
CASH = "'Coste por pieza'!$B$23"

# ---------------- Objetivos y RPM ----------------
o = wb.create_sheet('Objetivos por RPM')
o['A1'] = 'Visualizaciones MENSUALES monetizadas necesarias. RPM = ingresos netos para el creador por cada 1.000 visualizaciones. Valores SIMULADOS, no reales.'; o['A1'].font = B
rpms = [0.25, 0.5, 1, 2, 3]; targets = [500, 1000, 2000, 5000, 10000]
o['A3'] = 'A) Para FACTURAR el objetivo (ingresos brutos)'; o['A3'].font = B
hdr(o, 4, ['Objetivo €/mes'] + [f'RPM {r} €' for r in rpms])
for j, r in enumerate(rpms, 2): o.cell(5, j, r).fill = INP; o.cell(5, j).number_format = '0.00 €'
o['A5'] = 'RPM (editable) →'
for i, t in enumerate(targets, 6):
    o.cell(i, 1, t).number_format = EUR0
    for j in range(2, 7): o.cell(i, j, f'=$A{i}/{L(j)}$5*1000').number_format = NUM
o['A12'] = 'B) Para obtener el objetivo como BENEFICIO antes de impuestos (cubriendo el coste de caja mensual)'; o['A12'].font = B
hdr(o, 13, ['Objetivo beneficio €/mes'] + [f'RPM {r} €' for r in rpms])
for i, t in enumerate(targets, 14):
    o.cell(i, 1, t).number_format = EUR0
    for j in range(2, 7): o.cell(i, j, f"=($A{i}+{CASH})/{L(j)}$5*1000").number_format = NUM
o['A20'] = 'Lectura: con RPM infantil típico (mediana de un estudio de 300 canales ≈ 0,33 $; AIR Media-Tech 2026), 1.000 €/mes exigen ≈ 3 millones de visualizaciones monetizadas al mes.'
widths(o, [44, 16, 16, 16, 16, 16])

# ---------------- Proyección 24 meses ----------------
p = wb.create_sheet('Proyección 24 meses')
p['A1'] = 'Proyección por escenarios (SIMULACIÓN). Incluye meses sin monetización hasta la entrada en el YPP.'; p['A1'].font = B
hdr(p, 2, ['Parámetro', 'Conservador', 'Base', 'Optimista', 'Nota'])
par = [('RPM simulado (€)', [0.25, 0.5, 1.0], '0.00 €', 'ver hoja «Objetivos» para 0,25–3 €'),
       ('Mes de entrada en el YPP', [25, 12, 6], NUM, '25 = no entra en 24 meses'),
       ('Visualizaciones del vídeo nuevo en su primer mes', [150, 600, 2500], NUM, ''),
       ('Visualizaciones mensuales de cola por vídeo del catálogo', [40, 200, 1000], NUM, 'efecto catálogo'),
       ('Streams por canción distribuida y mes', [100, 1000, 8000], NUM, ''),
       ('€ por stream (neto)', [0.003, 0.003, 0.003], '0.0000 €', 'orientativo; varía por plataforma y país'),
       ('Canciones distribuidas al mes (desde el mes 4)', [1, 1, 1], NUM, '')]
for i, (lab, vals, fmt, note) in enumerate(par, 3):
    p.cell(i, 1, lab)
    for j, v in enumerate(vals, 2): cc = p.cell(i, j, v); cc.fill = INP; cc.number_format = fmt
    p.cell(i, 5, note)
heads = ['Mes', 'Vídeos nuevos', 'Catálogo']
for sc in ['Cons.', 'Base', 'Opt.']:
    heads += [f'{sc} visualizaciones', f'{sc} ingresos ads €', f'{sc} ingresos música €', f'{sc} costes €', f'{sc} beneficio €', f'{sc} beneficio tras impuestos €', f'{sc} acumulado €']
hdr(p, 12, heads)
for m in range(1, 25):
    r = 12 + m
    p.cell(r, 1, m); p.cell(r, 2, f"={R['Vídeos largos publicados al mes']}"); p.cell(r, 3, f'=B{r}' if m == 1 else f'=C{r-1}+B{r}')
    for k, col in enumerate('BCD'):
        base = 4 + k * 7
        V, A, M, Cc, P, T, Ac = [L(base + x) for x in range(7)]
        p[f'{V}{r}'] = f'=B{r}*{col}$5+(C{r}-B{r})*{col}$6'
        p[f'{A}{r}'] = f'=IF(A{r}>={col}$4,{V}{r}*{col}$3/1000,0)'
        p[f'{M}{r}'] = f'=MAX(0,A{r}-3)*{col}$9*{col}$7*{col}$8'
        p[f'{Cc}{r}'] = f'={CASH}'
        p[f'{P}{r}'] = f'={A}{r}+{M}{r}-{Cc}{r}'
        p[f'{T}{r}'] = f"=IF({P}{r}>0,{P}{r}*(1-{R['Tipo impositivo orientativo sobre beneficio']}),{P}{r})"
        p[f'{Ac}{r}'] = f'={P}{r}' if m == 1 else f'={Ac}{r-1}+{P}{r}'
        for x in (V,): p[f'{x}{r}'].number_format = NUM
        for x in (A, M, Cc, P, T, Ac): p[f'{x}{r}'].number_format = EUR
widths(p, [46, 12, 12] + [14] * 21)
# Resumen
p['A39'] = 'RESUMEN'; p['A39'].font = B
hdr(p, 40, ['Indicador', 'Conservador', 'Base', 'Optimista'], SUB, B)
summ = [('Ingresos totales mes 12 (€)', lambda b: f'={L(b+1)}24+{L(b+2)}24'), ('Ingresos totales mes 24 (€)', lambda b: f'={L(b+1)}36+{L(b+2)}36'),
        ('Beneficio mes 24 (€)', lambda b: f'={L(b+4)}36'), ('Resultado acumulado a 24 meses (€)', lambda b: f'={L(b+6)}36'),
        ('Visualizaciones mes 24', lambda b: f'={L(b)}36')]
for i, (lab, f) in enumerate(summ, 41):
    p.cell(i, 1, lab)
    for k in range(3):
        cc = p.cell(i, 2 + k, f(4 + k * 7)); cc.number_format = NUM if 'Visual' in lab else EUR
ch = LineChart(); ch.title = 'Resultado acumulado (€)'; ch.height = 8; ch.width = 22
for k in range(3):
    col = 4 + k * 7 + 6
    ch.add_data(Reference(p, min_col=col, min_row=12, max_row=36), titles_from_data=True)
ch.set_categories(Reference(p, min_col=1, min_row=13, max_row=36)); p.add_chart(ch, 'G39')

# ---------------- Comparativa de colecciones ----------------
k = wb.create_sheet('Comparativa colecciones')
hdr(k, 1, ['Indicador (escenario base, 12 meses por vídeo)', 'LUMI MUSIC', 'LUMI ADVENTURES', 'LUMI DREAMS', 'Nota'])
kk = [('Visualizaciones estimadas por vídeo en 12 meses', [3000, 1500, 2000], NUM, True, 'SUPUESTO: Music más buscada y revisionada'),
      ('Minutos vistos por visualización', [1.8, 2.5, 6], '0.0', True, 'retención estimada'),
      ('Horas de visualización generadas (para el YPP)', ['=B2*B3/60', '=C2*C3/60', '=D2*D3/60'], NUM, False, 'cuenta para las 4.000 h'),
      ('Multiplicador de RPM por formato', [1, 1, 1.3], '0.0', True, 'SUPUESTO: vídeos ≥ 8 min admiten mid-rolls; verificar'),
      ('Ingresos ads por vídeo (RPM base)', [f"={x}2*{x}5*'Proyección 24 meses'!$C$3/1000" for x in 'BCD'], EUR, False, ''),
      ('Ingresos por distribución musical (12 meses)', ["='Proyección 24 meses'!$C$7*12*'Proyección 24 meses'!$C$8", 0, 0], EUR, False, 'solo canciones'),
      ('Coste variable por pieza', ["='Coste por pieza'!B11", "='Coste por pieza'!C11", "='Coste por pieza'!D11"], EUR, False, ''),
      ('Beneficio por vídeo (sin horas)', ['=B6+B7-B8', '=C6+C7-C8', '=D6+D7-D8'], EUR, False, ''),
      ('Horas por pieza', ["='Coste por pieza'!B13", "='Coste por pieza'!C13", "='Coste por pieza'!D13"], NUM, False, ''),
      ('Beneficio por hora de trabajo (€/h)', ['=B9/B10', '=C9/C10', '=D9/D10'], EUR, False, ''),
      ('Horas de visualización por euro invertido', ['=B4/B8', '=C4/C8', '=D4/D8'], '0.0', False, 'eficiencia para llegar al YPP'),
      ('Ingresos por euro invertido', ['=(B6+B7)/B8', '=(C6+C7)/C8', '=(D6+D7)/D8'], '0.00', False, '')]
for i, (lab, vals, fmt, inp, note) in enumerate(kk, 2):
    k.cell(i, 1, lab)
    for j, v in enumerate(vals, 2):
        cc = k.cell(i, j, v); cc.number_format = fmt
        if inp: cc.fill = INP
    k.cell(i, 5, note)
widths(k, [52, 16, 18, 16, 50])

# ---------------- Coste de los 3 pilotos ----------------
pl = wb.create_sheet('Coste pilotos')
hdr(pl, 1, ['Concepto', 'Piloto 1 MUSIC', 'Piloto 2 ADVENTURES', 'Piloto 3 DREAMS', 'TOTAL'])
pil = [('Duración con animación (s, sin gráficos de marca)', [180, 265, 588], NUM, True),
       ('Planos', [39, 51, 29], NUM, True),
       ('% planos animados con IA', ["='Coste por pieza'!B4", "='Coste por pieza'!C4", "='Coste por pieza'!D4"], PCT, False),
       ('Segundos generados', [f"={x}2*{x}4*{R['Factor de regeneración (generado / usado)']}" for x in 'BCD'], NUM, False),
       ('Imágenes generadas', [f"={x}3*{R['Imágenes generadas por plano (iteraciones)']}" for x in 'BCD'], NUM, False),
       ('Minutos de voz sintética', [0.3, 1.5, 8], '0.0', True)]
for i, (lab, vals, fmt, inp) in enumerate(pil, 2):
    pl.cell(i, 1, lab)
    for j, v in enumerate(vals, 2):
        cc = pl.cell(i, j, v); cc.number_format = fmt
        if inp: cc.fill = INP
    if i in (5, 6, 7): pl.cell(i, 5, f'=SUM(B{i}:D{i})').number_format = fmt
pl['A9'] = 'Si produces los 3 pilotos en UN mes:'; pl['A9'].font = B
pl['A10'] = 'Suscripciones del mes (€)'; pl['E10'] = f'={FIX}'
pl['A11'] = 'Recarga de vídeo (€)'; pl['E11'] = f"=MAX(0,E5-{R['Segundos de vídeo IA incluidos en la suscripción al mes']})*{R['Coste de vídeo IA por segundo generado (EUR)']}"
pl['A12'] = 'Imágenes extra (€)'; pl['E12'] = f"=MAX(0,E6-{R['Imágenes incluidas en la suscripción al mes']})*{R['Coste por imagen generada (EUR)']}"
pl['A13'] = 'Voz extra (€)'; pl['E13'] = f"=MAX(0,E7-{R['Minutos de voz incluidos al mes']})*{R['Coste de voz por minuto narrado (EUR)']}"
pl['A14'] = 'COSTE TOTAL DE CAJA DE LOS 3 PILOTOS (€)'; pl['A14'].font = B; pl['E14'] = '=SUM(E10:E13)'; pl['E14'].font = B
pl['A15'] = '¿Cabe en 50 € adicionales?'; pl['E15'] = '=IF(E14<=50,"Sí","No: escalonar (piloto 1 primero) o reducir % IA")'
for a in ('E10', 'E11', 'E12', 'E13', 'E14'): pl[a].number_format = EUR
widths(pl, [52, 16, 20, 16, 40])

# ---------------- Registro real ----------------
g = wb.create_sheet('Registro real')
hdr(g, 1, ['Fecha', 'ID vídeo', 'Concepto', 'Herramienta', 'Créditos', 'Coste €', 'Horas', 'Regeneraciones', 'Nota'])
g['A2'] = 'Rellena aquí los costes REALES (o expórtalos desde el dashboard). Sustituye los supuestos cuando tengas 3 vídeos medidos.'
widths(g, [12, 14, 30, 18, 10, 10, 8, 14, 40])

os.makedirs(os.path.dirname(OUT), exist_ok=True)
wb.save(OUT); print('Guardado', os.path.abspath(OUT))
