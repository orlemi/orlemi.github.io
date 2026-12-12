# CLAUDE.md · Producción de «El Valle Luminoso» (canal infantil de YouTube)

> Léelo entero antes de tocar nada en `lumi-friends/`. Los comandos (`/nuevo-episodio`, etc.) están en `../.claude/commands/`: **abre Claude Code en la raíz del repositorio** para que existan.

## 1. Identidad y reglas innegociables
- **Público:** niños de 3 a 6 años, familias y educadores. **Idioma:** español neutro y cálido.
- **Ritmo «low-stimulation»:** tranquilo, pausado, cálido y seguro. Prohibido: frenetismo, cortes rápidos, colores neón, gritos, sustos, destellos.
- **Ningún plano dura menos de 3 s** (en DREAMS, 8 s o más). Transiciones con **fundido suave ≥ 1 s**. Sin texto generado por IA dentro de las imágenes.
- **Cada episodio:** una idea, un valor positivo, final tranquilo. Sin publicidad, sin llamadas a comprar/suscribirse dirigidas a niños, sin retención manipuladora (*cliffhangers*, «no te vayas»).
- **Nombre de marca:** «El Valle Luminoso» (el nombre actual en YouTube es «Lumi y el Valle Luminoso»; confirmar cuál se usa).
- **Contenido «Creado para niños»**: sin comentarios, tarjetas ni pantallas finales. Subida siempre en **Privado** hasta la firma humana.

### Personajes (fuente única: `bible/characters.json`; detalle en `04-personajes/biblia-de-personajes.md`)
| | Especie | Papel | Accesorio fijo |
|---|---|---|---|
| **Lumi** | zorro rojo bebé | Protagonista curioso y amable | Pañuelo turquesa a SU izquierda |
| **Nuba** | coneja blanca | Tierna, empática, observadora | Pinza de estrella, bufanda y mochila lavanda |
| **Bombo** | panda bebé | Entusiasta y musical; marca el ritmo | Peto amarillo, botones naranjas |
| **Pixel** | robot pequeño | Ingenioso y juguetón | Pantalla-cabeza cian, antena dorada, corazón dorado |

**Regla de consistencia:** en cada imagen se pega el `prompt_base` **literal** de cada personaje y se usa su imagen de referencia (`referencia_imagen`). Nunca parafrasear. Una imagen se aprueba con la checklist de 8 puntos.

### Los 3 pilares
| Pilar | Duración | Ritmo de voz | Pausa entre escenas | Luz |
|---|---|---|---|---|
| 🎵 `music` | 2–3 min | 2,0 palabras/s | 3 s | Cálida, dorada |
| 🌟 `adventures` | 4–6 min | 1,8 palabras/s | 4 s | Día claro, turquesa y verde |
| 🌙 `dreams` | 8–12 min | 1,3 palabras/s, voz susurrada | 8 s | Luna, azul noche y lavanda |

### Vocabulario para 3–6 años
Frases cortas (≤ 20 palabras), palabras concretas, repeticiones tranquilizadoras, diminutivos suaves. Evitar: miedo, monstruo, peligro, grito, pelea, muerte, burla, y cualquier marca o personaje ajeno. En DREAMS: respiración (aire por la nariz, soltar despacito), nanas, «buenas noches»; **sin afirmaciones médicas** («cura el insomnio», etc.).

## 2. Estructura de carpetas
```
lumi-friends/
  bible/        characters.json (fichas + prompts fijos) · visual_style.md
  scripts/      <id>.json  = GUION estructurado (fuente de verdad del episodio)
  episodes/<id>/ plan.md · manifest.json · timeline.json · REVISION_HUMANA.md · firma.json
  assets/<id>/  img/ · audio/narracion/ · audio/sfx/ · audio/musica.mp3 · clips/   (media generada)
  pipeline/     lumi_pipeline.py (motor determinista) · INVENTARIO_HERRAMIENTAS.md
  output/<id>/  <id>.es.srt · metadata.md · <id>_previsualizacion.mp4 · <id>_1080p.mp4
  (resto)       01-investigacion … 20-manual-produccion: documentación y estrategia del proyecto
```
`<id>` = `pilar-NN` (p. ej. `dreams-01`).

## 3. Qué invoca Claude Code en cada fase
Prioridad: **skills y conectores instalados**. Solo se usa script propio para unir piezas. Inventario completo y precios en `pipeline/INVENTARIO_HERRAMIENTAS.md`.

