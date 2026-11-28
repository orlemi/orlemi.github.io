# 04 · Biblia visual de personajes

Referencias visuales: `03-identidad-visual/png/personajes-lineup.png` y `expresiones-*.png`.
Las referencias 2D fijan **forma, color, accesorios y proporciones**. Los renders 3D deben respetarlas al 100 %.

## 0. Sistema de consistencia (obligatorio en cada producción)

1. **Imagen de referencia maestra (IRM)** por personaje: un render 3D aprobado de cuerpo entero, de frente, con luz neutra y fondo gris claro. Se guarda como `LF_CHR_<NOMBRE>_IRM_v01.png` y **no se modifica**. Toda generación nueva parte de la IRM (referencia de imagen o de personaje de la herramienta).
2. **Hoja de giro (turnaround)**: frente, ¾, lateral y espalda, generada a partir de la IRM y aprobada. Es la segunda referencia.
3. **Bloque de prompt fijo** (abajo): se pega literalmente y **no se parafrasea**.
4. **Ficha de comprobación** (checklist de 8 puntos) en cada plano antes de animar.
5. **Fotograma inicial y final** de cada plano: se generan como imágenes y se animan con *image-to-video* (nunca *text-to-video* para planos con personajes).
6. Los planos de más de 6 s se dividen en dos y se unen con un corte o un cambio de plano.

**Checklist de 8 puntos por plano:** ☐ silueta ☐ color de pelaje/cuerpo ☐ accesorio (pañuelo, mochila, peto, antena) ☐ forma de ojos ☐ número de dedos (sin dedos visibles: manos tipo manopla) ☐ proporción cabeza/cuerpo ☐ escala relativa respecto a los otros ☐ sin texto, logotipos ni deformaciones.

## 1. Proporciones y escala comunes

- Estilo **chibi**: cabeza ≈ 45–50 % de la altura total (sin orejas ni antena).
- Manos tipo manopla, sin dedos separados (más fácil de mantener con IA y más tierno).
- Ojos grandes, ovalados, en Tinta `#2D2A4A`, con dos brillos (uno grande arriba a la derecha y uno pequeño abajo a la izquierda).
- **Escala relativa** (altura del cuerpo y la cabeza, sin orejas ni antena): Lumi 1,00 · Nuba 0,98 (1,30 con orejas) · Bombo 0,96 (el más **ancho**, 1,25× el ancho de Lumi) · Pixel 0,92 (1,08 con antena).
- En el mundo, **Lumi mide lo mismo que una flor grande o un tronco pequeño**, unos 60 cm «reales». Esto sirve de referencia para la escala de los decorados.

---

## 2. LUMI — el zorrito curioso

| Campo | Ficha |
|---|---|
| Especie | Zorro rojo pequeño (estilizado) |
| Edad emocional | 5 años |
| Colores | Pelaje `#FF8A3D`; hocico, pecho y punta de la cola crema `#FFF1D9`; interior de orejas `#F6DDB6`; patas y antebrazos `#E8692A` |
| Accesorio fijo | **Pañuelo turquesa** `#22B8B0` con nudo y punta a su izquierda (derecha de cámara) |
| Rasgos | Orejas muy grandes y puntiagudas con punta redondeada; mechón de tres puntas en la frente; cola grande y esponjosa en forma de gota con punta crema |
| Proporciones | Cabeza 50 % · cuerpo 38 % · patas 12 %. Orejas = 0,55 × la altura de la cabeza |
| Material 3D | Pelaje corto aterciopelado (*groom* corto, aspecto de peluche premium), subsurface sutil en las orejas, pañuelo de algodón con trama visible |
| Personalidad | Curioso, aventurero, creativo, amable, valiente. **Debilidad:** impaciente; a veces corre antes de pensar |
| Función | Protagonista; descubre y motiva |
| Voz | Infantil cálida, clara y entusiasta (actor/voz de 6–8 años interpretando a 5 o voz sintética con licencia). Tono medio |
| Gestos característicos | 1) Orejas que se levantan de golpe al descubrir algo («¡Oh!»). 2) Señala con toda la manopla. 3) Cola que se mueve en círculo cuando está contento |
| Frase recurrente | «¡Vamos a descubrirlo!» |
| Movimiento | Saltitos cortos y rebotes; corre inclinado hacia delante; al pararse, la cola sigue moviéndose (*follow-through*) |

