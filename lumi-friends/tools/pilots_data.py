# -*- coding: utf-8 -*-
"""Datos de los tres pilotos: guiones literarios + lista de planos.
Cada plano: (dur_s, plano, camara, posiciones/acción, audio (diálogo/letra/narración), expresiones, fotograma_inicial, fotograma_final, sfx)
Las secciones agrupan luz, escenario y transición comunes.
"""

CHAR_BLOCK = {
 "LUMI": "LUMI (small cute baby fox, chibi proportions, bright orange fur #FF8A3D, cream muzzle chest and tail tip, very large pointed ears with cream inner ears, three-point forehead tuft, big oval dark navy eyes with two highlights, mitten-like paws, turquoise neckerchief #22B8B0 knotted on its left side, big fluffy teardrop tail)",
 "NUBA": "NUBA (small cute white bunny, chibi proportions, white fur with lavender shading, very long ears with lavender inner ears, left ear slightly tilted outward, deep purple oval eyes, tiny pink nose, lavender star hair clip, thin lavender scarf collar, lavender canvas backpack)",
 "BOMBO": "BOMBO (small round baby panda, chibi proportions, widest of the group, white fluffy fur with charcoal-purple ears, teardrop eye patches, arms and feet, bright yellow dungarees #FFD23F with front pocket and two orange buttons)",
 "PIXEL": "PIXEL (small friendly robot, turquoise toy-like matte plastic capsule body, wide rounded TV head with dark navy screen face showing glowing cyan eyes and smile, thin antenna with soft golden ball, light turquoise round hands, golden heart light on chest)",
 "TRICI": "TRICI (baby triceratops, round and chubby, soft mint green skin with pale yellow belly, three tiny rounded horns, big friendly eyes)",
 "LONCHI": "LONCHI (baby brachiosaurus, long gentle neck, soft lilac skin with lighter spots, big friendly eyes)",
 "PTERA": "PTERA (baby pterosaur, small round body, soft peach skin, wide rounded wings, tiny crest, big friendly eyes)",
 "CHISPA": "CHISPA (tiny living star, five soft rounded points, warm golden glow that changes intensity with emotion, small cute face with dot eyes)",
}
STYLE = "high-end 3D animated feature film style, original character designs, soft rounded shapes, detailed plush and fabric textures, gentle cinematic lighting, harmonious colors, no text, no logos, no extra limbs, mitten hands without fingers"
NEG = "no text, no watermark, no realistic animals, no scary faces, no sharp teeth, no extra fingers, no deformed limbs, no flashing lights, no franchise characters"

PILOTS = {}

