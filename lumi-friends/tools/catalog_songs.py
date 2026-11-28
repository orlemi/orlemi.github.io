# -*- coding: utf-8 -*-
"""Catálogo de las 20 canciones originales de LUMI & FRIENDS (fuente única de verdad).
Letras y música escritas para este proyecto. Las progresiones armónicas son combinaciones
estándar (no protegibles por sí mismas); la originalidad está en melodía, letra, ritmo y arreglo.
"""

SONGS = [
 dict(n=1, titulo="El mundo de Lumi", col="MUSIC", tema="presentación / amistad",
  concepto="Canción-himno que presenta a los cuatro amigos y el Valle Luminoso. Sirve de tráiler del canal.",
  tempo=112, tono="Do mayor", compas="4/4", progresion="I–V/7–vi–IV · estribillo: IV–V–iii–vi–ii–V–I",
  instrumentos="ukelele, glockenspiel, bajo acústico, batería suave con escobillas, palmas",
  melodia="Verso en notas repetidas (Mi–Mi–Sol–Mi) que sube por grado; estribillo con salto de 6ª ascendente en «¡Lu-mi!» y descenso escalonado. Rango Do4–Re5.",
  voz="Voz infantil cálida (Lumi) + coro de 3 voces infantiles", coros="«¡Hey!» en el tiempo 4 del estribillo",
  duracion="2:50", sfx="campanita de estrella, silbato del Tren de los Colores (motivo de 3 notas)",
  estructura="Intro (motivo) · V1 · Pre · E · V2 · Pre · E · Puente (presentaciones) · E final ×2 · Coda",
  letra="""[Verso 1 — Lumi]
Cuando sale el sol por la colina
y la fuente brilla en la plaza,
abro mis orejas, muevo la cola,
¡hay un mundo nuevo junto a mi casa!

[Pre-estribillo]
Un, dos, tres… ¿quién viene a jugar?

[Estribillo — todos]
¡Este es el mundo de Lumi!
Música, magia y aventura,
si damos la mano a un amigo
cualquier camino se ilumina.
¡Este es el mundo de Lumi! (¡Hey!)

[Verso 2]
Nuba lleva pistas en su mochila,
Bombo trae risas y un abrazo,
Pixel hace «bip» cuando algo brilla,
¡y juntos vamos paso a paso!

[Puente — presentaciones]
Soy Nuba, miro con atención…
Soy Bombo, ¡y bailo un montón!
Soy Pixel, ¡bip-bop, dato curioso!
Y yo soy Lumi… ¡qué día tan precioso!

[Estribillo final ×2]""",
  storyboard="Amanecer en el Pueblo → Lumi despierta y sale corriendo → recoge a cada amigo en su casa (Nuba-Biblioteca, Bombo-hamaca, Pixel-Taller) → suben al Tren de los Colores → vista aérea del mapa → foto de grupo.",
  movimientos="Saludos de presentación; en el estribillo, todos dan la mano en cadena y balancean los brazos.",
  prompt="Upbeat cheerful children's pop song, 112 BPM, C major, ukulele strums, glockenspiel melody, soft brushed drums, handclaps, warm child-like lead vocal, small kids choir on the chorus, friendly and bright, simple singable melody, clean mix, no harsh sounds",
 ),
 dict(n=2, titulo="El baile de los dinosaurios", col="MUSIC", tema="dinosaurios / movimiento",
  concepto="Los amigos descubren el Valle de los Dinosaurios y aprenden un paso de baile de cada dinosaurio bebé.",
  tempo=118, tono="Fa mayor", compas="4/4", progresion="I–IV–I–V · estribillo: I–vi–IV–V · puente: ii–V–iii–vi–IV–V",
  instrumentos="marimba, tuba de juguete (pasos), tambores de piel suaves, ukelele, flauta de pan, palmas",
  melodia="Verso con ritmo de corcheas y respuesta de tuba («pum-pum») tras cada frase; estribillo con arpegio ascendente Fa–La–Do–Fa en «¡dino, dino!» y nota larga en «¡baila!». Rango Do4–Re5.",
  voz="Lumi (principal), coro infantil; Pixel recita los nombres de los pasos", coros="«¡Pum, pum!» de respuesta",
  duracion="3:05", sfx="pasos de dinosaurio suaves (bombo grave filtrado ≤ −12 dB), rugidito tierno, hojas de helecho",
  estructura="Intro · V1 · E · Paso 1 (Trici) · E · Paso 2 (Lonchi) · E · Paso 3 (Ptera) · Puente (todos juntos) · E final · Coda",
  letra="(Letra completa en 10-guiones-storyboards/piloto-1-el-baile-de-los-dinosaurios.md)",
  storyboard="Ver guion técnico del Piloto 1.",
  movimientos="Trici: pisotón lado-lado; Lonchi: cuello largo, estirarse de puntillas; Ptera: brazos-alas y giro lento.",
  prompt="Playful children's dance song about friendly baby dinosaurs, 118 BPM, F major, marimba and toy tuba bass answering each line, soft hand drums, ukulele, pan flute accents, warm child-like lead vocal, kids choir call-and-response 'pum pum', joyful, gentle dynamics, no loud booms",
 ),
 dict(n=3, titulo="Los colores del arcoíris", col="MUSIC", tema="colores",
  concepto="Tras la lluvia, el arcoíris pierde sus colores y los amigos los encuentran en objetos del valle.",
  tempo=100, tono="Sol mayor", compas="4/4", progresion="I–iii–IV–I · estribillo: IV–I–V–vi–IV–V–I",
  instrumentos="piano de juguete, guitarra acústica, vibráfono, cuerdas pizzicato",
  melodia="Una frase por color que sube un grado cada vez (escala ascendente = arcoíris). Rango Re4–Mi5.",
  voz="Nuba (principal), Lumi en armonía", coros="nombre de cada color en eco",
  duracion="2:45", sfx="gotas de lluvia suaves, «tin» de color al encontrarlo",
  estructura="Intro · V (rojo, naranja) · E · V (amarillo, verde) · E · V (azul, añil, violeta) · E final",
  letra="""[Intro]
Plic, plic, la lluvia ya paró…
¿y el arcoíris? ¡Se destiñó!

[Verso 1]
Rojo, rojo, la fresa del jardín,
naranja, naranja, ¡la cola de Lumi, sí!

[Estribillo]
Colores, colores, volved a brillar,
uno tras otro vamos a contar,
rojo, naranja, amarillo y verde,
azul, añil, violeta… ¡nadie se pierde!

[Verso 2]
Amarillo, amarillo, el peto de Bombo,
verde, verde, la hoja de un hongo.

[Verso 3]
Azul, azul, el río al pasar,
añil, añil, la noche al llegar,
violeta, violeta, la flor de la colina…
¡el arcoíris ya se ilumina!

[Estribillo final]""",
  storyboard="Charcos tras la lluvia → arcoíris gris → cada amigo toca un objeto del color y una línea de color sube al cielo → arcoíris completo y tobogán.",
  movimientos="Señalar el objeto, dibujar un arco en el aire con el brazo.",
  prompt="Gentle educational children's song about rainbow colors, 100 BPM, G major, toy piano, acoustic guitar, vibraphone, pizzicato strings, soft female child-like vocal, echo backing vocals naming each color, ascending melody, sweet and calm",
 ),
 dict(n=4, titulo="El tren de los números", col="MUSIC", tema="números 1–10",
  concepto="La maquinista Tula necesita pasajeros: en cada vagón sube un número de animales.",
  tempo=124, tono="Re mayor", compas="2/4", progresion="I–V–I–V · estribillo: I–IV–V–I",
  instrumentos="silbato musical, contrabajo, caja con escobillas (ritmo de tren), acordeón suave",
  melodia="Ritmo de tren constante; cada número es una nota más aguda (Re4…Fa#5). Estribillo con el «chu-chu» en terceras.",
  voz="Pixel cuenta, todos cantan", coros="«¡chu-chu!»",
  duracion="3:10", sfx="traqueteo suave, silbato de 3 notas",
  estructura="Intro · 1–3 · E · 4–6 · E · 7–9 · E · 10 · E final + cuenta atrás lenta",
  letra="""[Intro]
¡Chu-chu! Sube al tren, sube ya,
la tortuga Tula nos va a llevar.

[Versos]
Uno, un ratón con sombrero,
dos, dos patos, ¡qué compañeros!
Tres, tres ranas saltarinas…
[Estribillo]
¡El tren de los números, chu-chu!
Cuenta conmigo, cuéntalo tú,
vagón a vagón, uno, dos, tres,
¡cuántos amigos van otra vez!
[Versos]
Cuatro ardillas con bellotas,
cinco peces en sus gotas,
seis abejas zumbadoras…
Siete ovejas soñadoras,
ocho estrellas pequeñitas,
nueve flores amarillitas…
¡Y diez! ¡Diez amigos en el tren!
[Final hablado — Pixel]
Bip-bop: ¡diez vagones, diez colores! ¿Contamos al revés? Diez, nueve, ocho…""",
  storyboard="Estación del pueblo → cada vagón se llena (números grandes 3D redondeados aparecen junto al vagón) → el tren recorre el valle → cuenta atrás al llegar.",
  movimientos="Brazos de tren (círculos laterales), mostrar con los dedos (manoplas: el número aparece en pantalla).",
  prompt="Children's counting song 1 to 10, train rhythm, 124 BPM, D major, brushed snare chugging, upright bass, soft accordion, train whistle motif, friendly robot-ish child narrator counting, kids choir 'choo choo', clear and slow enough to count along",
 ),
 dict(n=5, titulo="Animales del bosque", col="MUSIC", tema="animales / sonidos",
  concepto="Un juego de adivinanzas: se oye un sonido en el Bosque Musical y aparece el animal.",
  tempo=96, tono="La mayor", compas="6/8", progresion="I–IV–I–V · estribillo: vi–IV–I–V",
  instrumentos="flauta dulce, arpa, contrabajo con arco suave, maracas de semillas",
  melodia="Pregunta (subida) – respuesta (bajada) en compás de 6/8 que mece. Rango Mi4–Do#5.",
  voz="Nuba pregunta, Lumi responde", coros="el sonido del animal",
  duracion="3:00", sfx="búho, pájaro carpintero, ardilla, ciervo (berrea suave), erizo (resoplido)",
  estructura="Intro · Adivinanza ×5 con E entre ellas · E final",
  letra="""[Estribillo]
En el bosque musical, ¿quién está, quién está?
Escucha bien, escucha bien… ¿quién será?

[Adivinanza 1]
Tiene plumas y ojos grandes, de noche suele mirar…
—¡Uh-uh! ¡Es el búho! ¡Don Plumón quiere cantar!
[Adivinanza 2]
Toc, toc, toc, llama al tronco sin parar…
—¡Es el pájaro carpintero, que nos quiere saludar!
[Adivinanza 3]
Cola grande, salta y salta, guarda bellotas sin parar…
—¡Es la ardilla! ¡Qué rapidez para trepar!
[Adivinanza 4]
Patas largas, paso suave, bebe en el río al pasar…
—¡Es el ciervo! ¡Qué elegante es al andar!
[Adivinanza 5]
Bolita de pinchitos, sniff, sniff, quiere jugar…
—¡Es el erizo! ¡Despacito lo vamos a saludar!
[Estribillo final]""",
  storyboard="Plano subjetivo entre árboles → sonido → los amigos escuchan (orejas de Nuba se juntan) → revelación lenta del animal (sin sustos) → saludo.",
  movimientos="Mano en la oreja para escuchar; imitar a cada animal.",
  prompt="Soft children's guessing song about forest animals, 6/8 swaying feel, 96 BPM, A major, recorder flute, harp, bowed upright bass, seed shakers, gentle call and response between two child-like voices, nature ambience, calm and curious",
 ),
 dict(n=6, titulo="La aventura de los planetas", col="MUSIC", tema="sistema solar",
  concepto="El Tren de los Colores se convierte en nave y visita los planetas en orden.",
  tempo=104, tono="Mi bemol mayor", compas="4/4", progresion="I–vi–ii–V · estribillo: IV–V–I–vi–IV–V–I",
  instrumentos="sintetizador pad cálido, celesta, bajo eléctrico suave, batería electrónica ligera",
  melodia="Cada planeta con una frase de 2 compases; estribillo «¡despegamos!» con escalera ascendente de 5 notas.",
  voz="Pixel (datos), Lumi (principal)", coros="cuenta «tres, dos, uno»",
  duracion="3:30", sfx="despegue suave (whoosh filtrado), bips de Pixel",
  estructura="Intro (cuenta) · E · Mercurio-Venus · Tierra-Marte · E · Júpiter-Saturno · Urano-Neptuno · E final",
  letra="""[Intro]
Tres, dos, uno… ¡despegamos!

[Estribillo]
Vamos de viaje, vamos al espacio,
planeta a planeta, despacio, despacio,
alrededor del Sol giramos sin parar…
¡ocho planetas vamos a visitar!

[Versos]
Mercurio, el pequeño, corre cerca del Sol,
Venus brilla tanto, ¡qué calor, qué calor!
La Tierra es nuestra casa, azul y verde está,
Marte es rojo y tiene polvo por acá.
(Estribillo)
Júpiter, el gigante, tiene una mancha al girar,
Saturno lleva anillos, ¡qué bonito al mirar!
Urano rueda tumbado, Neptuno azul está…
¡y vuelta a la Tierra, que la cena ya está!""",
  storyboard="Tren → transformación en nave (alas de vagón) → planetas grandes y redondos, estilizados y sin rostro (para no confundir datos con fantasía) → regreso al atardecer.",
  movimientos="Girar sobre sí mismos (rotación), brazos de cohete.",
  prompt="Dreamy upbeat children's space song, 104 BPM, E-flat major, warm synth pads, celesta, soft electric bass, light electronic drums, child-like lead vocal with a gentle friendly robot narrator, countdown intro, wonder and curiosity",
 ),
 dict(n=7, titulo="Vamos a lavarnos los dientes", col="MUSIC", tema="higiene / rutina",
  concepto="Canción-rutina de 2 minutos (el tiempo recomendado de cepillado) con Bombo, que se ha comido una tortita de miel.",
  tempo=108, tono="Sol mayor", compas="4/4", progresion="I–IV–V–I constante (estable para rutina)",
  instrumentos="ukelele, marimba, shaker (sonido de cepillo), palmas",
  melodia="Instrucciones claras en notas repetidas; estribillo con «ras-ras-ras» rítmico. Rango Re4–Re5.",
  voz="Lumi + Bombo", coros="«¡ras, ras, ras!»",
  duracion="2:15", sfx="agua del grifo breve, cepillo (shaker)",
  estructura="Intro · Arriba · Abajo · Delante · Detrás · Lengua · Enjuagar · Final (sonrisa)",
  letra="""[Intro]
Bombo comió una tortita de miel…
¡vamos a lavarnos los dientes con él!

[Estribillo]
Ras, ras, ras, cepillito a bailar,
arriba y abajo, sin parar,
dientes contentos, sonrisa brillante,
¡ras, ras, ras, y adelante!

[Partes]
Primero los de arriba, despacito, en circulitos…
Ahora los de abajo, que también quieren cepillito…
Por delante, una sonrisa, ¡ii! así…
por detrás, donde se esconde la miel, ¡sí, sí!
La lengua también, un poquito, ¡qué cosquillas!
Ahora agua y fuera… ¡qué limpias tus encías!
[Final]
¡Muéstrame tu sonrisa! ¡Clin!""",
  storyboard="Casa de Bombo, baño redondo → espejo con los dos amigos → cepillado por zonas (iconos simples) → sonrisa con brillo suave (sin destello).",
  movimientos="Movimientos circulares de cepillado imitables y seguros. Nota a padres en la descripción: supervisión adulta y pasta adecuada a la edad.",
  prompt="Cheerful children's toothbrushing routine song, exactly 2 minutes, 108 BPM, G major, ukulele, marimba, shaker as brushing sound, handclaps, clear simple instructions sung by a child-like voice and a goofy warm voice, steady predictable structure",
 ),
 dict(n=8, titulo="El baile de Bombo", col="MUSIC", tema="movimiento / partes del cuerpo",
  concepto="Bombo inventa un baile torpe y divertido; cada estrofa mueve una parte del cuerpo.",
  tempo=120, tono="Si bemol mayor", compas="4/4", progresion="I–I–IV–I–V–IV–I (blues infantil de 12 compases, suave)",
  instrumentos="tuba, banjo, caja suave, silbidos, palmas",
  melodia="Riff de tuba repetido; voz con pausas para que el niño haga el movimiento (stop-and-go).",
  voz="Bombo (principal, voz grave risueña)", coros="«¡jo-jo-jo!»",
  duracion="2:40", sfx="«boing» suave, risa",
  estructura="Intro · Barriga · Brazos · Rodillas · Cabeza · ¡Congelados! (pausa) · Todo junto",
  letra="""[Estribillo]
Este es el baile de Bombo, jo-jo-jo,
un poco torpe, pero lo bailo yo,
si me caigo, ¡no pasa nada!,
me levanto con una carcajada.

[Partes]
Mueve la barriga, de un lado a otro…
mueve los brazos, como un remolino loco…
dobla las rodillas, arriba y abajo…
mueve la cabeza, sí y no, ¡qué trabajo!
[Parada]
¡Y ahora… congelados! (silencio de 3 s) … ¡Descongelados!
[Final]
¡Todo junto, todo junto! ¡Jo-jo-jo!""",
  storyboard="Plaza del pueblo, Bombo baila y se tropieza (cae sobre el culete en un cojín de hojas) → los amigos se unen → juego de congelados.",
  movimientos="Seguros y amplios; caídas solo cómicas y sobre superficie blanda, sin imitación peligrosa.",
  prompt="Goofy fun children's movement song, soft 12-bar kids blues, 120 BPM, B-flat major, tuba riff, banjo, soft snare, whistles, handclaps, warm deep friendly lead voice with jolly laugh, stop-and-go freeze game with a 3-second pause",
 ),
 dict(n=9, titulo="La canción de las emociones", col="MUSIC", tema="educación emocional",
  concepto="En el Jardín de las Emociones cada flor cambia de color. Se nombran cinco emociones y qué hacer con ellas.",
  tempo=92, tono="Fa mayor", compas="4/4", progresion="I–V–vi–IV · puente: ii–iii–IV–V",
  instrumentos="piano, cuerdas suaves, flauta, glockenspiel",
  melodia="Melodía cantable y lenta; cada emoción tiene un color armónico (tristeza: acorde menor breve, sin dramatismo).",
  voz="Nuba (principal), cada amigo una estrofa", coros="«y está bien sentir»",
  duracion="3:20", sfx="flor que se abre (campanita suave)",
  estructura="Intro · Alegría (Bombo) · Tristeza (Lumi) · Enfado (Pixel) · Miedo (Nuba) · Calma (todos) · E final",
  letra="""[Estribillo]
En el jardín de las emociones
cada flor tiene su color,
y está bien sentir, está bien sentir,
lo que siente tu corazón.

[Alegría — Bombo]
Amarilla, la alegría, me hace saltar y reír…
[Tristeza — Lumi]
Azul, la tristeza, a veces me hace llorar…
un abrazo de un amigo me ayuda a respirar.
[Enfado — Pixel]
Roja, el enfado, mi pantalla se calienta…
cuento hasta cinco despacio y la luz se va lenta.
[Miedo — Nuba]
Lila, el miedo, me escondo y quiero ayuda…
le digo a quien me quiere y la flor ya no duda.
[Calma — todos]
Verde, la calma, respira conmigo: huele la flor… (inspira)
y sopla la vela… (espira). ¡Ya estoy mejor!""",
  storyboard="Jardín pastel; cada flor cambia de color con transición lenta (≥1 s); respiración guiada visual (flor que se abre/cierra).",
  movimientos="Respiración «huele la flor / sopla la vela», contar con los dedos, abrazarse a uno mismo.",
  prompt="Warm gentle children's song about emotions, 92 BPM, F major, piano, soft strings, flute, glockenspiel, tender child-like voices taking turns, comforting and validating tone, includes a calm guided breathing section, no dramatic sad music",
 ),
 dict(n=10, titulo="Buenas noches, estrellita", col="DREAMS", tema="nana / sueño",
  concepto="Nana original: Lumi da las buenas noches a cada cosa del valle y a la estrellita Chispa.",
  tempo=66, tono="Re mayor", compas="3/4", progresion="I–vi–IV–V · final I–IV–I (cadencia plagal suave)",
  instrumentos="caja de música, arpa, cello suave, pad cálido",
  melodia="Vals lento, intervalos pequeños, descenso al final de cada frase. Rango La3–Si4.",
  voz="Voz narradora/cantante suave (adulta cálida o infantil muy suave)", coros="«mmm» tarareado",
  duracion="4:00 (versión loop 30:00 opcional solo tras validar)", sfx="grillos muy suaves, viento leve",
  estructura="Intro caja de música · E1 · E2 · E3 · tarareo · final decreciente",
  letra="""Buenas noches, estrellita,
que brillas en el cielo azul,
buenas noches, mi colita,
buenas noches, luna, y tú.

Buenas noches, tren dormido,
buenas noches, flor de luz,
el bosque ya se ha dormido
y en la almohada estoy yo.

Cierra los ojos despacio,
respira como el mar,
la estrellita te acompaña
y mañana… a jugar.

Mmm… mmm…
buenas noches, estrellita…""",
  storyboard="Cielo nocturno → la casa de Lumi → Lumi se arropa → la cámara sale por la ventana y sube a las estrellas → fundido a negro azulado.",
  movimientos="Lentos: bostezo, arroparse, saludar suave.",
  prompt="Original soft lullaby, 66 BPM waltz in 3/4, D major, music box, harp, gentle cello, warm pad, very soft intimate vocal, small intervals, descending phrases, no percussion, no sudden sounds, quiet and soothing, -18 LUFS",
 ),
 dict(n=11, titulo="Pixel y los robots", col="MUSIC", tema="formas / tecnología",
  concepto="En la Ciudad de los Robots, cada robot está hecho de una forma geométrica diferente.",
  tempo=116, tono="Do mayor", compas="4/4", progresion="I–bVII–IV–I · estribillo: vi–IV–I–V",
  instrumentos="sintetizador analógico suave, bajo sintético, caja de ritmos lo-fi, bleeps melódicos",
  melodia="Notas staccato tipo robot en verso; estribillo legato y cantable.",
  voz="Pixel (principal con filtro ligero)", coros="«¡bip-bop!»",
  duracion="2:55", sfx="servos suaves, bleeps",
  estructura="Intro · V1 · E · V2 · E · baile robot · E final",
  letra="""[Verso 1]
Bip-bop, bip-bop, llego a mi ciudad,
los robots me saludan con amabilidad,
uno es un cuadrado, otro es redondito,
¡y uno es triangular y muy bajito!

[Estribillo]
Pixel y los robots, ¡bip-bop!
cada uno es distinto y eso está muy bien,
circular, cuadrado, rectangular,
¡en la ciudad de robots todos van a bailar!

[Verso 2]
Rectángulo alto lleva el reloj,
el óvalo canta con su gran voz,
la estrella ilumina la plaza al pasar…
¡y todos juntos nos vamos a juntar!

[Baile robot]
Brazo arriba (bip), brazo abajo (bop), giro despacio… ¡y stop!""",
  storyboard="Tranvía flotante → plaza del Reloj Musical → robots-forma presentan su forma (contorno brillante suave) → baile robot.",
  movimientos="Baile robot por segmentos, dibujar formas en el aire.",
  prompt="Friendly electronic children's song about shapes and robots, 116 BPM, C major, soft analog synths, synth bass, lo-fi drum machine, cute melodic bleeps, child-like vocal with a light robotic filter, chorus 'beep bop', playful not harsh",
 ),
 dict(n=12, titulo="El jardín de las flores", col="MUSIC", tema="naturaleza / ciclo de las plantas",
  concepto="Nuba planta una semilla y la canción recorre su crecimiento: semilla, agua, sol, flor y abejas.",
  tempo=98, tono="Sol mayor", compas="4/4", progresion="I–IV–vi–V",
  instrumentos="guitarra acústica, mandolina, flauta, glockenspiel",
  melodia="Misma tonalidad toda la canción; el arreglo «crece» con la planta: cada estrofa añade un instrumento. Rango Re4–Re5.",
  voz="Nuba", coros="«crece, crece»",
  duracion="2:50", sfx="gotas, zumbido amable de abeja",
  estructura="Semilla · Agua · Sol · Brote · Flor · Abejas · E final",
  letra="""[Estribillo]
Crece, crece, florecita,
con agüita y con calor,
crece, crece, despacito,
y regálanos tu color.

[Estrofas]
Un hoyito en la tierra, una semilla a dormir,
una regadera, plic-plic, ¡ya empieza a sentir!
El sol le da un besito y un brote verde sale…
dos hojitas que saludan, ¡hola, hola, qué bien vale!
Y un día, ¡sorpresa!, la flor se abre al sol,
y vienen las abejas a cantar su canción. (bzzz)""",
  storyboard="Time-lapse suave de la planta (sin parpadeos) junto a Nuba que espera con paciencia (su valor).",
  movimientos="Agacharse como semilla y crecer estirándose.",
  prompt="Sweet children's song about planting a flower and watching it grow, 98 BPM, G major, acoustic guitar, mandolin, flute, glockenspiel, arrangement grows with each verse, gentle child-like female vocal, nature sounds, warm and patient",
 ),
 dict(n=13, titulo="La aventura del océano", col="MUSIC", tema="océano / animales marinos / cuidado",
  concepto="En el submarino-burbuja de Pixel, los amigos conocen animales marinos y recogen una bolsa que no debería estar en el mar.",
  tempo=100, tono="La bemol mayor", compas="4/4", progresion="I–iii–vi–IV · estribillo: IV–I–V–vi",
  instrumentos="steel pan, guitarra con chorus suave, bajo, shakers, campanitas",
  melodia="Ondulante, con glissandos suaves.", voz="Lumi + Pixel", coros="«glu-glu»",
  duracion="3:05", sfx="burbujas suaves, canto de ballena lejano",
  estructura="Intro (inmersión) · V1 · E · V2 · E · Puente (cuidar el mar) · E final",
  letra="""[Estribillo]
Glu-glu, vamos al fondo del mar,
donde los peces vienen a jugar,
océano brillante, azul y profundo,
¡el mar es casa de medio mundo!

[Verso 1]
La tortuga nada lenta, el pulpo tiene ocho brazos,
el cangrejo anda de lado, ¡mira, mira, qué pasos!
[Verso 2]
La ballena canta lejos, el caballito se esconde,
el pez Burbu nos ilumina, ¡ven, ven, vamos a donde!
[Puente]
Uy, una bolsa flotando… eso no es para el mar,
la llevamos a reciclar, ¡el mar hay que cuidar!""",
  storyboard="Inmersión con luz filtrada → arrecife → encuentros → bolsa (Pixel la recoge con el brazo) → regreso a la playa y papelera de reciclaje.",
  movimientos="Nadar con los brazos, pinzas de cangrejo, andar de lado.",
  prompt="Breezy children's ocean song, 100 BPM, A-flat major, steel pan, chorus guitar, warm bass, shakers, chimes, gentle underwater bubbles, child-like vocals, wonder about sea animals and caring for the ocean",
 ),
 dict(n=14, titulo="Amigos para siempre", col="MUSIC", tema="amistad / cooperación",
  concepto="Balada alegre sobre lo que cada amigo aporta. Ideal para cumpleaños y celebraciones.",
  tempo=96, tono="Mi mayor", compas="4/4", progresion="I–V–vi–iii–IV–I–IV–V · modulación final a Fa mayor",
  instrumentos="piano, guitarra, cuerdas, batería suave, coro",
  melodia="Verso íntimo, estribillo amplio con nota larga en «siempre».", voz="los cuatro", coros="coro infantil grande al final",
  duracion="3:15", sfx="—",
  estructura="V1 · E · V2 · E · Puente · E final con modulación",
  letra="""[Verso 1]
Si yo corro demasiado, tú me esperas al pasar,
si te pierdes en el bosque, yo te vengo a buscar.
[Estribillo]
Amigos para siempre, de la mano a caminar,
diferentes como estrellas, pero juntos al brillar,
amigos para siempre, en el sol y en la tormenta,
con un abrazo grande… ¡la alegría se calienta!
[Verso 2]
Nuba piensa, Pixel sabe, Bombo ríe sin parar,
y Lumi abre caminos… ¡juntos es mejor jugar!
[Puente]
Y si un día nos enfadamos, lo podemos arreglar:
«lo siento», «te perdono»… ¡y volvemos a empezar!""",
  storyboard="Montaje de momentos de los episodios (reutiliza planos ya producidos = coste bajo) + escena nueva de picnic al atardecer.",
  movimientos="Abrazo en grupo, balanceo de manos.",
  prompt="Uplifting heartfelt children's friendship song, 96 BPM, E major with a final key change up a half step, piano, acoustic guitar, warm strings, soft drums, four distinct child-like voices, big kids choir on final chorus, joyful and tender",
 ),
 dict(n=15, titulo="Las cuatro estaciones", col="MUSIC", tema="estaciones",
  concepto="Un año en el Valle Luminoso en tres minutos: cada estación con su color, ropa y actividad.",
  tempo=104, tono="Do mayor", compas="4/4", progresion="Primavera I–IV · Verano I–V · Otoño vi–IV · Invierno ii–V–I",
  instrumentos="cada estación cambia de instrumento líder: flauta (primavera), ukelele (verano), fagot suave (otoño), celesta (invierno)",
  melodia="Mismo estribillo, arreglo distinto por estación.", voz="todos", coros="nombre de la estación",
  duracion="3:20", sfx="pájaros, olas, hojas secas, nieve",
  estructura="E · Primavera · E · Verano · E · Otoño · E · Invierno · E final",
  letra="""[Estribillo]
Gira, gira, la rueda del año,
cuatro estaciones van a llegar,
primavera, verano, otoño, invierno,
¡y otra vez a empezar!

[Primavera] Flores nuevas, lluvia fina, Nuba salta en el jardín…
[Verano] Sol que brilla, playa y agua, ¡Bombo nada hasta el confín!
[Otoño] Hojas rojas que bailan, Lumi juega a saltar…
[Invierno] Nieve blanca, bufandas, Pixel se pone a patinar…""",
  storyboard="Un mismo plano del Pueblo de Lumi que cambia de estación (fundido lento) — muy eficiente en producción.",
  movimientos="Florecer, nadar, hojas que caen, temblar de frío y abrazarse.",
  prompt="Children's song about the four seasons, 104 BPM, C major, same chorus rearranged per season: flute for spring, ukulele for summer, soft bassoon for autumn, celesta for winter, child-like vocals, cheerful and gentle",
 ),
 dict(n=16, titulo="El pequeño dragón", col="MUSIC", tema="miedo / superar / amistad",
  concepto="Un dragoncito que no sabe echar fuego (solo burbujas) cree que no vale; descubre que sus burbujas son especiales.",
  tempo=100, tono="Re menor → Re mayor", compas="4/4", progresion="i–VI–III–VII → estribillo en mayor I–V–vi–IV",
  instrumentos="flauta irlandesa suave, arpa, tambor de marco, cuerdas",
  melodia="Verso modal (aventura suave), estribillo luminoso al pasar a mayor.", voz="Lumi + voz del dragón (infantil)", coros="«¡burbujas!»",
  duracion="3:10", sfx="burbujas, aleteo",
  estructura="V1 (menor) · Pre · E (mayor) · V2 · E · Puente · E final",
  letra="""[Verso 1]
En la Montaña de Estrellas vive un dragón chiquitín,
quiere echar fuego como los grandes… y sale… ¡pff!… ¡burbujín!
[Pre]
Se esconde triste en su cueva, piensa que no sabe hacer…
[Estribillo]
¡Pequeño dragón, tus burbujas son de colores!
Cada uno brilla a su manera, ¡las tuyas son las mejores!
Sopla, sopla, sin miedo, que el cielo se va a llenar,
de burbujas de arcoíris… ¡qué bonito es volar!
[Puente]
No hace falta ser como otros para poder brillar,
lo que te hace diferente… ¡te hace especial!""",
  storyboard="Cueva acogedora (no oscura) → los amigos encuentran al dragón → juego de burbujas que llena el cielo al atardecer.",
  movimientos="Soplar burbujas, aletear.",
  prompt="Gentle adventurous children's song about a little dragon who can only blow bubbles, starts in D minor modal folk feel then brightens to D major in the chorus, 100 BPM, soft tin whistle, harp, frame drum, strings, encouraging child-like vocals, uplifting not scary",
 ),
 dict(n=17, titulo="La canción de las formas", col="MUSIC", tema="formas geométricas",
  concepto="Pixel construye una casa con formas: el cuadrado es la pared, el triángulo el tejado, el círculo la ventana…",
  tempo=110, tono="Fa mayor", compas="4/4", progresion="I–vi–IV–V",
  instrumentos="xilófono, bajo pizzicato, palmas, piano de juguete",
  melodia="Patrón pregunta-respuesta: «¿qué forma es?» – «¡un círculo!»", voz="Pixel + Nuba", coros="nombre de la forma",
  duracion="2:40", sfx="«clac» de bloques de madera suaves",
  estructura="Intro · Círculo · Cuadrado · Triángulo · Rectángulo · Estrella · Casa completa",
  letra="""[Estribillo]
Formas, formas, vamos a construir,
con bloques de colores, ¡una casa para ti!

Redondo como el sol, ¿qué forma es? ¡Un círculo!
Cuatro lados iguales, ¿qué forma es? ¡Un cuadrado!
Tres esquinas en el techo, ¿qué forma es? ¡Un triángulo!
Una puerta larga y alta… ¡un rectángulo!
Y arriba, para brillar… ¡una estrella!
¡Ya está la casa! ¿La ves tú también?""",
  storyboard="Taller de Pixel: bloques de madera que se colocan con animación suave; forma resaltada con contorno.",
  movimientos="Dibujar formas en el aire.",
  prompt="Playful educational children's song about shapes, 110 BPM, F major, xylophone, pizzicato bass, handclaps, toy piano, question and answer between a friendly robot voice and a gentle child voice, wooden block sounds",
 ),
 dict(n=18, titulo="Un día de lluvia", col="MUSIC", tema="clima / juego en casa",
  concepto="Llueve y no se puede ir al parque: los amigos descubren juegos dentro de casa y charcos con botas.",
  tempo=94, tono="Si bemol mayor", compas="4/4", progresion="I–iii–IV–iv (toque melancólico suave)–I",
  instrumentos="piano eléctrico suave, contrabajo, escobillas, gotas (marimba alta)",
  melodia="Jazz infantil suave; ostinato de gotas.", voz="Lumi + Nuba", coros="«plic, plac»",
  duracion="2:55", sfx="lluvia suave, trueno MUY lejano y bajo (o ninguno)",
  estructura="V1 · E · V2 · E · Puente (charcos) · E final",
  letra="""[Verso 1]
Plic, plac, gotitas en la ventana,
hoy no hay parque, ¡qué semana!
pero Nuba tiene una idea genial:
¡una tienda de mantas en el salón principal!
[Estribillo]
Un día de lluvia, plic, plac, plic,
también es divertido, ¡mira aquí!
cuentos, pinturas, música y pan,
¡los días de lluvia también son un plan!
[Puente]
Y cuando para un poquito… botas de agua a saltar,
¡splash en el charquito!… y a casa a secar.""",
  storyboard="Interior de la casa de Lumi → fuerte de mantas → pinturas → salida con botas → arcoíris (conecta con canción 3).",
  movimientos="Saltar en el sitio (charcos), dibujar gotas con los dedos.",
  prompt="Cozy soft jazz children's song about a rainy day, 94 BPM, B-flat major, mellow electric piano, upright bass, brushes, high marimba raindrops ostinato, gentle child vocals, warm and comforting, soft rain ambience",
 ),
 dict(n=19, titulo="El mundo de los sueños", col="DREAMS", tema="sueño / imaginación",
  concepto="Canción tranquila del Planeta de los Sueños; cierre musical de LUMI DREAMS y del Piloto 3.",
  tempo=60, tono="Fa mayor", compas="6/8", progresion="I–iii–IV–I · IV–iv–I (subdominante menor muy suave)",
  instrumentos="pad cálido, piano con sordina, arpa, campanitas lejanas",
  melodia="Notas largas, ámbito de 6ª, frases que terminan en la tónica.", voz="voz suave adulta o infantil susurrada", coros="«ooh» lejano",
  duracion="3:40", sfx="viento suave, campanitas",
  estructura="Intro · E1 · E2 · tarareo · E3 · final instrumental decreciente",
  letra="""Sobre una nube de algodón,
viaja despacio mi corazón,
las estrellitas cantan bajito,
y la luna me da un besito.

En el mundo de los sueños
todo es suave, todo es paz,
flores-lámpara encendidas
y un columpio que va y va.

Duerme, duerme, sin prisa,
mañana el sol vendrá,
y el mundo de los sueños
siempre aquí te esperará.""",
  storyboard="Planeta de los Sueños con cámara en dolly muy lento; columpio de luna; fundidos de 2 s.",
  movimientos="Mínimos; balanceo.",
  prompt="Very calm dreamy lullaby, 60 BPM in 6/8, F major, warm pad, muted felt piano, harp, distant chimes, soft breathy vocal, long notes, no percussion, no sudden changes, peaceful, -18 LUFS",
 ),
 dict(n=20, titulo="La gran fiesta de Lumi", col="MUSIC", tema="cumpleaños / celebración",
  concepto="Fiesta sorpresa en la plaza para Lumi: todos los personajes del valle. Canción de cumpleaños original (alternativa propia al «cumpleaños feliz» tradicional).",
  tempo=122, tono="Sol mayor", compas="4/4", progresion="I–IV–ii–V · estribillo: I–V–vi–IV con cadencia final IV–V–I",
  instrumentos="banda de fiesta: trompeta suave, saxo, guitarra, bajo, batería, palmas, matasuegras",
  melodia="Estribillo muy pegadizo con salto de octava en «¡fiesta!»", voz="todos + coro grande", coros="«¡sorpresa!»",
  duracion="3:00", sfx="confeti (sin explosiones), risas",
  estructura="Intro (preparativos en silencio) · ¡Sorpresa! · E · V · E · Baile · E final ×2",
  letra="""[Intro susurrada]
Shhh… que viene Lumi… uno, dos, tres…
[Todos] ¡SORPRESA! (versión suave, no grito)

[Estribillo]
¡Es la gran fiesta de Lumi!
globos, música y pastel,
un año más de aventuras,
¡qué bonito es crecer!
Sopla, sopla las velitas,
pide un deseo de verdad,
¡es la gran fiesta de Lumi
y la queremos celebrar!

[Verso]
Bombo trajo tortitas, Nuba hizo un dibujo,
Pixel puso luces, ¡qué gran trabajo!
los dinosaurios bailan, Don Plumón también,
¡todo el Valle Luminoso ha venido a ver!""",
  storyboard="Preparativos en secreto → sorpresa → tarta → baile de todos los personajes del valle (callback a episodios) → foto final.",
  movimientos="Soplar velas, saltar con los brazos arriba.",
  prompt="Joyful children's birthday party song, original (not Happy Birthday), 122 BPM, G major, soft party brass, saxophone, guitar, bass, drums, handclaps, party horns, child-like vocals with big friendly choir, catchy chorus, celebratory but not loud",
 ),
]