**Vistas:** *frontal* (referencia 2D) · *¾*: la oreja lejana se superpone parcialmente; el pañuelo forma un óvalo y la punta del nudo queda visible · *lateral*: hocico ligeramente prominente (redondeado, no puntiagudo), la cola curva hacia arriba detrás · *espalda*: pelaje naranja uniforme, nudo del pañuelo **delante** (no visible detrás), la punta crema de la cola es visible.

**Prompt maestro (pegar literal):**
> `LUMI, a small cute baby fox character, chibi proportions (head 50% of height), bright orange fur (#FF8A3D), cream muzzle, chest and tail tip, very large pointed ears with rounded tips and pale cream inner ears, three-point fur tuft on forehead, big oval dark navy eyes with two white highlights, small dark nose, soft rosy cheeks, mitten-like paws without visible fingers, a turquoise cotton neckerchief (#22B8B0) knotted on its left side, big fluffy teardrop tail, premium plush-like short fur, soft rounded shapes, warm friendly expression, high-end 3D animated feature film style, original character design`

## 3. NUBA — la conejita observadora

| Campo | Ficha |
|---|---|
| Especie | Coneja blanca |
| Colores | Pelaje blanco `#FFFFFF` con sombras lavanda frías `#ECE6F5`; interior de orejas lavanda `#B9A3E3`; nariz rosa `#F48FB1`; ojos `#3D3366` |
| Accesorios fijos | **Mochila lavanda** `#8E74C9` con tirantes `#B9A3E3`; **pinza de estrella lavanda** en lo alto de la cabeza, junto a la base de la oreja izquierda del personaje (a la derecha de cámara en vista frontal); cuello tipo bufanda fina lavanda |
| Rasgos | Orejas muy largas (≈ 0,9 × la altura de la cabeza), la izquierda ligeramente caída hacia fuera; cara redonda; dos dientes no visibles salvo al sonreír mucho |
| Material 3D | Pelaje blanco suave y algo más largo que Lumi; mochila de tela de lona con costuras |
| Personalidad | Inteligente, observadora, imaginativa, paciente. **Debilidad:** tímida; duda antes de hablar en grupo |
| Función | Encuentra pistas y propone soluciones; lleva en la mochila «lo que hace falta» (lupa, cuaderno, linterna de estrellas) |
| Voz | Suave, clara, pausada; tono algo más agudo que Lumi |
| Gestos | 1) Se toca la barbilla con la manopla al pensar. 2) Las orejas se juntan cuando escucha con atención. 3) Saca objetos de la mochila con un pequeño «¡Tachán!» |
| Frase recurrente | «Mirad… ¡una pista!» |
| Movimiento | Saltos suaves de conejo; se queda quieta para observar; movimientos de orejas expresivos |

**Vistas:** *¾*: se ven la mochila asomando por el lado lejano y los tirantes · *lateral*: mochila con volumen claro (cuadrada y redondeada) · *espalda*: mochila completa con un parche de estrella y la cola de algodón visible bajo ella.

**Prompt maestro:**
> `NUBA, a small cute white bunny character, chibi proportions, soft white fur with cool lavender shading, very long upright ears with lavender inner ears (left ear slightly tilted outward), round face, big oval deep purple eyes with two white highlights, tiny pink nose, rosy cheeks, mitten-like paws, a lavender star hair clip near the top of her head, thin lavender scarf collar, a lavender canvas backpack with lighter lavender straps, fluffy cotton tail, calm curious expression, high-end 3D animated feature film style, original character design`

## 4. BOMBO — el pandita divertido

| Campo | Ficha |
|---|---|
| Especie | Panda gigante pequeño |
| Colores | Blanco `#FFFFFF`; negro suave `#33304D` (nunca negro puro) en orejas, manchas de ojos, brazos y patas; **peto amarillo** `#FFD23F` con bolsillo `#F0B31A` y botones naranja `#E8692A` |
| Rasgos | Cuerpo muy redondo (el más ancho del grupo); manchas de ojos en forma de gota inclinada hacia fuera; orejas redondas con interior más claro |
| Material 3D | Pelaje mullido; peto de tela vaquera teñida de amarillo con costuras dobles |
| Personalidad | Divertido, cariñoso, espontáneo, algo torpe. **Debilidad:** se distrae con la comida y a veces tropieza |
| Función | Humor visual y ternura; da abrazos que resuelven tensiones |
| Voz | Grave para su tamaño, risueña y lenta; risa contagiosa «jo-jo-jo» suave |
| Gestos | 1) Se rasca la nuca cuando se equivoca. 2) Baile de barriga (balanceo lateral). 3) Abrazo de grupo con los brazos muy abiertos |
| Frase recurrente | «¡Uy! … ¡Pero no pasa nada!» |
| Movimiento | Pasos pesados y rebotones; caídas cómicas **siempre sobre culete o barriga, sin hacerse daño** y con reacción alegre inmediata (no son conductas peligrosas imitables) |