# =====================================================================================
PILOTS[1] = dict(
 codigo="LF_MUS_001", titulo="El baile de los dinosaurios", coleccion="LUMI MUSIC", objetivo_dur="≈3:00",
 resumen="Los cuatro amigos oyen un «pum… pum…» misterioso, siguen huellas gigantes y descubren el Valle de los Dinosaurios, donde tres dinosaurios bebé (Trici, Lonchi y Ptera) les enseñan un paso de baile cada uno.",
 literario="""### ESC. 1 — EXT. PLAZA DEL PUEBLO DE LUMI — MAÑANA
Sol dorado. Los cuatro amigos juegan a pasarse una pelota de colores junto a la fuente-estrella. A lo lejos se oye: *pum… pum…* Las orejas de Lumi se levantan de golpe.

**LUMI:** ¿Habéis oído eso? ¡Pum… pum…!

Nuba junta sus orejas para escuchar. Pixel gira la cabeza; su antena brilla suave. Bombo deja de comerse una galleta.

### ESC. 2 — EXT. COLINA / VALLE DE LOS DINOSAURIOS — MAÑANA
*(Comienza la canción — verso 1.)* Los amigos corren colina arriba. Desde la cima ven un valle verde con helechos gigantes. En el suelo, una huella enorme de tres dedos. Nuba la examina con su lupa. Bombo salta dentro: cabe entero y ríe. Detrás de los helechos asoman tres dinosaurios bebé, tímidos y sonrientes: **Trici**, **Lonchi** y **Ptera**. Saludan.

### ESC. 3 — EXT. CLARO DEL VALLE — MAÑANA
*(Estribillo.)* Todos bailan: mueven la cola y los pies.
**PIXEL** (con un «1» en su pantalla): Paso número uno: ¡el pisotón de Trici!
Trici enseña su pisotón. Todos lo imitan; Bombo va un poco tarde y levanta hojas.
*(Estribillo.)*
**PIXEL** («2»): Paso número dos: ¡el estiramiento de Lonchi!
Lonchi estira el cuello hasta las hojas altas: *¡ñam!* Todos se ponen de puntillas; las orejas de Nuba llegan más alto que nadie.
**PIXEL** («3»): Paso número tres: ¡el vuelo de Ptera!
Ptera abre las alas y da una vuelta despacito. Todos hacen de pterosaurio; Pixel flota un poquito del suelo.
*(Puente.)* Todos juntos: pisotón, estiramiento, alas y vuelta… y se tumban en la hierba.
*(Estribillo final.)* Lumi y Trici chocan las manos.

**BOMBO** (tumbado, sin aliento y feliz): ¡Jo-jo-jo! ¡Otra vez!

Todos ríen. Outro de marca.""",
 secciones=[
  dict(nombre="Intro de marca", escenario="Fondo crema de marca", luz="Plana, cálida", trans_in="Corte", shots=[
   (4, "Gráfico", "Fija", "Estrella cae y se posa sobre la «i» del logotipo; Lumi asoma y saluda", "Motivo sonoro de 3 notas", "Lumi: alegría", "Logo vacío + estrella arriba", "Logo completo + Lumi saludando", "campanita"),
  ]),
  dict(nombre="Plaza del pueblo", escenario="Pueblo de Lumi: plaza circular con fuente en forma de estrella, casitas redondas con tejados de seta naranja y turquesa, farolillos", luz="Mañana dorada, sol bajo a la izquierda, rim light cálido", trans_in="Fundido desde la intro (12 fotogramas)", shots=[
   (4, "Plano general", "Dolly in lento", "LUMI, NUBA, BOMBO y PIXEL en semicírculo junto a la fuente, pasándose una pelota de colores", "Intro de marimba; «pum… pum…» lejano", "Todos: alegría", "Grupo a distancia, pelota en el aire", "Pelota en manos de Lumi, cámara más cerca", "pasos lejanos"),
   (4, "Plano medio", "Fija", "LUMI en el centro sostiene la pelota; sus orejas se levantan de golpe", "LUMI: «¿Habéis oído eso? ¡Pum… pum…!»", "Lumi: sorpresa", "Lumi neutral con la pelota", "Lumi con orejas arriba, mirando a cámara-izquierda", "—"),
  ]),
  dict(nombre="Colina y descubrimiento", escenario="Colina verde con camino de tierra que baja a un valle con helechos gigantes, colinas redondeadas y un pequeño volcán-fuente de agua", luz="Mañana luminosa, cielo azul con nubes esponjosas", trans_in="Corte a ritmo", shots=[
   (4, "Plano general", "Paneo izquierda→derecha siguiéndoles", "Los cuatro corren colina arriba, Lumi delante, Bombo el último", "Verso 1: «En un valle muy verde, detrás de la colina,»", "Todos: emoción", "Grupo al pie de la colina", "Grupo cerca de la cima", "pasos sobre hierba"),
   (4, "Gran plano general", "Grúa ascendente detrás del grupo", "De espaldas en la cima, descubren el Valle de los Dinosaurios", "«hay huellas gigantes… ¡y una canción divina!»", "—", "Espaldas del grupo, horizonte bajo", "Valle completo revelado", "brisa"),
   (3, "Plano detalle", "Picado suave", "Huella gigante de tres dedos; NUBA la examina con una lupa", "«Pum, pum, hace el suelo, (¡pum, pum!)»", "Nuba: curiosidad", "Huella vacía", "Nuba con lupa sobre la huella", "—"),
   (3, "Plano medio", "Fija", "BOMBO salta dentro de la huella y cabe entero; ríe", "«pum, pum, ¿quién será? (¡pum, pum!)»", "Bombo: alegría", "Bombo en el borde de la huella", "Bombo sentado dentro, riendo", "boing suave"),
   (4, "Plano general", "Dolly lateral lento", "Detrás de helechos asoman TRICI, LONCHI y PTERA, tímidos y sonrientes", "«¡Son dinosaurios bebés…»", "Dinos: timidez→alegría", "Helechos cerrados", "Tres dinos visibles", "hojas"),
   (4, "Plano medio conjunto", "Fija", "Los dinos saludan con la pata; LUMI saluda con la manopla", "«…que quieren bailar!»", "Todos: alegría", "Dinos y Lumi frente a frente", "Saludo simultáneo", "—"),
  ]),
  dict(nombre="Estribillo 1", escenario="Claro del Valle de los Dinosaurios con helechos, flores grandes y mariposas", luz="Mediodía suave, sombras cortas, cielo azul", trans_in="Corte en el tiempo 1", shots=[
   (5, "Plano general frontal", "Fija", "Los 7 personajes en fila bailan: mueven la cola y los pies a ritmo", "Estribillo: «¡Dino, dino, baila, baila! Mueve la cola, mueve los pies,»", "Todos: alegría", "Fila en pose inicial", "Fila a mitad del paso", "—"),
   (5, "Plano medio", "Fija", "LUMI y TRICI mueven la cola a la vez", "«¡dino, dino, baila, baila!»", "Alegría", "Colas a la izquierda", "Colas a la derecha", "—"),
   (5, "Plano medio", "Fija", "BOMBO y LONCHI mueven los pies; Bombo un poco más lento (gag)", "«¡El baile de los dinosaurios es!»", "Bombo: concentración→risa", "Pies juntos", "Bombo un paso por detrás", "—"),
   (5, "Plano general", "Órbita de 90° alrededor del grupo", "Pose final del estribillo con brazos arriba", "(instrumental)", "Todos: alegría", "Grupo de frente", "Grupo en 3/4", "—"),
  ]),
  dict(nombre="Paso 1 — Trici", escenario="Claro del Valle de los Dinosaurios", luz="Mediodía suave", trans_in="Corte", shots=[
   (4, "Plano medio", "Fija", "PIXEL de frente; su pantalla muestra un «1» redondeado cian", "PIXEL: «Paso número uno: ¡el pisotón de Trici!»", "Pixel: alegría", "Pixel con cara neutral", "Pantalla con «1»", "bip"),
   (6, "Plano medio", "Fija", "TRICI hace el pisotón: pie derecho, pie izquierdo; polvo suave", "«Trici tiene tres cuernos y pisa así: un pie a la derecha (¡pum!), un pie a la izquierda (¡pum!),»", "Trici: orgullo", "Trici en pose", "Trici con pie izquierdo abajo", "pum suave"),
   (6, "Plano general", "Fija", "Todos imitan el pisotón; BOMBO va un tiempo tarde", "«pisotón, pisotón…»", "Todos: alegría", "Todos en pose", "Todos tras el pisotón, Bombo a destiempo", "pum ×2"),
   (5, "Primer plano", "Fija", "BOMBO da un pisotón que levanta hojas y se ríe", "(instrumental)", "Bombo: risa", "Bombo con pie arriba", "Hojas flotando, Bombo riendo", "hojas"),
   (5, "Plano general", "Dolly in suave", "Pose final con una gran sonrisa", "«…¡y una sonrisa aquí!»", "Todos: alegría", "Pose final", "Pose más cerca", "—"),
  ]),
  dict(nombre="Estribillo 2", escenario="Claro del Valle de los Dinosaurios", luz="Mediodía suave", trans_in="Corte en el tiempo 1", shots=[
   (6, "Plano general lateral", "Travelling lateral", "El grupo repite la coreografía del estribillo", "Estribillo", "Alegría", "Grupo a la izquierda del cuadro", "Grupo centrado", "—"),
   (6, "Contrapicado suave", "Fija", "PTERA vuela bajo, en círculo lento, sobre el grupo", "Estribillo", "Ptera: alegría", "Ptera entrando por la izquierda", "Ptera a la derecha", "brisa de alas"),
   (6, "Plano general", "Fija", "Todos bailan entre mariposas", "Estribillo (final)", "Alegría", "Inicio del paso", "Pose final", "—"),
  ]),
  dict(nombre="Paso 2 — Lonchi", escenario="Claro con un árbol alto de hojas redondas", luz="Mediodía suave", trans_in="Corte", shots=[
   (4, "Plano medio", "Fija", "Pantalla de PIXEL con un «2»", "PIXEL: «Paso número dos: ¡el estiramiento de Lonchi!»", "Pixel: alegría", "Pixel neutral", "Pantalla con «2»", "bip"),
   (6, "Contrapicado", "Tilt up siguiendo el cuello", "LONCHI estira el cuello hasta las hojas altas", "«Lonchi es muy alta, tiene el cuello largo,»", "Lonchi: calma", "Cabeza de Lonchi baja", "Cabeza entre las hojas", "hojas"),
   (6, "Plano general", "Fija", "Todos de puntillas, estirándose; las orejas de NUBA llegan más alto (gag)", "«se estira de puntillas para comer del árbol, arriba, arriba…»", "Todos: esfuerzo alegre; Nuba orgullosa", "Todos de pie", "Todos estirados", "—"),
   (4, "Primer plano", "Fija", "LONCHI come una hoja", "«(¡ñam!)»", "Lonchi: felicidad", "Hoja junto a la boca", "Masticando", "ñam"),
   (4, "Plano general", "Fija", "Todos bajan despacio", "«…y vuelve a bajar despacio.»", "Calma", "Estirados", "De pie, relajados", "—"),
  ]),
  dict(nombre="Paso 3 — Ptera", escenario="Claro abierto con mucho cielo", luz="Mediodía, cielo azul", trans_in="Corte", shots=[
   (4, "Plano medio", "Fija", "Pantalla de PIXEL con un «3»", "PIXEL: «Paso número tres: ¡el vuelo de Ptera!»", "Pixel: alegría", "Pixel neutral", "Pantalla con «3»", "bip"),
   (6, "Plano general", "Fija, horizonte bajo", "PTERA abre las alas y sube en la brisa", "«Ptera abre las alas, sube en el viento,»", "Ptera: alegría", "Ptera en el suelo", "Ptera planeando", "viento suave"),
   (6, "Plano general", "Órbita lenta de 45°", "Todos con los brazos-alas dan una vuelta despacio; PIXEL flota unos centímetros", "«da una vuelta despacito…»", "Alegría", "Brazos abajo", "Brazos-alas y giro a mitad", "—"),
   (6, "Plano medio", "Fija", "PTERA aterriza contenta; hojas suaves", "«…¡y aterriza contento!»", "Ptera: alegría", "Ptera en el aire", "Ptera en el suelo", "hojas"),
  ]),
  dict(nombre="Puente — todos juntos", escenario="Claro del valle", luz="Mediodía cálido", trans_in="Corte a ritmo", shots=[
   (5, "Plano general", "Fija", "Todos: pisotón", "«¡Ahora todo junto! Pisotón (¡pum!),»", "Alegría", "Pose", "Pisotón", "pum"),
   (5, "Plano general", "Fija", "Todos: estiramiento", "«estiramiento (¡ñam!),»", "Alegría", "De pie", "Estirados", "—"),
   (5, "Plano alto (no cenital)", "Fija", "Todos: alas y una vuelta", "«alas arriba, una vuelta…»", "Alegría", "Brazos abajo", "Giro completo", "—"),
   (5, "Plano general", "Fija", "Se tumban en la hierba, riendo", "«¡y a descansar!»", "Felicidad", "De pie", "Tumbados", "risas suaves"),
  ]),
  dict(nombre="Estribillo final y cierre", escenario="Claro del valle con el valle de fondo", luz="Media tarde dorada", trans_in="Corte", shots=[
   (6, "Plano general", "Fija", "Último estribillo, todos bailan", "Estribillo final", "Alegría", "Pose inicial", "Pose final", "—"),
   (6, "Plano medio", "Fija", "LUMI y TRICI chocan mano y pata", "Estribillo final", "Alegría", "Mano y pata separadas", "Chocando", "tin suave"),
   (4, "Gran plano general", "Grúa hacia atrás", "El valle entero con los siete personajes pequeños", "(fin de la canción)", "—", "Grupo mediano", "Valle completo", "—"),
   (4, "Primer plano", "Fija", "BOMBO tumbado boca arriba, sin aliento y feliz; los demás asoman alrededor", "BOMBO: «¡Jo-jo-jo! ¡Otra vez!» + risas", "Bombo: risa", "Bombo jadeando", "Todos riendo", "risas"),
  ]),
  dict(nombre="Outro de marca", escenario="Fondo crema de marca", luz="Plana", trans_in="Fundido (12 fotogramas)", shots=[
   (8, "Gráfico", "Fija", "Los cuatro amigos se despiden con la mano y aparece «¡Hasta pronto!»", "Motivo sonoro + música suave", "Alegría", "Fondo vacío", "Cuatro amigos despidiéndose + texto", "campanita"),
  ]),
 ],
)

