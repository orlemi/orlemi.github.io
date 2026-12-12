# Inventario de skills y herramientas (comprobado el 12-12-2026)

> Lo que realmente hay en este entorno de Claude Code (nube), no lo que debería haber. Los precios salen de las capturas de la usuaria (Higgsfield) y de las descripciones de las herramientas (vidIQ); **verificar con la cotización antes de gastar**.

## 1. Skills instaladas
| Skill | Dónde | Para qué sirve aquí | Uso en el pipeline |
|---|---|---|---|
| `yt-chapters` | `.claude/skills/` | Escribir y **validar capítulos** de YouTube | **Sí** (fase 5) |
| `yt-package` | `.claude/skills/` | Título y miniatura, con revisión de longitud | **Sí** (fase 5), con las reglas de «no engañar» |
| `yt-seo` | `.claude/skills/` | Descripción y etiquetas | **Sí** (fase 5) |
| `yt-plan` | `.claude/skills/` | Calendario de subidas | Planificación, fuera del episodio |
| `yt-retention`, `yt-audit` | `.claude/skills/` | Analizar datos reales de Studio | Solo **después de publicar** |
| `yt-shorts` | `.claude/skills/` | Sacar Shorts de un vídeo largo | Opcional, con el vídeo ya firmado |
| `yt-script`, `yt-viral`, `yt-comment`, `yt-edit` | `.claude/skills/` | Guiones con ganchos, virales, comentarios, edición por transcripción | **No usar**: pensadas para creadores adultos; los ganchos chocan con «sin retención manipuladora»; el canal infantil no tiene comentarios |
| `humanizer` | usuario | Quitar rasgos de texto «de IA» | Opcional, para pulir la narración |
| `scroll-cinematic`, `adrian-saenz-documental(-3d)`, `canva:*`, `seo-*`, `lovable:*` | usuario | Webs cinematográficas, documentales de adultos, diseño y SEO web | No aplican a este flujo |

Las `yt-*` son de un repositorio de terceros (`youtube-agent-skill`); se revisaron sus scripts (sin red ni ejecución de comandos) antes de instalarlas.

## 2. Conectores MCP que funcionan
| Conector | Imagen | Vídeo | Voz | Música | SFX | Notas |
|---|---|---|---|---|---|---|
| **Higgsfield** (completo) | `generate_image(_batch)`: Nano Banana Pro/2.1, GPT Image 2.6, Seedream… con hasta 14–16 imágenes de referencia. **≈2 créditos/imagen** | `generate_video(_batch)`: Seedance 2.5 (≈15 créditos/clip de 5 s), MiniMax H3, Veo… con fotograma inicial y final | `generate_audio`: `seed_audio`, `text2speech_v2` (ElevenLabs, MiniMax…), `elevenlabs_v4`; `list_voices` | `elevenlabs_music_v2_5` (hasta 600 s), Suno | `mirelo_text_to_audio` (solo pipeline de juegos) | Saldo 12-12: **0,25 créditos**, plan `lite`. Cotizar con `estimate_*_cost`. Términos: pueden entrenar con tus resultados (§4.4) |
| **vidIQ** | `vidiq_image_generate`: **22 créditos/imagen** | `vidiq_generate_video`: desde 60 créditos/clip | `vidiq_voiceover_generate` (hasta **28 créditos/1.000 caracteres**), `vidiq_voiceover_list_voices` (con `language="es"`) | `vidiq_generate_music`: **25 créditos**/pista, ≤180 s | `vidiq_sound_effect_search/generate` | Saldo 12-12: **37 de 150**, renueva el 16-12. También: miniaturas, `vidiq_compose`, subida de vídeo (no usar sin orden expresa) |
| Canva | Imágenes y diseño | Vídeo | — | — | — | Intermitente en esta sesión; cuota de IA agotada el 29-11 |

## 3. Local
- **FFmpeg 6.1** con `subtitles`, `sidechaincompress`, `zoompan`, `acrossfade`, `loudnorm`.
- **Python 3 + Pillow** (marcadores de posición), **Node 22**.
- **Sin TTS local** (no hay `espeak`, `pico` ni `sox`): las voces deben salir de Higgsfield o vidIQ.

## 4. No disponible
- **Subida a YouTube por API:** la credencial se eliminó y la red bloquea `youtube.com`. `vidiq_video_upload` existe pero no se ha probado; solo con orden expresa.
- Voces fijadas por personaje: no se han elegido (no se pueden escuchar desde aquí). Se eligen oyendo las `preview_url` de `list_voices` o `vidiq_voiceover_list_voices` y se guardan en `bible/characters.json` (`voz.id_preferido`).

## 5. Qué usar en cada fase (resumen)
Guion → Claude · Voz → Higgsfield o vidIQ · Música → Higgsfield o vidIQ · Imágenes → **Higgsfield** (≈11 veces más barato que vidIQ por imagen) · Animación puntual → Higgsfield Seedance · Montaje → `lumi_pipeline.py` + FFmpeg · Metadatos → `lumi_pipeline.py metadata` + `yt-package` / `yt-seo` / `yt-chapters`.
