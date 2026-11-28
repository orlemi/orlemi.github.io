# 11 · Prompts de personajes: imágenes de referencia maestras y hojas de giro

Orden de trabajo (sistema de consistencia, biblia sección 0):
1. Genera la **IRM** de cada personaje usando como referencia de imagen la hoja 2D (`03-identidad-visual/png/expresiones-<personaje>.png`, la pose neutral).
2. Elige 1 de entre 8–16 variantes y guárdala como `LF_CHR_<NOMBRE>_IRM_v01.png`.
3. Genera la **hoja de giro** a partir de la IRM.
4. Genera la **hoja de expresiones 3D** a partir de la IRM.
5. Aprueba las tres con la checklist de 8 puntos. Desde ese momento, **todas** las generaciones usan la IRM como referencia.

Bloque de estilo común (pegar al final):
```
high-end 3D animated feature film style, original character design, soft rounded shapes, premium plush and fabric textures, soft studio lighting, light grey seamless background, sharp focus, no text, no logos, mitten hands without fingers
```
Negativos comunes:
```
no text, no watermark, no extra fingers, no deformed limbs, no realistic animal anatomy, no sharp teeth, no scary expression, no franchise characters, no clothing changes
```

## 1. Imagen de referencia maestra (IRM)
Plantilla: `Full body character reference, front view, neutral friendly pose, arms relaxed, standing on light grey seamless floor, centered, 1:1. [PROMPT MAESTRO DEL PERSONAJE]. [ESTILO]. Negative: [NEGATIVOS]`

## 2. Hoja de giro (turnaround)
```
Character turnaround sheet of the same character in four views on one image, evenly spaced on a light grey background: front view, three-quarter view, side profile view, back view. Same scale, same proportions and same colors in every view, neutral pose, 16:9. [PROMPT MAESTRO]. [ESTILO]. Negative: [NEGATIVOS], no different characters, no inconsistent colors
```
Notas por personaje (añadir al prompt):
- **Lumi:** `in side view the muzzle is rounded and slightly protruding, tail curls upward behind; in back view the neckerchief knot is not visible, cream tail tip visible`
- **Nuba:** `backpack clearly visible in three-quarter, side and back views, with a small star patch on the back; cotton tail visible below the backpack`
- **Bombo:** `belly prominent in side view, dungarees straps cross in an X on the back, small round black tail`
- **Pixel:** `TV head wider than body in every view, antenna centered on top, screen face only visible in front and three-quarter views, back of head plain turquoise with a small round panel`

## 3. Hoja de expresiones 3D
```
Expression sheet of the same character, six head-and-shoulders portraits in a 3x2 grid on light grey: neutral, happy laughing with closed eyes, surprised with big eyes, gently sad, sleepy with half-closed eyes, winking. Same design in all six. [PROMPT MAESTRO]. [ESTILO]. Negative: [NEGATIVOS]
```
Pixel: sustituir por `screen-face expressions: rounded rectangles (neutral), arcs (happy), circles (surprised), flat lines (sleepy), low rectangles with inverted smile (sad), one arc one rectangle (wink)`.

## 4. Foto de grupo (escala relativa)
```
Group lineup of four original characters standing side by side on a light grey floor, front view, same lighting: LUMI (left), NUBA, BOMBO, PIXEL (right). Relative heights: Lumi 1.00, Nuba 0.98 body (ears add 0.32), Bombo 0.96 but 1.25x wider, Pixel 0.92 (antenna adds 0.16). [cuatro PROMPTS MAESTROS separados por punto y coma]. [ESTILO]. Negative: [NEGATIVOS]
```

## 5. Personajes secundarios
- **Chispa:** `tiny living star character with five soft rounded points, warm golden glow, small cute face with dot eyes and tiny smile, glow intensity changes with emotion, about one third the size of Lumi's head`
- **Trici / Lonchi / Ptera:** ver `tools/pilots_data.py` → `CHAR_BLOCK`.
- **Don Plumón:** `round elderly owl librarian, soft brown and cream feathers, small round glasses on beak, tiny green vest, kind sleepy eyes`
- **Tortuga Tula:** `gentle old turtle train driver, mint green shell with soft hexagon pattern, red conductor cap, slow kind smile`
- **Burbu:** `small round glowing fish, translucent blue-turquoise body with soft bioluminescent dots, big friendly eyes`

## 6. Miniaturas (render 3D)
```
YouTube thumbnail composition 16:9, [personajes y acción de la alternativa A/B/C], expressive faces, strong clear silhouettes, simple uncluttered background in the collection color ([naranja-amarillo | turquesa | azul noche y lavanda]), leave empty space on the left third for title text, [ESTILO]. Negative: [NEGATIVOS]
```
El texto **no** se genera con IA: se añade en el editor usando la plantilla SVG de la colección (Fredoka 700 blanca con contorno).