**Vistas:** *lateral*: barriga prominente y el peto sigue la curva · *espalda*: tirantes cruzados en X y una pequeña cola negra redonda.

**Prompt maestro:**
> `BOMBO, a small round cute baby panda character, chibi proportions, the roundest and widest of the group, fluffy white fur with soft charcoal-purple (#33304D) ears, teardrop eye patches tilted outward, arms and feet, big friendly eyes inside the patches with white highlights, small dark nose, rosy cheeks, mitten-like paws, wearing bright yellow (#FFD23F) dungarees with a darker yellow front pocket and two small orange buttons, joyful goofy expression, high-end 3D animated feature film style, original character design`

## 5. PIXEL — el robot ingenioso

| Campo | Ficha |
|---|---|
| Tipo | Robot pequeño amistoso |
| Colores | Carcasa turquesa `#22B8B0`, articulaciones `#138A85`, manos y panel del pecho `#7FE0D6`, **pantalla facial azul noche** `#0F2840` con rasgos en cian brillante `#7FF5E8`, antena con bola dorada `#FFC94D` |
| Rasgos | Cabeza tipo televisor muy redondeada (más ancha que el cuerpo); orejas-tornillo laterales; cuerpo en forma de cápsula; **corazón dorado** en el panel del pecho que se ilumina con las emociones |
| Material 3D | Plástico mate tipo juguete premium (no metal frío); pantalla con un reflejo suave; la bola de la antena brilla de forma tenue |
| Personalidad | Ingenioso, curioso, amable, resolutivo. **Debilidad:** se toma todo al pie de la letra (humor por malentendidos amables) |
| Función | Explica fenómenos («¡Dato curioso!»), escanea y resuelve misterios |
| Voz | Voz infantil limpia con un **ligero** filtro electrónico (sin metálicos ásperos) + bleeps musicales |
| Gestos | 1) La antena parpadea suavemente cuando tiene una idea (máximo 2 parpadeos por segundo y sin estroboscopio). 2) Escanea con un haz de luz cian suave. 3) La pantalla muestra iconos (corazón, interrogación, estrella) |
| Frase recurrente | «¡Bip-bop! ¡Dato curioso!» |
| Movimiento | Flota a pocos centímetros del suelo al ir rápido; camina con pasitos cortos; giros de cabeza mecánicos pero suaves |

**Expresiones en pantalla:** rectángulos redondeados (neutral), arcos (alegría), círculos (sorpresa), rayas (sueño), rectángulos bajos + boca invertida (tristeza).

**Prompt maestro:**
> `PIXEL, a small friendly robot character, chibi proportions, glossy-matte turquoise (#22B8B0) toy-like plastic body shaped like a rounded capsule, wide rounded TV-like head with a dark navy screen face showing simple glowing cyan eyes and smile, small side ear-bolts, a thin antenna with a softly glowing golden ball, light turquoise round hands, a light panel on its chest with a small golden heart, short stubby legs, cheerful curious expression, high-end 3D animated feature film style, original character design, no text`

## 6. Dinámica del grupo

- **Lumi** propone → **Nuba** observa y encuentra la pista → **Pixel** explica cómo funciona → **Bombo** aporta el humor y el abrazo final.
- Conflictos **pequeños y resolubles** (no se encuentra algo, alguien está triste, un malentendido). Nunca villanos que den miedo.
- Cada personaje tiene una debilidad que se convierte en aprendizaje sin humillar a nadie.
- Diversidad y respeto: cada uno aporta algo distinto y todos son necesarios.

## 7. Referencias para animación

- Ciclo de andar de Lumi: 12 fotogramas a 24 fps, con rebote marcado en la cola.
- Ciclo de salto de Nuba: 16 fotogramas, con anticipación en las orejas.
- Bombo: cambio de peso lento (fotogramas 1–20), barriga con *squash & stretch* suave.
- Pixel: flotación sinusoidal de 2 s de periodo y 3 cm de amplitud.
- **Principios:** anticipación, *follow-through* (orejas, cola, mochila), arcos suaves, sin *smear frames* agresivos.