| Fase | Comando | Qué usar |
|---|---|---|
| 0 · Crear | `/nuevo-episodio` | `lumi_pipeline.py nuevo` |
| 1 · Guion | `/generar-guion` | Claude escribe el guion con `bible/` y las reglas de arriba → `scripts/<id>.json`. Luego `lumi_pipeline.py validar` (debe dar VÁLIDO) |
| 2 · Audio | `/producir-escenas` (parte voz y música) | **Voz:** conector **Higgsfield** (`generate_audio`, p. ej. `seed_audio` o `text2speech_v2`/ElevenLabs; probar con `estimate_audio_cost`) o **vidIQ** `vidiq_voiceover_generate` con `scriptLines` (una línea por escena). **Música:** Higgsfield (`elevenlabs_music_v2_5`, instrumental) o vidIQ `vidiq_generate_music` (≤180 s). **SFX:** vidIQ `vidiq_sound_effect_search/generate`. Subtítulos: `lumi_pipeline.py srt` y reajustar con las duraciones reales |
| 3 · Visuales | `/producir-escenas` (parte imagen) | **Higgsfield** `generate_image_batch` (Nano Banana Pro con imágenes de referencia; ≈2 créditos/imagen) → alternativa vidIQ `vidiq_image_generate` (22 créditos). Animación puntual: `generate_video_batch` (Seedance 2.5, fotograma inicial y final). Prompts compuestos en `episodes/<id>/manifest.json` |
| 4 · Montaje | `/montar-video` | `lumi_pipeline.py montar` (FFmpeg: imagen + fundidos + voz + música con *ducking* + subtítulos) |
| 5 · Paquete YouTube | `/paquete-youtube` | `lumi_pipeline.py metadata` + skills **`yt-package`** (títulos), **`yt-seo`** (descripción y etiquetas), **`yt-chapters`** (validar capítulos). No usar `yt-script` ni `yt-viral`: sus fórmulas de gancho chocan con la regla anti-retención-manipuladora |
| 6 · Revisión | `/revision-humana` | `lumi_pipeline.py revision` y `firmar`. **Solo una persona.** |
| Después de publicar | — | `yt-retention`, `yt-audit` sobre datos reales de Studio |

### Puerta de gasto (obligatoria)
1. **Antes de cualquier generación de pago:** consultar saldo (`balance`) y **cotizar** (`estimate_image_cost`, `estimate_video_cost`, `estimate_audio_cost`, o el coste que muestra la herramienta).
2. **Decir a la usuaria el máximo que puede costar y esperar su aprobación expresa.** Una aprobación no vale para otra tanda.
3. **No gastar por encima de lo aprobado.** Si falla una generación, no reintentar en bucle.
4. Tras gastar: anotar en `produccion/<…>/costes.csv` y en el registro de licencias (`19-politicas-licencias`).
5. Estado de saldos conocido el 12-12-2026: Higgsfield 0,25 créditos (plan lite) · vidIQ 37 de 150 (renueva el 16-12). **Con eso no se puede generar un episodio completo.**

### Lo que Claude Code NUNCA hace
- Publicar o programar un vídeo. Subir a YouTube solo con instrucción expresa de la usuaria y siempre en Privado.
- Dar un episodio por terminado sin la checklist de revisión humana firmada.
- Escribir en el repositorio claves, tokens o secretos.
- Gastar créditos sin cotización y aprobación.
- Presentar un vídeo con marcadores de posición como si fuera una pieza final.

## 4. Revisión humana obligatoria (antes de dar un episodio por terminado)
`python3 lumi-friends/pipeline/lumi_pipeline.py revision <id>` crea `episodes/<id>/REVISION_HUMANA.md`. Una persona ve el vídeo **completo, con sonido**, y marca cada casilla. `firmar` **se niega** si queda alguna sin marcar.

Resumen de la checklist:
- **Seguridad infantil:** sin sustos ni peligro, sin destellos, planos ≥ 3 s, volumen estable (DREAMS ≈ −18 LUFS, el resto ≈ −14), mensaje positivo y final tranquilo, sin publicidad.
- **Coherencia de personajes:** forma, color y accesorio fijo en todas las imágenes; voces siempre las mismas; sin texto ilegible ni artefactos.
- **Audio sin fallos:** locución clara y pausada, música que no tapa la voz, sin silencios largos ni clics.
- **Subtítulos y metadatos:** SRT sincronizado con la voz real, descripción con la frase de IA, «Creado para niños», subida en Privado.
- **Derechos:** herramientas con plan de uso comercial y términos guardados; registro de licencias y costes al día.

## 5. Comandos del pipeline
```bash
python3 lumi-friends/pipeline/lumi_pipeline.py nuevo dreams "Título"      # crea scripts/dreams-NN.json
python3 lumi-friends/pipeline/lumi_pipeline.py validar dreams-01
python3 lumi-friends/pipeline/lumi_pipeline.py srt dreams-01
python3 lumi-friends/pipeline/lumi_pipeline.py plan dreams-01             # manifiesto + coste
python3 lumi-friends/pipeline/lumi_pipeline.py montar dreams-01 --rapido  # previsualización 640×360
python3 lumi-friends/pipeline/lumi_pipeline.py montar dreams-01 --zoom    # 1080p con zoom lento
python3 lumi-friends/pipeline/lumi_pipeline.py metadata dreams-01
python3 lumi-friends/pipeline/lumi_pipeline.py estado dreams-01
```
Necesita `ffmpeg` y `Pillow`. Para tareas largas (1080p con zoom, ~9 min de vídeo) ejecutar en segundo plano.

## 6. Estado
- **Episodio `dreams-01`** («El bosque de las luciérnagas dormilonas»): guion validado, SRT, plan, metadatos y previsualización con marcadores. **Faltan** imágenes, voces y música reales (ver `episodes/dreams-01/plan.md`).
- Otros documentos del proyecto: `21-sistema-canal/` (estrategia y plan de 90 días), `produccion/kits/` (kits de los primeros vídeos), `19-politicas-licencias/` (políticas y términos guardados).
