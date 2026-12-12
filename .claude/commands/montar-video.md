---
description: Ensambla imágenes, voces, música con ducking y subtítulos en un vídeo (fase 4)
argument-hint: <id-episodio> [rapido|1080p]
---
Lee `lumi-friends/CLAUDE.md`.

Episodio: `$ARGUMENTS`.

1. `python3 lumi-friends/pipeline/lumi_pipeline.py estado <id>` y resume qué assets reales hay y cuáles son marcadores.
2. Regenera subtítulos: `python3 lumi-friends/pipeline/lumi_pipeline.py srt <id>`. Si hay locuciones reales, **reajusta los tiempos** del SRT a las duraciones reales antes del montaje final.
3. Vista previa rápida: `python3 lumi-friends/pipeline/lumi_pipeline.py montar <id> --rapido`.
4. Versión final: `python3 lumi-friends/pipeline/lumi_pipeline.py montar <id> --zoom` (1080p, dura varios minutos: ejecútalo en segundo plano).
5. Comprueba con `ffprobe` duración, resolución y audio, y revisa un fotograma de cada pilar de la escena.
6. Di con claridad si el vídeo tiene marcadores de posición o falta voz o música: en ese caso **no es publicable**.
7. No subas nada a YouTube.
