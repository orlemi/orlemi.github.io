---
description: Escribe y valida el guion estructurado de un episodio (fase 1)
argument-hint: <id-episodio> [tema o idea]
---
Lee `lumi-friends/CLAUDE.md`, `lumi-friends/bible/characters.json` y `lumi-friends/bible/visual_style.md`.

Episodio: `$ARGUMENTS`.

1. Abre `lumi-friends/scripts/<id>.json`. Si no existe, indica que hay que usar `/nuevo-episodio`.
2. Escribe el guion **tú mismo** respetando el pilar: ritmo, duración, vocabulario de 3 a 6 años, valor positivo, final tranquilo. Sin miedo, sin prisas, sin publicidad.
3. Cada escena lleva exactamente estos campos: `id`, `capitulo` (solo en las escenas que abren un capítulo; mínimo 3), `texto_narrador`, `personaje_que_habla` (`Narradora`, `Lumi`, `Nuba`, `Bombo` o `Pixel`), `emocion`, `duracion_estimada_seg`, `prompt_visual_consistente` (en inglés; **solo la descripción de la escena**, los prompts de personajes los añade el pipeline), `notas_musica_sfx`, `imagen` (id de imagen: varias escenas pueden compartir imagen para ahorrar), `personajes_en_escena` (ids de `characters.json`).
4. Calcula la duración con el ritmo del pilar: `palabras / palabras_por_seg + pausa_escena_seg`. Ninguna escena menos de 3 s (DREAMS, 8 s).
5. Rellena `metadata`: 5 títulos (≤ 60 caracteres, sin engañar), `intro_descripcion` y `tags` seguros para niños.
6. Ejecuta `python3 lumi-friends/pipeline/lumi_pipeline.py validar <id>`. **Corrige hasta que diga VÁLIDO** y revisa los avisos.
7. Resume el guion en pocas líneas. No generes imágenes ni audio.