# Letra completa del piloto 1 (también usada en el guion)
PILOT1_LYRICS = """[Intro — 0:00–0:12] (marimba + pasos suaves «pum… pum…»)
LUMI (hablado): ¿Habéis oído eso? ¡Pum… pum…!

[Verso 1 — 0:12–0:34]
En un valle muy verde, detrás de la colina,
hay huellas gigantes… ¡y una canción divina!
Pum, pum, hace el suelo, (¡pum, pum!)
pum, pum, ¿quién será? (¡pum, pum!)
¡Son dinosaurios bebés que quieren bailar!

[Estribillo — 0:34–0:54]
¡Dino, dino, baila, baila!
Mueve la cola, mueve los pies,
¡dino, dino, baila, baila!
¡El baile de los dinosaurios es!

[Paso 1 — Trici — 0:54–1:20]
PIXEL (hablado): Paso número uno: ¡el pisotón de Trici!
Trici tiene tres cuernos y pisa así:
un pie a la derecha (¡pum!), un pie a la izquierda (¡pum!),
pisotón, pisotón… ¡y una sonrisa aquí!

[Estribillo — 1:20–1:38]

[Paso 2 — Lonchi — 1:38–2:02]
PIXEL: Paso número dos: ¡el estiramiento de Lonchi!
Lonchi es muy alta, tiene el cuello largo,
se estira de puntillas para comer del árbol,
arriba, arriba… (¡ñam!) … y vuelve a bajar despacio.

[Paso 3 — Ptera — 2:02–2:24]
PIXEL: Paso número tres: ¡el vuelo de Ptera!
Ptera abre las alas, sube en el viento,
da una vuelta despacito… ¡y aterriza contento!

[Puente — todos juntos — 2:24–2:44]
¡Ahora todo junto! Pisotón (¡pum!), estiramiento (¡ñam!),
alas arriba, una vuelta… ¡y a descansar!

[Estribillo final — 2:44–3:00]
¡Dino, dino, baila, baila!
Mueve la cola, mueve los pies,
¡dino, dino, baila, baila!
¡El baile de los dinosaurios es!
BOMBO (hablado, sin aliento y feliz): ¡Jo-jo-jo! ¡Otra vez!"""
