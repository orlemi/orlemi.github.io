# 12 · Recursos audiovisuales

## Generados en esta sesión (reales y utilizables)
| Archivo | Qué es |
|---|---|
| `midi/motivo-marca.mid` | Firma sonora de 3 notas (Sol4–Do5–Mi5): celesta + marimba, 100 BPM |
| `midi/motivo-marca-dreams.mid` | Versión nana del motivo (caja de música, 60 BPM) |
| `midi/piloto1-estribillo-baile-dinosaurios.mid` | Estribillo del Piloto 1: melodía guía + acordes (Fa–Rem–Sib–Do) + bajo de tuba, 118 BPM |
| `midi/nana-buenas-noches-estrellita.mid` | Nana original en 3/4 a 66 BPM: melodía + arpa |
| `audio-previo/*.wav` | Escucha rápida de los MIDI con un sintetizador simple. **No son másteres**: sirven para oír la melodía |
| `../03-identidad-visual/png/*` | Logotipos, banner, foto de perfil, miniaturas, hojas de personajes y mapa |
| `../10-guiones-storyboards/storyboards/*` | Storyboards (animatic 2D) de los tres pilotos |

Los MIDI se abren en GarageBand, LMMS (gratis), Reaper, MuseScore o Logic. Sirven para:
- Que un compositor o cantante grabe la versión definitiva (máxima seguridad de derechos).
- Usar la melodía como referencia de audio en herramientas musicales que admiten subir audio (verifica los términos de cada herramienta).

## Pendientes de producir con herramientas externas (no disponibles en esta sesión)
| Recurso | Herramienta recomendada | Entradas preparadas |
|---|---|---|
| Renders 3D de los personajes (IRM + giros) | Midjourney o ChatGPT Images | `11-prompts/prompts-personajes-y-consistencia.md` |
| Fotogramas de los pilotos | Ídem | `11-prompts/piloto-*-prompts.md` |
| Clips animados | Kling o Runway (image-to-video) | Prompts de animación por plano |
| Canciones (máster) | Suno Pro o grabación propia | `09-canciones/canciones-originales.md` + MIDI |
| Voces y narración | ElevenLabs Starter o tu propia voz | Guiones de los pilotos |
| Montaje | DaVinci Resolve | CSV con TC exactos + instrucciones de montaje |

## Intro y outro: especificación de animación
- **Intro (4 s, 24 fps = 96 fotogramas):** f0–24 estrella cae (ease-out) · f24–60 el logotipo aparece con rebote 0,9→1,03→1,0 · f60–96 Lumi asoma desde la izquierda y saluda (2 ciclos) · audio: `motivo-marca.mid` en f24.
- **Outro (8 s):** fondo crema, los cuatro amigos entran en escalera (6 fotogramas de desfase) y se despiden; texto «¡Hasta pronto!» (Fredoka 700). Música: últimos 8 compases de la canción del vídeo o pad suave.
- **DREAMS:** intro de 6 s sobre fondo `#1C2A4F`, sin rebote y con `motivo-marca-dreams.mid`. Sin outro animado.
- Las capas SVG de `03-identidad-visual/svg/logo-principal.svg` (estrella, texto, Lumi) se animan en DaVinci Resolve (Fusion) o en After Effects.
