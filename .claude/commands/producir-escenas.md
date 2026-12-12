---
description: Genera voces, música e imágenes de un episodio con los conectores instalados (fases 2 y 3), con puerta de gasto
argument-hint: <id-episodio> [audio|imagenes|todo]
---
Lee `lumi-friends/CLAUDE.md` (sección 3: fases y **puerta de gasto**) y `lumi-friends/pipeline/INVENTARIO_HERRAMIENTAS.md`.

Episodio: `$ARGUMENTS`.

**Paso 0 · Preparar y cotizar (sin gastar)**
1. `python3 lumi-friends/pipeline/lumi_pipeline.py validar <id>` debe dar VÁLIDO.
2. `python3 lumi-friends/pipeline/lumi_pipeline.py plan <id>` y `srt <id>`.
3. Consulta el saldo con `mcp__Higgsfield__balance` y el de vidIQ con `vidiq_balance`.
4. Cotiza: `estimate_image_cost`, `estimate_audio_cost` (y `estimate_video_cost` si hay clips) para una unidad representativa y multiplica.
5. **Muestra a la usuaria el coste máximo y espera su aprobación expresa.** Si el saldo no alcanza, para y dilo claramente.

**Paso 1 · Voces (si se pide audio)**
- Usa las voces fijadas en `bible/characters.json` (`voz.id_preferido`). Si están vacías, lista voces (`list_voices` o `vidiq_voiceover_list_voices` con `language="es"`), **pide a la usuaria que elija escuchando las muestras** y guarda el id.
- Genera una locución por escena a ritmo pausado. Guarda en `lumi-friends/assets/<id>/audio/narracion/<escena>.mp3`.
- Mide las duraciones reales con `ffprobe` y, si exceden `duracion_estimada_seg`, ajusta el guion y vuelve a validar.

**Paso 2 · Música**
- Pista instrumental con el estilo de `musica.estilo` del guion. Guarda en `assets/<id>/audio/musica.mp3`.

**Paso 3 · Imágenes (si se pide imagen)**
- Usa los prompts de `episodes/<id>/manifest.json` y **las imágenes de referencia** de cada personaje. Preferir Higgsfield (`generate_image_batch`, máx. 12 por tanda); vidIQ solo si no hay saldo en Higgsfield y la usuaria lo aprueba.
- Guarda cada imagen como `assets/<id>/img/<IMGxx>.png`.
- **Revisa cada imagen** con la checklist de 8 puntos (silueta, color, accesorio fijo, ojos, manos sin dedos, proporción, expresión, sin elementos nuevos). Regenera solo las que fallen y solo con aprobación de gasto.

**Siempre:** anota el gasto en `lumi-friends/produccion/<…>/costes.csv` y el registro de licencias. No reintentes en bucle. No uses más de lo aprobado.
