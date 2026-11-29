# 02 · Flujo de producción con IA

> Adapta el prompt de «gerente de producción». El procedimiento paso a paso ya está en `20-manual-produccion/manual-de-produccion.md` y las herramientas en `20-manual-produccion/herramientas-ia.md`. Este documento añade lo que faltaba: **trabajo por lotes, investigación de temas, reaprovechamiento en otras plataformas y control de calidad**.

## 1. Mapa del flujo

`Tema → Guion → Música → Storyboard → Fotogramas → Animación → Voces → Edición → Revisión humana → Exportación → Publicación → Analítica → Reaprovechamiento`

Tiempos por vídeo MUSIC de 3 min y las herramientas: ver el manual. Objetivos de control (`02-estrategia`): **≤ 25 € y ≤ 15 h por vídeo largo.**

## 2. Investigación de temas (30 min por semana)

1. **Búsquedas reales:** teclear en YouTube el comienzo de una frase («canción para…», «cuento para dormir…») y anotar las sugerencias del autocompletado. Son lo que los padres buscan.
2. **Función antes que idea:** cada tema se redacta como *«[función] + [personaje]»*. Ej.: «lavarse los dientes + Bombo».
3. **Filtro de originalidad:** ¿es distinto a lo ya publicado y a lo ya planeado? (se compara con `18-calendario` y el dashboard).
4. **Filtro de seguridad:** ¿puede contarse sin miedo, sin conducta peligrosa imitable y con final tranquilo?
5. **Puntuación (1–5):** demanda de búsqueda × encaje con los personajes × coste de producción (inverso). Se produce el que sume más.

Se guarda en el catálogo (`09-canciones` y temporadas) con un **ID** (`MUS-07`, `ADV-04`, `DRM-02`).

## 3. Trabajo por lotes (clave para una sola persona)

| Lote | Qué se agrupa | Por qué |
|---|---|---|
| Guiones | 2 guiones seguidos | Se mantiene el tono y se detectan repeticiones |
| Música | Todas las maquetas del mes en una sesión | Evita cambiar de herramienta |
| Fotogramas | Un personaje cada vez en todos los planos | Mejora la consistencia (imagen de referencia maestra) |
| Voces | Todas las narraciones de la semana | Menos regrabaciones |
| Revisión | Un bloque fijo de 1 h | No se mezcla con producir |

**Regla de contratación** (`herramientas-ia`): no contratar todas las herramientas a la vez. Mes 1: imagen, música y vídeo; la voz, cuando haga falta.

## 4. Reaprovechamiento (cada vídeo largo → 2 Shorts + otras plataformas)

Todo sale **de lo ya aprobado**; no se genera contenido nuevo para repartirlo.

| Pieza | Origen | Duración | Dónde | Notas |
|---|---|---|---|---|
| Short A | Estribillo de la canción o escena más clara | 20–40 s | YouTube Shorts | Formato 9:16, título con la función buscada |
| Short B | Momento cómico de Bombo | 15–30 s | YouTube Shorts | Sin gancho engañoso |
| Reels / TikTok | El mismo Short A | igual | Instagram y TikTok | **Solo en perfiles dirigidos a adultos y con las normas de cada plataforma sobre menores y sobre IA.** Verifica cada una antes de publicar |
| Imagen para familias | Fotograma aprobado | — | Perfil/web para adultos | Con el enlace a la lista, nunca a una tienda dentro del vídeo |
| Recurso descargable | Ilustración de línea de los personajes | — | Web para familias y docentes | Para colorear; arte con derechos (ver KDP en `15-monetizacion`) |
| Audio multilingüe | Mismo vídeo con voz en inglés | — | YouTube (si el canal lo ofrece) | Solo para los vídeos de más rendimiento |

**Calendario de reaprovechamiento:** el Short A sale el miércoles y el B el viernes tras el vídeo largo del lunes (`05-plan-90-dias`).

## 5. Plantillas mínimas

**Ficha de vídeo (una por ID):**
```
ID · Colección · Serie · Función buscada
Título A/B/C (13-miniaturas-seo) · Texto de miniatura (≤3 palabras)
Sinopsis (2 frases) · Qué aprenden o disfrutan · Consejo para familias
Personajes · Duración objetivo · Coste y horas previstos
Estado: Idea / Guion / Música / Fotogramas / Animación / Edición / Revisión / Programado / Publicado
```

**Informe de producción del vídeo (se rellena al terminar):**
```
ID · Coste real (€) · Horas reales · Créditos usados por herramienta
Planos regenerados (n) · Planos descartados (n) · Qué cambiaría
```

El script `tools/lumi_produccion.py` ya registra costes y estados y **bloquea «Publicado» sin revisión firmada**.

## 6. Control de calidad (3 puertas)

| Puerta | Cuándo | Quién | Criterio |
|---|---|---|---|
| 1 · Fotogramas | Antes de animar | Persona | Checklist de 8 puntos de personaje (biblia); 9 de cada 10 planos correctos |
| 2 · Versión de revisión | Tras editar | Persona | Ritmo, sincronía, texto legible, volumen (−14 LUFS; −18 en DREAMS) |
| 3 · Checklist A–E | Antes de programar | Persona, con sonido, de principio a fin | `19-politicas-licencias`, sección 4. **No se automatiza** |

**Criterios de parada:** si un vídeo supera 40 € o 25 h, se simplifica el formato antes de seguir (`02-estrategia`).

## 7. Qué se conserva (prueba de dirección creativa humana)

Guiones, prompts, semillas, versiones, proyecto de edición, másteres, capturas de suscripción y PDF de términos de cada herramienta. Es lo que respalda el canal si YouTube pide aclaraciones sobre contenido sintético o inauténtico.

## 8. Cuándo se revisa este flujo

- **Cada vídeo:** informe de producción.
- **Cada mes:** coste medio y horas medias contra los criterios (`04-sistema-de-analitica`).
- **Cada trimestre:** revisar las políticas de YouTube, Spotify, DistroKid y KDP y las condiciones de cada herramienta.
