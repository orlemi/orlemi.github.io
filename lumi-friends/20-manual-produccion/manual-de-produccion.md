# 20 · Manual de producción (procedimiento operativo estándar)

Flujo centralizado: **Idea → Guion → Composición musical → Storyboard → Fotogramas → Animación → Voces → Edición → Revisión humana → Exportación → Publicación → Analítica**

## 0. Herramientas de este repositorio
| Script | Qué hace | Comando |
|---|---|---|
| `tools/lumi_produccion.py` | Crea carpetas, registra costes, cambia estados (bloquea la publicación sin revisión humana firmada), nombra archivos, genera metadatos e informes | `python3 lumi-friends/tools/lumi_produccion.py` |
| `tools/build_docs.py` | Regenera canciones, temporada, SEO, calendario y datos del dashboard desde el catálogo | `python3 lumi-friends/tools/build_docs.py` |
| `tools/build_pilots.py` | Guiones técnicos, CSV de planos y prompts por plano | `python3 lumi-friends/tools/build_pilots.py` |
| `tools/build-storyboards.mjs` | Storyboards PNG desde las listas de planos | `node lumi-friends/tools/build-storyboards.mjs` |
| `tools/build-brand-assets.mjs` | Logotipos, banner, miniaturas, personajes y mapa | `node lumi-friends/tools/build-brand-assets.mjs` |
| `tools/build_finance.py` | Modelo financiero XLSX | `python3 lumi-friends/tools/build_finance.py` |
| `tools/make_midi.py` / `render_midi_preview.py` | MIDI y escucha previa en WAV | `python3 …` |
| `17-dashboard/index.html` | Panel de gestión (se abre en el navegador; los datos quedan en tu navegador y se exportan a JSON o CSV) | abrir el archivo |

> Los scripts de Node necesitan Playwright (`npm i playwright` + `npx playwright install chromium` en tu ordenador). Los de Python necesitan `openpyxl` (finanzas) y `mido numpy` (WAV).

## 1. Nomenclatura de archivos
`LF_<ID>_<TIPO>_SH<plano>_v<versión>.<ext>` → p. ej. `LF_MUS_02_FOTOGRAMA_SH007_v03.png`
Tipos: `GUION`, `LETRA`, `MAQUETA`, `MASTER`, `FOTOGRAMA`, `FOTOFIN`, `CLIP`, `VOZ`, `SFX`, `PROYECTO`, `EXPORT`, `MINIATURA`, `SHORT`.
Las versiones nunca se sobrescriben: se crea una nueva (`v04`). Los archivos aprobados se copian a `…_APROBADO`.

## 2. Procedimiento por fases (con tiempos objetivo para un vídeo MUSIC de 3 min)
| # | Fase | Entradas | Salidas | Tiempo | Control de calidad |
|---|---|---|---|---|---|
| 1 | Idea | Catálogo de la temporada | Ficha (ID) en el dashboard | 0,5 h | ¿Es distinta de lo ya publicado? |
| 2 | Guion | Ficha | Guion literario + escaleta | 1–2 h | Lectura en voz alta; vocabulario de 3–6 años |
| 3 | Música | Letra | Maqueta (herramienta IA) → máster elegido | 1–2 h | Melodía cantable; volumen; sin parecido con canciones conocidas (escucha comparativa) |
| 4 | Storyboard | Guion + máster | CSV de planos + storyboard PNG | 1 h | Duración total = duración del audio |
| 5 | Fotogramas | Prompts + IRM | Fotograma inicial y final aprobados por plano | 3–4 h | Checklist de 8 puntos |
| 6 | Animación | Fotogramas | Clips (solo el % de planos IA) | 2–3 h | Sin deformaciones; movimiento suave |
| 7 | Voces | Guion | Narración o diálogos | 0,5–1 h | Dicción, ritmo pausado |
| 8 | Edición | Todo lo anterior | Proyecto + versión de revisión | 2–3 h | Ritmo, LUFS, transiciones |
| 9 | **Revisión humana** | Versión de revisión | Checklist firmada | 0,5 h | **Obligatoria, completa, con sonido** |
| 10 | Exportación | Aprobado | Máster 16:9 + 2 Shorts + miniatura + SRT | 0,5 h | Ajustes de exportación |
| 11 | Publicación | Metadatos | Vídeo programado | 0,3 h | Audiencia «Creado para niños», lista, idioma |
| 12 | Analítica (7 y 28 días) | YouTube Studio | Datos en el dashboard | 0,3 h | Comparar con los criterios de decisión |

## 3. Plantillas reutilizables (carpeta `plantillas/`)
- `plantilla-guion.md` — guion literario + escaleta.
- `plantilla-lista-planos.csv` — mismas columnas que los pilotos (importable en el dashboard).
- `plantilla-ficha-cancion.md` — ficha musical completa.
- `plantilla-informe-mensual.md` — informe para tomar decisiones.

## 4. Qué se automatiza y qué no
| Se automatiza | NO se automatiza (siempre una persona) |
|---|---|
| Carpetas, nomenclatura, versiones | Aprobación de fotogramas y clips |
| Metadatos de borrador (título, descripción, etiquetas) | Revisión final de seguridad infantil |
| Registro de costes, horas y créditos | Decisión de publicar |
| Informes de producción | Respuesta a reclamaciones o avisos |
| Prompts derivados de la biblia | Cambios en los personajes o en la marca |
| Calendario y recordatorios | Validación con familias |

**Publicación programada:** se puede programar en YouTube Studio *después* de la revisión firmada. El script bloquea el estado «Publicado» si no hay firma.

## 5. Copias de seguridad
- Regla 3-2-1: 3 copias, 2 soportes, 1 fuera de casa (nube).
- Lo que **siempre** se conserva: guiones, prompts, proyecto de edición, másteres, licencias y capturas de suscripción.
- Los archivos de vídeo intermedios pueden borrarse 90 días después de publicar, salvo los aprobados.