# =====================================================================================
PILOTS[2] = dict(
 codigo="LF_ADV_001", titulo="Lumi y la estrella perdida", coleccion="LUMI ADVENTURES", objetivo_dur="≈5:00",
 resumen="Una estrellita, Chispa, cae en el Bosque Musical y pierde el brillo porque tiene miedo. Los amigos siguen las pistas, la consuelan y descubren que, cuando se siente segura y ríe, brilla. Juntos la devuelven al cielo desde la Montaña de las Estrellas.",
 cancion="""**«Brilla, Chispa»** (canción original integrada · 84 BPM · Sol mayor · 3/4 · celesta, ukelele, cuerdas suaves · ~45 s)

```
LUMI:   No estás sola, estrellita,
        aquí estamos para ti,
NUBA:   una manta calentita,
BOMBO:  una risa (¡jo-jo!)… ¡así!
PIXEL:  luces suaves, bip-bip-bop,
TODOS:  ¡Brilla, Chispa, brilla ya,
        con amigos a tu lado
        el miedo se irá!
```""",
 literario="""### ESC. 1 — EXT. COLINA DEL PUEBLO — ATARDECER
Cielo naranja y lavanda. Los cuatro amigos, sentados en la hierba, miran cómo aparecen las primeras estrellas.

**NUBA** (contando, señalando): Una… dos… tres…
**BOMBO:** ¡Y esa pequeñita de allí!

Bombo reparte galletas con forma de estrella.
**PIXEL:** Bip… ¿las estrellas se comen?
**BOMBO:** ¡Estas sí! ¡Jo-jo!

Una estrellita se suelta del cielo y cae despacio, con una estela dorada suave, hacia el bosque.

**LUMI** (orejas arriba, de pie): ¡Una estrella se ha caído! ¡Vamos a descubrirlo!

### ESC. 2 — EXT. BOSQUE MUSICAL — CREPÚSCULO
Hojas-campanilla que suenan al pasar. Polvo dorado en el suelo.

**NUBA** (agachada, señalando el polvo): Mirad… ¡una pista!
El rastro cruza un puentecito sobre el río, que suena como un arpa.
**LUMI** (cierra los ojos, gira las orejas): Escuchad… las campanillas suenan por allí.
**PIXEL** (escaneando con un haz cian suave): Bip-bop… detecto… ¡luz de estrella! Por aquí.

Bombo pisa una seta-xilófono: *tin-ton-tan*. Se sobresalta y luego ríe.

**BOMBO:** ¡Uy! … ¡Pero no pasa nada!

Siguen el rastro hasta una hoja grande que tiembla. Debajo brilla muy poquito algo pequeño.

### ESC. 3 — EXT. CLARO DEL BOSQUE — CREPÚSCULO
Lumi se acerca despacio y se agacha a su altura. Bajo la hoja, una estrellita con carita: **Chispa**. Su luz es muy débil.

**LUMI** (suave): Hola… no tengas miedo. Me llamo Lumi.
**CHISPA** (bajito): Me caí… y estoy muy lejos de mi casa.
**PIXEL** (en voz baja): Bip… su luz baja cuando está triste.
**NUBA:** Tranquila. Te vamos a ayudar.
**BOMBO:** ¿Quieres una galleta? Tiene forma de estrella…
Chispa niega tímidamente con la cabeza.
**NUBA:** ¿Dónde está tu casa?
**CHISPA** (señalando arriba): Allí arriba… junto a la luna.
**LUMI:** ¡Vamos a devolverte al cielo!

### ESC. 4 — EXT. CLARO DEL BOSQUE — CREPÚSCULO
**BOMBO** (decidido): ¡Yo te lanzo! Uno, dos… ¡y tres!

Bombo la lanza hacia arriba muy suavemente. Chispa sube un poquito… y cae, ¡pof!, sobre la barriga blandita de Bombo. Chispa se ríe por primera vez y brilla un poco más.

**NUBA** (sorprendida): ¡Cuando se ríe, brilla más!
**PIXEL:** Dato curioso: si brilla mucho… ¡podrá volar!
**LUMI:** ¡Entonces vamos a hacerla feliz!

### ESC. 5 — CANCIÓN «BRILLA, CHISPA»
Nuba saca de su mochila una mantita lavanda y la arropa. Bombo hace caras graciosas. Pixel enciende luces suaves en su pantalla (corazones, estrellitas; sin parpadeos rápidos). Lumi canta. La luz de Chispa crece poco a poco.

### ESC. 6 — EXT. MONTAÑA DE LAS ESTRELLAS — NOCHE TEMPRANA
**CHISPA:** Ya brillo… pero el cielo está muy alto.
**LUMI:** ¡A la Montaña de las Estrellas! Desde allí está más cerca.

Montaje: suben por la escalera de nubes. Bombo se cansa y Nuba le da la mano; Pixel flota un poquito para empujar con suavidad. Llegan a la cima: el cielo todavía está lejos.

**LUMI:** ¿Cómo la subimos más alto?
**PIXEL** (la antena brilla suave): ¡Tengo una idea!

Junto a un árbol, Pixel ata una liana a una rama: un columpio.

**PIXEL:** Bip-bop: columpio de estrellas… ¡listo!
**NUBA** (contando): Uno… dos… y…
**TODOS:** ¡TRES!

Bombo empuja el columpio con cuidado. Chispa se balancea, sube, brilla con fuerza (cálida, sin destellos) y sale volando hacia el cielo.

### ESC. 7 — EXT. CIMA DE LA MONTAÑA — NOCHE
Chispa vuelve a su sitio entre las estrellas y dibuja con su estela una pequeña estrella-sonrisa.

**CHISPA** (desde lejos): ¡Gracias, amigos!
**TODOS** (saludando): ¡Adiós, Chispa!

Los cuatro, tumbados en la hierba, miran el cielo.

**BOMBO:** ¿Cuál es Chispa?
**NUBA:** La que más brilla.
**LUMI:** Cuando ayudamos juntos… todo brilla más.

Pixel apoya la cabeza en Bombo. Fundido. Outro.""",
 secciones=[
  dict(nombre="Intro de marca", escenario="Fondo crema", luz="Plana", trans_in="Corte", shots=[
   (4, "Gráfico", "Fija", "Intro de marca estándar", "Motivo sonoro", "—", "Logo vacío", "Logo + Lumi", "campanita"),
  ]),
  dict(nombre="ESC. 1 Colina al atardecer", escenario="Colina de hierba sobre el Pueblo de Lumi, con el bosque al fondo", luz="Atardecer naranja-lavanda, primeras estrellas, rim light cálido", trans_in="Fundido", shots=[
   (6, "Gran plano general", "Dolly in muy lento", "Los cuatro sentados en la hierba de espaldas a cámara mirando el cielo", "Música de ambiente suave (celesta)", "—", "Cielo naranja", "Primeras estrellas", "grillos suaves"),
   (5, "Plano medio conjunto", "Fija", "NUBA señala y cuenta estrellas", "NUBA: «Una… dos… tres…»", "Nuba: calma", "Brazo bajo", "Brazo señalando", "—"),
   (4, "Plano medio", "Fija", "BOMBO señala una estrella pequeña", "BOMBO: «¡Y esa pequeñita de allí!»", "Bombo: alegría", "Bombo mirando arriba", "Bombo señalando", "—"),
   (5, "Plano medio conjunto", "Fija", "BOMBO reparte galletas con forma de estrella; PIXEL las mira con curiosidad", "PIXEL: «Bip… ¿las estrellas se comen?» BOMBO: «¡Estas sí! ¡Jo-jo!»", "Bombo: alegría; Pixel: curiosidad", "Bombo con la bolsa", "Cada uno con una galleta", "risas"),
   (6, "Plano general cielo", "Fija", "Una estrellita se suelta y cae despacio con estela dorada suave hacia el bosque", "Música: arpa descendente", "—", "Estrella en el cielo", "Estrella bajando sobre el bosque", "glissando suave"),
   (5, "Plano medio", "Fija", "LUMI se pone de pie con las orejas arriba", "LUMI: «¡Una estrella se ha caído! ¡Vamos a descubrirlo!»", "Lumi: sorpresa→determinación", "Lumi sentado", "Lumi de pie señalando", "—"),
   (4, "Plano general", "Paneo", "Los cuatro corren colina abajo hacia el bosque", "Música de aventura suave", "Determinación", "Grupo arriba", "Grupo entrando en el bosque", "pasos"),
  ]),
  dict(nombre="ESC. 2 Bosque Musical", escenario="Bosque Musical: árboles con hojas-campanilla, setas-xilófono de colores, río que brilla", luz="Crepúsculo azul-violeta con luciérnagas cálidas y rayos de luz residuales", trans_in="Corte", shots=[
   (5, "Plano general", "Travelling siguiéndoles", "El grupo camina; las hojas-campanilla suenan cuando las rozan", "Ambiente musical del bosque", "Curiosidad", "Grupo entrando", "Grupo en el centro del bosque", "campanillas"),
   (5, "Plano detalle", "Picado", "Polvo dorado brillante en el suelo; NUBA agachada señala", "NUBA: «Mirad… ¡una pista!»", "Nuba: curiosidad", "Polvo dorado", "Nuba señalando", "—"),
   (6, "Plano general", "Travelling lateral", "El rastro de polvo dorado cruza un puentecito de madera sobre el río que suena como un arpa", "Música: arpa del río", "Curiosidad", "Grupo al inicio del puente", "Grupo al final del puente", "agua musical"),
   (5, "Primer plano", "Fija", "LUMI cierra los ojos y escucha; las campanillas suenan hacia la derecha", "LUMI: «Escuchad… las campanillas suenan por allí.»", "Lumi: concentración", "Orejas relajadas", "Orejas giradas a la derecha", "campanillas"),
   (6, "Plano medio", "Fija", "PIXEL escanea el suelo con un haz cian suave que barre de izquierda a derecha", "PIXEL: «Bip-bop… detecto… ¡luz de estrella! Por aquí.»", "Pixel: concentración→alegría", "Haz a la izquierda", "Haz a la derecha", "bips"),
   (4, "Plano medio", "Fija", "BOMBO pisa una seta-xilófono que suena", "*tin-ton-tan*", "Bombo: sorpresa", "Bombo con pie levantado", "Bombo sobresaltado", "xilófono"),
   (4, "Primer plano", "Fija", "BOMBO ríe rascándose la nuca", "BOMBO: «¡Uy! … ¡Pero no pasa nada!»", "Bombo: risa", "Bombo sorprendido", "Bombo riendo", "—"),
   (6, "Plano general", "Dolly in lento", "Al fondo, una hoja grande tiembla con un brillo débil debajo", "Música de misterio suave (pizzicato)", "Curiosidad", "Hoja lejana", "Hoja más cerca", "—"),
  ]),
  dict(nombre="ESC. 3 Encuentro con Chispa", escenario="Claro del bosque con una hoja grande", luz="Crepúsculo, la luz débil de Chispa ilumina desde abajo", trans_in="Corte", shots=[
   (5, "Plano medio", "Fija", "LUMI se acerca despacio y se agacha a la altura de la hoja", "(silencio musical)", "Lumi: empatía", "Lumi de pie", "Lumi agachado", "—"),
   (5, "Primer plano", "Fija", "Bajo la hoja: CHISPA pequeña, brillo muy débil, temblando", "LUMI (off): «Hola… no tengas miedo. Me llamo Lumi.»", "Chispa: miedo", "Hoja levantándose", "Chispa visible", "—"),
   (5, "Primer plano", "Fija", "CHISPA habla bajito", "CHISPA: «Me caí… y estoy muy lejos de mi casa.»", "Chispa: tristeza", "Chispa mirando abajo", "Chispa mirando a Lumi", "—"),
   (4, "Plano medio", "Fija", "PIXEL observa; su pantalla muestra un icono de batería baja suave", "PIXEL: «Bip… su luz baja cuando está triste.»", "Pixel: preocupación", "Pixel neutral", "Icono en pantalla", "bip suave"),
   (4, "Plano medio conjunto", "Fija", "NUBA se acerca con una sonrisa tranquila", "NUBA: «Tranquila. Te vamos a ayudar.»", "Nuba: calma", "Nuba detrás", "Nuba junto a Lumi", "—"),
   (6, "Plano medio", "Fija", "BOMBO ofrece a CHISPA una galleta-estrella; ella niega tímidamente con la cabeza", "BOMBO: «¿Quieres una galleta? Tiene forma de estrella…» (Chispa niega, tímida)", "Bombo: cariño; Chispa: timidez", "Bombo ofreciendo", "Chispa negando", "—"),
   (6, "Plano medio conjunto", "Fija", "NUBA pregunta; CHISPA señala hacia arriba", "NUBA: «¿Dónde está tu casa?» CHISPA: «Allí arriba… junto a la luna.»", "Nuba: dulzura; Chispa: nostalgia", "Chispa mirando a Nuba", "Chispa señalando el cielo", "—"),
   (4, "Plano medio", "Dolly in suave", "LUMI, decidido", "LUMI: «¡Vamos a devolverte al cielo!»", "Lumi: determinación", "Lumi agachado", "Lumi con el puño arriba", "—"),
  ]),
  dict(nombre="ESC. 4 Intento de Bombo", escenario="Claro del bosque", luz="Crepúsculo cálido", trans_in="Corte", shots=[
   (5, "Plano medio", "Fija", "BOMBO sostiene a CHISPA en sus manos", "BOMBO: «¡Yo te lanzo! Uno, dos… ¡y tres!»", "Bombo: determinación", "Bombo con Chispa", "Brazos arriba", "—"),
   (5, "Plano general", "Tilt up y down", "CHISPA sube un poquito y cae sobre la barriga blandita de BOMBO, ¡pof!", "*pof* (cómico)", "Sorpresa", "Chispa arriba", "Chispa en la barriga de Bombo", "boing"),
   (5, "Primer plano", "Fija", "CHISPA se ríe por primera vez y su brillo crece un poco", "CHISPA: risita", "Chispa: alegría", "Chispa con brillo débil", "Chispa con brillo mayor", "risita"),
   (4, "Plano medio", "Fija", "NUBA se da cuenta", "NUBA: «¡Cuando se ríe, brilla más!»", "Nuba: sorpresa", "Nuba mirando", "Nuba señalando", "—"),
   (4, "Plano medio", "Fija", "PIXEL con estrellita en pantalla", "PIXEL: «Dato curioso: si brilla mucho… ¡podrá volar!»", "Pixel: alegría", "Pixel neutral", "Estrella en pantalla", "bip"),
   (4, "Plano medio", "Fija", "LUMI anima al grupo", "LUMI: «¡Entonces vamos a hacerla feliz!»", "Lumi: alegría", "Lumi pensando", "Lumi sonriendo", "—"),
  ]),
  dict(nombre="ESC. 5 Canción «Brilla, Chispa»", escenario="Claro del bosque con luciérnagas", luz="Crepúsculo; el brillo de Chispa crece y calienta la escena", trans_in="Fundido corto", shots=[
   (8, "Plano medio", "Órbita lenta", "LUMI canta a CHISPA, sentado junto a ella", "LUMI: «No estás sola, estrellita, aquí estamos para ti,»", "Lumi: ternura", "Lumi de perfil", "Lumi en 3/4", "—"),
   (6, "Plano medio", "Fija", "NUBA saca una mantita lavanda de su mochila y arropa a CHISPA", "NUBA: «una manta calentita,»", "Nuba: ternura", "Mochila cerrada", "Chispa arropada", "—"),
   (6, "Plano medio", "Fija", "BOMBO hace caras graciosas; CHISPA ríe", "BOMBO: «una risa (¡jo-jo!)… ¡así!»", "Bombo: payaso; Chispa: risa", "Bombo neutral", "Bombo con mofletes hinchados", "risas"),
   (6, "Plano medio", "Fija", "La pantalla de PIXEL muestra corazones y estrellitas que aparecen suaves (sin parpadeo)", "PIXEL: «luces suaves, bip-bip-bop,»", "Pixel: alegría", "Pantalla neutral", "Pantalla con corazones", "bips musicales"),
   (7, "Plano medio", "Órbita lenta", "CHISPA empieza a balancearse al ritmo de la música sobre la mano de LUMI", "(instrumental: celesta)", "Chispa: alegría", "Chispa quieta", "Chispa balanceándose", "—"),
   (12, "Plano general", "Dolly out lento", "Los cuatro alrededor de CHISPA, cuyo brillo crece hasta iluminar el claro con luz dorada", "TODOS: «¡Brilla, Chispa, brilla ya, con amigos a tu lado el miedo se irá!»", "Todos: alegría", "Chispa brillando poco", "Claro iluminado en dorado", "—"),
  ]),
  dict(nombre="ESC. 6 Montaña de las Estrellas", escenario="Montaña lavanda con escalera de nubes y un árbol solitario en la cima", luz="Noche temprana azul con estrellas; Chispa como fuente de luz cálida", trans_in="Fundido encadenado (1 s)", shots=[
   (5, "Plano medio", "Fija", "CHISPA mira al cielo, preocupada", "CHISPA: «Ya brillo… pero el cielo está muy alto.»", "Chispa: duda", "Chispa mirando abajo", "Chispa mirando arriba", "—"),
   (4, "Plano medio", "Fija", "LUMI señala la montaña", "LUMI: «¡A la Montaña de las Estrellas! Desde allí está más cerca.»", "Lumi: determinación", "Lumi neutral", "Lumi señalando", "—"),
   (8, "Plano general", "Travelling ascendente", "Montaje: suben por la escalera de nubes", "Música de subida (ukelele + cuerdas)", "Esfuerzo alegre", "Base de la escalera", "Mitad de la escalera", "pasos blanditos"),
   (5, "Plano medio", "Fija", "BOMBO se cansa; NUBA le da la mano", "(música)", "Bombo: cansancio→sonrisa", "Bombo parado", "De la mano", "—"),
   (6, "Plano general", "Picado desde arriba de la escalera", "PIXEL flota un poquito y empuja suavemente la mochila de NUBA; todos llegan a la cima", "(música)", "Esfuerzo alegre", "Grupo en el último tramo", "Grupo en la cima", "bips"),
   (6, "Plano medio conjunto", "Fija", "En la cima, LUMI mira el cielo; todavía está lejos", "LUMI: «¿Cómo la subimos más alto?» PIXEL (antena brillando suave): «¡Tengo una idea!»", "Lumi: duda; Pixel: idea", "Lumi mirando arriba", "Pixel con la antena iluminada", "bip"),
   (6, "Plano medio", "Fija", "En la cima, PIXEL ata una liana a una rama: un columpio", "PIXEL: «Bip-bop: columpio de estrellas… ¡listo!»", "Pixel: orgullo", "Rama sin columpio", "Columpio listo", "bip"),
   (5, "Plano medio conjunto", "Fija", "CHISPA en el columpio; NUBA cuenta", "NUBA: «Uno… dos… y…» TODOS: «¡TRES!»", "Emoción", "Chispa sentada", "Todos con los brazos arriba", "—"),
   (8, "Plano general", "Tilt up siguiendo a Chispa", "BOMBO empuja con cuidado; CHISPA se balancea, brilla con fuerza (cálida) y sale volando hacia el cielo", "Música: crescendo suave", "Asombro", "Columpio atrás", "Chispa en el cielo", "whoosh suave"),
  ]),
  dict(nombre="ESC. 7 Final en la cima", escenario="Cima de la montaña, cielo estrellado", luz="Noche azul, luz de luna suave", trans_in="Corte", shots=[
   (6, "Gran plano general cielo", "Fija", "CHISPA vuelve a su sitio y dibuja con su estela una estrella-sonrisa", "CHISPA (lejos): «¡Gracias, amigos!»", "—", "Chispa subiendo", "Estrella-sonrisa en el cielo", "campanita"),
   (6, "Plano general", "Fija", "Los cuatro se despiden con la mano mirando al cielo", "TODOS: «¡Adiós, Chispa!»", "Alegría", "Brazos abajo", "Despidiéndose", "—"),
   (6, "Plano cenital suave", "Fija", "Los cuatro tumbados en la hierba mirando el cielo", "BOMBO: «¿Cuál es Chispa?» NUBA: «La que más brilla.»", "Calma", "Ojos abiertos", "Sonrisas", "grillos"),
   (6, "Plano medio", "Dolly in muy lento", "LUMI sonríe mirando el cielo", "LUMI: «Cuando ayudamos juntos… todo brilla más.»", "Lumi: ternura", "Lumi mirando arriba", "Lumi cerrando los ojos con una sonrisa", "—"),
   (5, "Plano medio", "Fija", "PIXEL apoya la cabeza en BOMBO; fundido", "Música final", "Cariño", "Pixel junto a Bombo", "Cabeza apoyada", "—"),
  ]),
  dict(nombre="Outro de marca", escenario="Fondo crema", luz="Plana", trans_in="Fundido", shots=[
   (8, "Gráfico", "Fija", "Despedida de los cuatro amigos", "Motivo sonoro", "Alegría", "Vacío", "Despedida", "campanita"),
  ]),
 ],
)

