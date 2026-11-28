# 16 · Modelo financiero

Archivo editable: **`modelo-financiero-lumi.xlsx`** (fórmulas vivas, verificadas con LibreOffice). Las celdas amarillas son supuestos. **Ningún valor es un dato real ni una garantía.** Los RPM son simulaciones.

Para regenerar el archivo: `python3 lumi-friends/tools/build_finance.py`.

## Conceptos (para no confundirlos)
- **Ingresos (facturación):** lo que pagan YouTube, el distribuidor o Amazon.
- **Costes:** suscripciones + recargas de créditos + distribuidor + otros fijos.
- **Beneficio antes de impuestos** = ingresos − costes.
- **Beneficio después de impuestos:** el modelo aplica un 20 % *orientativo*. La cuota de autónomo y el IVA dependen de tu situación: **introduce tus cifras reales** en «Supuestos» y consulta a una gestoría.
- **Coste de oportunidad:** tus horas valoradas a 10 €/h (editable). No es un gasto, pero mide si el proyecto compensa tu tiempo.

## Resultados con los supuestos por defecto

### Coste por pieza (animación híbrida: solo una parte de los planos con vídeo IA)
| | MUSIC (3 min) | ADVENTURES (5 min) | DREAMS (10 min) |
|---|---|---|---|
| % de planos animados con IA | 30 % | 40 % | 15 % |
| Segundos de vídeo generados (×2,2 por regeneraciones) | 119 s | 264 s | 198 s |
| Valor de los créditos consumidos | **19,12 €** | **35,70 €** | **26,55 €** |
| Coste por minuto (sin horas) | 6,38 € | 7,14 € | **2,65 €** |
| Horas de trabajo | 12 h | 20 h | 12 h |
| Coste por minuto contando horas a 10 €/h | 48,4 € | 49,4 € | **16,4 €** |

### Coste de caja
- **Suscripciones fijas** (imagen + vídeo + música + voz + distribuidor + otros): **≈ 38 €/mes**.
- **Producción de 3 vídeos largos al mes (mezcla 50/20/30):** **≈ 93 €/mes** con recargas de créditos.
- **Los 3 pilotos en un solo mes: ≈ 96 €** → **no caben en 50 € adicionales.**

**Recomendación para respetar los 50 €:**
1. Mes 1: suscribirse solo a imagen + música + vídeo (≈ 28 €). Producir **solo el Piloto 1 (Music)** y medir el coste real (registro en el dashboard). La voz no hace falta: el piloto 1 es una canción.
2. Con el coste real medido, decidir los pilotos 2 y 3. **Opción de ahorro:** narrar el Piloto 3 (DREAMS) con tu propia voz. Es gratis, más auténtico y reduce el riesgo de «contenido inauténtico». Además, en DREAMS bajar al 10 % de planos con IA (*parallax* y movimientos de cámara en DaVinci Resolve).
3. Cancelar las suscripciones que no se usen ese mes. Créditos y descargas suelen caducar o tener límites mensuales.

### Visualizaciones mensuales monetizadas necesarias
**A) Para facturar el objetivo:**

| Objetivo/mes | RPM 0,25 € | RPM 0,50 € | RPM 1 € | RPM 2 € | RPM 3 € |
|---|---|---|---|---|---|
| 500 € | 2.000.000 | 1.000.000 | 500.000 | 250.000 | 166.667 |
| 1.000 € | 4.000.000 | 2.000.000 | 1.000.000 | 500.000 | 333.333 |
| 2.000 € | 8.000.000 | 4.000.000 | 2.000.000 | 1.000.000 | 666.667 |
| 5.000 € | 20.000.000 | 10.000.000 | 5.000.000 | 2.500.000 | 1.666.667 |
| 10.000 € | 40.000.000 | 20.000.000 | 10.000.000 | 5.000.000 | 3.333.333 |

**B) Para que el objetivo sea beneficio**, cubriendo ≈ 93 €/mes de costes, las cifras suben aproximadamente un 9–19 % (detalle en la hoja «Objetivos por RPM»).

> Contexto: el contenido «creado para niños» no admite anuncios personalizados. Un estudio de 300 canales sitúa la **mediana del RPM infantil en 0,33 $** ([AIR Media-Tech](https://air.io/en/youtube-glossary/what-does-made-for-kids-mean-on-youtube)). Con ese orden de magnitud, **1.000 €/mes de AdSense exigen ≈ 3 millones de visualizaciones mensuales.** Por eso la estrategia no depende solo de la publicidad.

### Proyección a 24 meses (3 vídeos/mes; incluye meses sin monetización)
| Escenario | RPM | Entrada en el YPP | Visualizaciones mes 24 | Ingresos mes 24 | Beneficio mes 24 | Acumulado 24 meses |
|---|---|---|---|---|---|---|
| Conservador | 0,25 € | no entra | 3.210 | 6 € | −86 € | **−2.157 €** |
| Base | 0,50 € | mes 12 | 15.600 | 71 € | −22 € | **−1.455 €** |
| Optimista | 1,00 € | mes 6 | 76.500 | 581 € | +488 € | **+4.259 €** |

**Lectura crítica:** con un crecimiento orgánico normal, el proyecto **pierde dinero durante los dos primeros años** si se produce a 3 vídeos/mes con suscripciones de pago. Solo es rentable si un formato encuentra tracción (escenario optimista o mejor). Por eso los criterios de continuar o abandonar (estrategia, sección 6) son imprescindibles. **No se recomienda escalar el gasto antes de tener datos.**

## Comparativa de colecciones (escenario base, 12 meses por vídeo)
| | MUSIC | ADVENTURES | DREAMS |
|---|---|---|---|
| Horas de visualización por vídeo | 90 | 63 | **200** |
| Horas de visualización por € invertido | 4,7 | 1,8 | **7,5** |
| Ingresos por vídeo (ads + streaming) | **37,50 €** | 0,75 € | 1,30 € |
| Beneficio por vídeo (sin horas) | **+18,38 €** | −34,95 € | −25,25 € |
| Ingresos por € invertido | **1,96** | 0,02 | 0,05 |

**Conclusión:**
- **LUMI MUSIC tiene el mayor potencial de beneficio respecto al coste**, porque cada canción genera dos fuentes de ingresos (YouTube y streaming) y es la más buscada.
- **LUMI DREAMS es la más eficiente para alcanzar las 4.000 horas del YPP**: más horas de visualización por euro y el menor coste por minuto.
- **LUMI ADVENTURES es la más cara y la de menor retorno a corto plazo.** Su valor es de marca y de propiedad intelectual: producirla con moderación (≈ 20 % del calendario).

## Cómo mantener el modelo
1. Tras cada vídeo, registra en el dashboard (o en la hoja «Registro real») los créditos, el coste, las horas y las regeneraciones.
2. Con 3 vídeos medidos, sustituye en «Supuestos» el coste por segundo, el factor de regeneración y las horas.
3. Con 90 días de datos de YouTube Studio, sustituye las visualizaciones por vídeo y la cola del catálogo.
