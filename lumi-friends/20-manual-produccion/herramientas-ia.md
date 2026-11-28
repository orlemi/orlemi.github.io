# Herramientas de IA: comparativa y selección (noviembre de 2026)

> **Precios orientativos** extraídos de fuentes secundarias que no coinciden entre sí. **Verifica la página oficial de precios y los términos de uso el día que contrates**, y guarda un PDF de los términos vigentes en `19-politicas-licencias/terminos-guardados/` con la fecha.

## 1. Comparativa

| Uso | Herramienta | Precio aprox. | Licencia comercial | Limitaciones relevantes | Fuentes |
|---|---|---|---|---|---|
| Imagen / diseño de personaje | **Midjourney Basic** | ~10 $/mes (Standard 30 $) | Sí en planes de pago, mientras la suscripción esté activa. Empresas con más de 1 M$ de facturación necesitan Pro o Mega | Las imágenes de una prueba o de una suscripción caducada no tienen licencia. Funciones de referencia de personaje: **verificar** | [eesel](https://eesel.ai/blog/midjourney-pricing), [DIY AI](https://diyai.io/ai-tools/image-generation/midjourney-pricing/) |
| Imagen (alternativa) | ChatGPT Images | Incluido en planes de pago de ChatGPT (**verificar**) | Según los términos de OpenAI (**verificar**) | Consistencia de personaje variable | — |
| Vídeo IA | **Kling Standard** | ~6,60–10 $/mes, 660 créditos | Sí en planes de pago, sin marca de agua. El plan gratuito tiene marca de agua y **no permite uso comercial** | Los créditos dependen del modelo, la resolución y la duración | [eesel](https://eesel.ai/blog/kling-ai-pricing), [Magic Hour](https://magichour.ai/blog/kling-ai-pricing) |
| Vídeo IA (alternativa) | Runway Standard | 15 $/mes, 625 créditos (≈ 104 s de Gen-4 Turbo o 52 s de Gen-4.5) | Sí en planes de pago (**verificar**) | Los créditos caducan cada mes en Standard | [eesel](https://eesel.ai/blog/runway-ai-pricing), [DIY AI](https://diyai.io/ai-tools/video-generation/runway-pricing/) |
| Vídeo IA (alternativa) | Hailuo (MiniMax) | 8–15 $/mes según promoción | **Verificar** | Sin reembolsos según su FAQ, citada por terceros | [WaveSpeed](https://wavespeed.ai/blog/cost-and-billing/hailuo-ai-pricing-2026/) |
| Vídeo IA (premium) | Google Veo 3.x | ~0,40–0,75 $/s vía API | **Verificar** | Cara para este presupuesto | [awesomeagents](https://awesomeagents.ai/pricing/video-generation-pricing/), [GMI Cloud](https://www.gmicloud.ai/en/blog/ai-video-platform-comparison) |
| Música | **Suno Pro** | ~8–10 $/mes | Derechos de uso comercial sobre las canciones creadas con la suscripción activa. **No implica ser propietario.** Lo creado en el plan gratuito no se licencia de forma retroactiva | Tras el acuerdo con Warner se han reportado **límites de descargas** (Pro ≈ 20/mes) | [Music Business Worldwide](https://www.musicbusinessworldwide.com/suno-limits-pro-subscribers-to-20-song-downloads-per-month), [Music in Africa](https://www.musicinafrica.net/magazine/suno-adjusts-ai-music-ownership-terms-after-warner-music-partnership) |
| Música (alternativa) | Udio | — | **Incierta**: plataforma en transición tras los acuerdos con UMG y Warner; se reportan descargas desactivadas | **No recomendada por ahora** | [Digital Music News](https://www.digitalmusicnews.com/2025/11/20/will-udio-still-exist-in-2026/) |
| Voz / narración | **ElevenLabs Starter** | ~6 $/mes, 30.000 créditos | Sí desde Starter. El plan gratuito no permite ningún uso comercial | Las voces de la Voice Library tienen sus propios términos | [eesel](https://eesel.ai/blog/elevenlabs-pricing), [DEV](https://dev.to/techsifted/elevenlabs-pricing-2026-plans-credits-and-api-costs-explained-1549) |
| Edición | **DaVinci Resolve (gratis)** | 0 € | Sí | Exportación hasta UHD en la versión gratuita (**verificar**) | — |
| Edición (alternativa) | CapCut | Gratis o de pago | **Revisar** la licencia de plantillas, músicas y efectos de su biblioteca antes de usarlos comercialmente | — | — |
| 3D propio (futuro) | Blender | 0 € | Sí (GPL; lo que creas es tuyo) | Curva de aprendizaje alta | — |

## 2. Combinación recomendada

**Principal (≈ 36 $/mes, unos 33 €):** Midjourney Basic + Kling Standard + Suno Pro + ElevenLabs Starter + DaVinci Resolve.

**Alternativa económica (≈ 20 $/mes, unos 18 €):** Kling Standard (usando también su generador de imágenes, si tu plan lo incluye: **verificar**) + Suno Pro + **tu propia voz** para la narración + DaVinci Resolve.

**Regla:** no contratar todo a la vez. Mes 1: imagen + música + vídeo para el Piloto 1. Contratar la voz solo cuando haga falta (pilotos 2 y 3).

## 3. Animación híbrida (clave para controlar el coste)
- Generar con IA solo los planos con **acción de personaje** (baile, gesto, interacción).
- El resto: **imagen fija de alta calidad + movimiento en el editor** (*parallax* por capas, *push-in* lento, partículas, nubes). En DREAMS esto es una ventaja estética, no un recorte.
- **Fotograma inicial y final** siempre generados como imagen y aprobados **antes** de animar. Es lo que más reduce las regeneraciones.

## 4. Consistencia visual entre herramientas
1. Imagen de referencia maestra (IRM) por personaje → siempre como referencia de imagen o de personaje.
2. Bloque de prompt fijo de la biblia (no parafrasear).
3. Semilla o estilo fijados cuando la herramienta lo permita.
4. Checklist de 8 puntos por plano (biblia, sección 0).
5. Si un personaje deriva, se corrige el **fotograma** en la herramienta de imagen antes de reanimar.

## 5. Derechos: lo que hay que conservar por cada pieza
- Captura de la suscripción activa el día de la generación.
- PDF de los términos de cada herramienta, con fecha.
- Prompts, semillas y versiones (las genera el script de producción).
- Proyecto de edición y archivos intermedios (prueban la dirección creativa humana).