# =====================================================================================
PILOTS[3] = dict(
 codigo="LF_DRM_001", titulo="Lumi y el tren de los sueños", coleccion="LUMI DREAMS", objetivo_dur="≈10:00",
 resumen="Lumi no se puede dormir. Un tren de luz suave aparece junto a su ventana y le invita a un viaje lento por nubes luminosas, un lago de estrellas y el Planeta de los Sueños, antes de devolverle a su cama.",
 literario="""*Narración pausada (≈ 95 palabras/minuto), voz cálida, sin cambios bruscos de volumen. Los silencios marcados (…) duran entre 2 y 4 segundos.*

**[0:00–0:06] Intro DREAMS** (versión nana del motivo).

**ESC. 1 — INT. HABITACIÓN DE LUMI — NOCHE**
NARRADORA: En el Valle Luminoso, la noche ya había llegado. … Las flores se habían cerrado, el río cantaba bajito… y todas las casitas tenían la luz apagada. … Bueno, *casi* todas. … En la casita del tejado naranja, un zorrito llamado Lumi seguía con los ojos muy abiertos. … Había jugado mucho, había reído mucho… y ahora, su cabecita no quería parar.
LUMI (susurrando): No puedo dormir…
NARRADORA: Lumi miró por la ventana. … Y entonces, a lo lejos, vio una lucecita. … Una lucecita que se acercaba despacio, despacio… haciendo un sonido muy suave: *chuuu… chuuu…*

**ESC. 2 — EXT. VENTANA / TREN DE LOS SUEÑOS**
NARRADORA: Era un tren. … Pero no un tren cualquiera. … Sus vagones eran de luz, del color de la luna, y en lugar de humo, su chimenea soltaba pequeñas nubes con forma de estrella. … El tren se detuvo junto a la ventana… y una puertecita se abrió sola.
LUMI (susurrando): ¿Puedo subir?
NARRADORA: El tren respondió con un *chuuu* muy bajito… que quería decir: «sí». … Lumi se puso su pañuelo turquesa, cogió su mantita… y subió. … Dentro había un asiento blandito, como una nube. … Lumi se sentó… y el tren empezó a moverse. … Despacito.

**ESC. 3 — EXT. CIELO / REINO DE LAS NUBES**
NARRADORA: El tren subió por encima de los tejados… por encima de los árboles… y entró en el Reino de las Nubes. … Las nubes eran grandes y suaves, como almohadas. … Algunas tenían formas. … Una parecía un conejito… —«como Nuba», pensó Lumi—. … Otra parecía un osito redondo… —«como Bombo»—. … Y otra tenía una antenita… —«como Pixel»—. … Lumi sonrió. … Sus amigos estaban durmiendo. … Y él también se sentía un poquito más tranquilo.
NARRADORA: Vamos a respirar como las nubes. … Tomamos aire despacio… (4 s) … y lo soltamos despacio… (4 s). … Otra vez. … Tomamos aire… (4 s) … y lo soltamos… (4 s).

**ESC. 4 — EXT. LAGO DE ESTRELLAS**
NARRADORA: El tren bajó suavemente hasta un lago muy quieto. … En el agua se reflejaban todas las estrellas del cielo. … Las estrellas, desde allí, parecían peces de luz que nadaban muy despacio. … Una de ellas, pequeñita, saludó a Lumi con un brillo suave. … Era Chispa, su amiga la estrellita. … Chispa no dijo nada. … Solo brilló, despacito, como diciendo: «buenas noches, Lumi». … Y Lumi, desde la ventana del tren, susurró:
LUMI (susurrando): Buenas noches, Chispa.

**ESC. 5 — EXT. PLANETA DE LOS SUEÑOS**
NARRADORA: Y el tren siguió… hasta llegar a un pequeño planeta azul, hecho de nubes y de flores-lámpara que daban una luz tibia, como la de una vela. … Era el Planeta de los Sueños. … Allí todo iba despacio. … Las flores se mecían… el viento cantaba bajito… y había un columpio colgado de la luna. … Lumi bajó del tren y se sentó en el columpio. … Adelante… y atrás. … Adelante… y atrás. … Con cada balanceo, sus ojitos pesaban un poquito más. … Sus orejas grandes se relajaron. … Su cola esponjosa se enroscó como una mantita.
*(Canción «El mundo de los sueños», 3:40, con imágenes del planeta.)*

**ESC. 6 — EXT. CIELO / REGRESO**
NARRADORA: Cuando la canción terminó, el tren hizo *chuuu*, muy bajito. … Era hora de volver. … Lumi subió, se tapó con su mantita… y el tren bajó despacio, entre las nubes, por encima del bosque dormido… hasta llegar a la ventana de su casa.

**ESC. 7 — INT. HABITACIÓN DE LUMI**
NARRADORA: Lumi se metió en su camita. … Afuera, la lucecita del tren se alejaba… cada vez más pequeña… hasta convertirse en una estrella más. … Lumi bostezó. … Sus ojos se cerraron. … Y en el Valle Luminoso… todo quedó en silencio. … Buenas noches, Lumi. … Buenas noches a ti también.

**[Final]** Música instrumental decreciente durante 40 s sobre una imagen fija de la casa bajo las estrellas. Sin outro animado (el canal DREAMS termina en calma; logotipo pequeño en tono noche durante 5 s).""",
 secciones=[
  dict(nombre="Intro DREAMS", escenario="Fondo azul noche", luz="Muy suave", trans_in="Desde negro (2 s)", shots=[
   (6, "Gráfico", "Fija", "Versión nocturna de la intro: estrella lenta sobre logotipo oscuro", "Motivo en caja de música", "—", "Fondo noche", "Logotipo oscuro con estrella", "—"),
  ]),
  dict(nombre="ESC. 1 Habitación", escenario="Habitación de Lumi: cama redonda con edredón turquesa, ventana redonda con luna, juguetes de madera, lamparita en forma de seta", luz="Noche, luz de luna fría por la ventana + lamparita cálida 2700 K", trans_in="Fundido 2 s", shots=[
   (16, "Gran plano general", "Dolly in muy lento", "Valle Luminoso de noche: casitas con luces apagadas, río brillante", "NARRADORA: «En el Valle Luminoso, la noche ya había llegado… las casitas tenían la luz apagada.»", "—", "Valle lejano", "Valle algo más cerca", "río suave, grillos"),
   (12, "Plano general", "Dolly in lento", "La casita del tejado naranja con una ventana encendida", "«Bueno, casi todas… un zorrito llamado Lumi seguía con los ojos muy abiertos.»", "—", "Casita lejana", "Ventana más cerca", "—"),
   (14, "Plano medio", "Fija", "LUMI en la cama con los ojos abiertos mirando al techo", "«Había jugado mucho, había reído mucho… y ahora, su cabecita no quería parar.» LUMI: «No puedo dormir…»", "Lumi: inquieto suave", "Lumi tumbado", "Lumi girando la cabeza a la ventana", "—"),
   (14, "Plano medio desde detrás", "Fija", "LUMI mira por la ventana; a lo lejos, una lucecita se acerca", "«Lumi miró por la ventana… una lucecita que se acercaba despacio… chuuu… chuuu…»", "Lumi: curiosidad", "Cielo con luz lejana", "Luz más cerca", "chuuu muy suave"),
  ]),
  dict(nombre="ESC. 2 Tren de los sueños", escenario="Exterior de la ventana; tren de vagones translúcidos color luna con chimenea que suelta nubecitas en forma de estrella", luz="Luz de luna y resplandor suave del tren", trans_in="Fundido encadenado 1,5 s", shots=[
   (16, "Plano general", "Fija", "El tren de luz se detiene junto a la ventana", "«Era un tren… sus vagones eran de luz… su chimenea soltaba pequeñas nubes con forma de estrella.»", "—", "Tren entrando", "Tren detenido", "chuuu suave"),
   (10, "Plano medio", "Fija", "Se abre una puertecita; LUMI asoma", "«…y una puertecita se abrió sola.» LUMI: «¿Puedo subir?»", "Lumi: ilusión", "Puerta cerrada", "Puerta abierta, Lumi asomado", "—"),
   (16, "Plano medio", "Fija", "LUMI se pone el pañuelo, coge su mantita y sube", "«El tren respondió con un chuuu… Lumi se puso su pañuelo turquesa, cogió su mantita… y subió.»", "Lumi: calma", "Lumi en la cama", "Lumi en la puerta del tren", "—"),
   (12, "Plano medio interior", "Fija", "LUMI sentado en un asiento blandito como una nube; el tren arranca", "«Dentro había un asiento blandito… Despacito.»", "Lumi: calma", "Lumi sentándose", "Lumi sentado, paisaje moviéndose", "traqueteo muy suave"),
  ]),
  dict(nombre="ESC. 3 Reino de las Nubes", escenario="Reino de las Nubes de noche: nubes enormes y suaves iluminadas por la luna", luz="Azul lavanda, bordes plateados", trans_in="Fundido encadenado 2 s", shots=[
   (14, "Gran plano general", "Travelling lateral lento", "El tren sube por encima de los tejados y los árboles y entra entre nubes", "«El tren subió por encima de los tejados… y entró en el Reino de las Nubes.»", "—", "Pueblo abajo", "Nubes alrededor", "viento suave"),
   (14, "Plano general", "Travelling lateral lento", "Nube con forma de conejito y nube con forma de osito redondo", "«Una parecía un conejito… como Nuba… otra parecía un osito redondo… como Bombo.»", "—", "Nube conejito", "Nube osito", "—"),
   (12, "Plano medio interior", "Fija", "LUMI sonríe mirando una nube con antena", "«Y otra tenía una antenita… como Pixel. Lumi sonrió…»", "Lumi: ternura", "Lumi mirando", "Lumi sonriendo", "—"),
   (36, "Plano general", "Fija; nubes que se expanden y contraen al ritmo de la respiración (4 s / 4 s)", "Respiración guiada: una nube grande se hincha y se deshincha muy despacio", "«Vamos a respirar como las nubes. Tomamos aire despacio… y lo soltamos despacio…» (×2)", "—", "Nube pequeña", "Nube grande (ciclo)", "pad suave"),
  ]),
  dict(nombre="ESC. 4 Lago de estrellas", escenario="Lago perfectamente quieto que refleja el cielo estrellado, orillas con juncos redondeados", luz="Noche azul profunda, reflejos plateados", trans_in="Fundido encadenado 2 s", shots=[
   (16, "Gran plano general", "Descenso lento", "El tren baja suavemente hasta la orilla del lago", "«El tren bajó suavemente hasta un lago muy quieto… se reflejaban todas las estrellas.»", "—", "Tren en lo alto", "Tren en la orilla", "agua muy suave"),
   (14, "Plano general", "Fija", "Reflejos de estrellas en el agua que se mueven como peces de luz", "«…parecían peces de luz que nadaban muy despacio.»", "—", "Reflejos quietos", "Reflejos desplazados", "—"),
   (16, "Plano medio", "Fija", "CHISPA, pequeñita, brilla suave en el reflejo; LUMI en la ventana del tren", "«Era Chispa… Solo brilló, despacito… buenas noches, Lumi.» LUMI: «Buenas noches, Chispa.»", "Lumi: ternura", "Chispa tenue", "Chispa algo más brillante (lento)", "campanita lejana"),
  ]),
  dict(nombre="ESC. 5 Planeta de los Sueños + canción", escenario="Pequeño planeta azul de nubes con flores-lámpara de luz tibia y un columpio colgado de una luna creciente", luz="Azul noche + puntos cálidos de flores-lámpara", trans_in="Fundido encadenado 2 s", shots=[
   (16, "Gran plano general", "Aproximación lenta", "El tren llega al Planeta de los Sueños", "«Y el tren siguió… hasta llegar a un pequeño planeta azul… Era el Planeta de los Sueños.»", "—", "Planeta pequeño", "Planeta grande", "—"),
   (14, "Plano general", "Fija", "Flores-lámpara que se mecen y el columpio colgado de la luna", "«Allí todo iba despacio… y había un columpio colgado de la luna.»", "—", "Flores", "Flores meciéndose", "viento suave"),
   (20, "Plano medio", "Fija", "LUMI se sienta en el columpio: adelante… y atrás", "«Lumi bajó del tren y se sentó en el columpio. Adelante… y atrás…»", "Lumi: calma→sueño", "Lumi subiendo al columpio", "Lumi balanceándose", "—"),
   (14, "Primer plano", "Fija", "Ojos de LUMI que pesan; orejas que se relajan; la cola se enrosca", "«…sus ojitos pesaban un poquito más… Su cola esponjosa se enroscó como una mantita.»", "Lumi: sueño", "Ojos abiertos", "Ojos entrecerrados", "—"),
   (55, "Secuencia de 5 planos de 11 s", "Movimientos muy lentos", "Canción parte 1: estanques de estrellas, flores-lámpara, nubes", "Canción «El mundo de los sueños» (estrofas 1–2)", "—", "Ver nota de montaje", "—", "—"),
   (55, "Secuencia de 5 planos de 11 s", "Movimientos muy lentos", "Canción parte 2: Lumi en el columpio a contraluz de la luna; panorámicas", "Canción (tarareo + estrofa 3)", "—", "—", "—", "—"),
   (110, "Secuencia de 6 planos de ≈18 s", "Casi fija", "Canción final + instrumental: el planeta de lejos, estrellas, columpio quieto", "Canción (final) + instrumental", "—", "—", "—", "—"),
  ]),
  dict(nombre="ESC. 6 Regreso", escenario="Cielo nocturno sobre el Bosque Musical dormido", luz="Azul profundo, luna", trans_in="Fundido encadenado 2 s", shots=[
   (14, "Plano medio interior", "Fija", "LUMI sube al tren y se tapa con su mantita", "«Cuando la canción terminó, el tren hizo chuuu… Era hora de volver.»", "Lumi: sueño", "Lumi junto al tren", "Lumi tapado", "chuuu muy suave"),
   (16, "Gran plano general", "Travelling descendente lento", "El tren baja entre nubes por encima del bosque dormido", "«…el tren bajó despacio, entre las nubes, por encima del bosque dormido… hasta la ventana de su casa.»", "—", "Tren entre nubes", "Tren junto a la casa", "—"),
  ]),
  dict(nombre="ESC. 7 Habitación — final", escenario="Habitación de Lumi", luz="Luna + lamparita que se atenúa", trans_in="Fundido encadenado 2 s", shots=[
   (14, "Plano medio", "Fija", "LUMI se mete en la cama; la luz del tren se aleja por la ventana hasta convertirse en estrella", "«Lumi se metió en su camita… hasta convertirse en una estrella más.»", "Lumi: sueño", "Lumi entrando en la cama", "Lumi tapado, estrella en la ventana", "—"),
   (14, "Primer plano", "Dolly out muy lento", "LUMI bosteza y cierra los ojos", "«Lumi bostezó. Sus ojos se cerraron…»", "Lumi: dormido", "Bostezo", "Ojos cerrados", "—"),
   (14, "Gran plano general", "Dolly out lento", "La casita bajo las estrellas; la ventana se apaga suavemente", "«Y en el Valle Luminoso… todo quedó en silencio. Buenas noches, Lumi. Buenas noches a ti también.»", "—", "Casita con ventana encendida", "Casita con ventana apagada", "—"),
   (45, "Plano fijo", "Fija", "Imagen fija del valle dormido; logotipo pequeño nocturno los últimos 5 s", "Instrumental decreciente hasta silencio", "—", "Valle dormido", "Igual + logotipo", "—"),
  ]),
 ],
)
