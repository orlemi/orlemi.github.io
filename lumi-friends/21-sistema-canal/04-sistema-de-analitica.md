# 04 · Sistema de analítica y optimización

> Adapta el prompt de «analista de datos de YouTube». Los **criterios de decisión** (continuar / modificar / abandonar) ya están en `02-estrategia`, sección 6. Aquí se definen **qué se mide, cuándo y qué se hace con cada resultado**.
>
> **Limitaciones de un canal infantil:** no hay comentarios, así que la opinión de las familias se recoge con el cuestionario de `02-estrategia` (sección 7), sin datos de menores. Algunos informes de YouTube Studio pueden mostrar menos detalle de audiencia en canales «Creado para niños»; **comprueba qué ves en tu Studio** antes de fijar objetivos con una métrica concreta.

## 1. Métricas y para qué sirve cada una

| Métrica (Studio) | Qué responde | Dónde se mira | Señal buena | Si está mal, sospecha de… |
|---|---|---|---|---|
| **Impresiones** | ¿Cuántas veces se mostró? | Alcance | Crecen vídeo a vídeo | Tema sin demanda, título que no coincide con búsquedas |
| **CTR de impresiones** | ¿Se hace clic al verlo? | Alcance | Compara contra tu propia mediana, no contra cifras ajenas | Miniatura o título poco claros |
| **Duración media de visualización** | ¿Cuánto ve cada persona? | Interacción | Estable o creciente | Ritmo, duración excesiva, intro lenta |
| **% medio visto** | ¿Qué parte del vídeo se ve? | Interacción | ≥ 45 % en vídeos de 3–5 min (criterio de la estrategia) | Idem |
| **Gráfico de retención** | ¿Dónde se van? | Vídeo → Interacción | Curva suave, picos en el estribillo | Caída en los primeros 15 s o en un momento concreto |
| **Fuentes de tráfico** | ¿De dónde llegan? | Alcance | Búsqueda de YouTube y sugeridos suben | Dependencia de una sola fuente |
| **Suscriptores ganados** | ¿Convierte? | Resumen y por vídeo | Sube tras los vídeos de personajes | Mensaje de marca poco visible |
| **Horas de visualización** | Camino al umbral de YPP | Resumen | Suben cada mes | Poco volumen o poco tiempo por vídeo |
| **Ingresos** | Solo tras el YPP | Ingresos | — | — |
| **Visualizaciones a 28 días (mediana)** | Rendimiento típico | Hoja propia | ≥ 1.000 (criterio de la estrategia) | Calidad, tema o descubrimiento |

**Regla de oro:** se compara cada vídeo **con la mediana de tus propios vídeos de la misma colección**, no con canales grandes ni con promedios de internet.

## 2. Qué se registra y cuándo

Cada vídeo largo se anota en `plantilla-analitica-semanal.csv` en tres cortes:

| Corte | Qué se mira | Para qué |
|---|---|---|
| **48 horas** | Impresiones, CTR, primera retención | Detectar problemas de miniatura o título a tiempo |
| **7 días** | Todas las métricas anteriores | Primera lectura seria |
| **28 días** | Visualizaciones (mediana), horas, suscriptores, fuentes de tráfico | Decisión: continuar, modificar o abandonar |

## 3. Revisión semanal (30 min, los lunes)

1. Rellenar la hoja con los datos de la semana anterior.
2. Anotar los **dos vídeos mejores y los dos peores** por CTR y por % visto.
3. Aplicar el **árbol de diagnóstico** (sección 5) a cada vídeo débil.
4. Decidir **una sola acción** de mejora para la semana (no más).
5. Anotar el resultado en el registro de decisiones.

## 4. Revisión mensual (2 h, el primer lunes de mes)

| Bloque | Pregunta | Salida |
|---|---|---|
| Rendimiento | ¿Qué colección y qué serie funcionan mejor? | Ajustar la proporción 50/25/25 |
| Patrones ganadores | ¿Qué tienen en común los 3 mejores títulos y miniaturas? | Regla nueva para `13-miniaturas-seo` |
| Retención | ¿Dónde caen todos los vídeos? | Cambiar el ritmo de la intro o del estribillo |
| Tráfico | ¿Búsqueda, sugeridos o Shorts? | Reforzar la fuente que crece |
| Coste | ¿Coste y horas medios por vídeo largo? | Comparar con los criterios (≤ 25 € y ≤ 15 h) |
| Familias | Cuestionario a 5–10 familias (si toca) | Ajustar tono y duración |
| Monetización | ¿Cuánto falta para el umbral oficial? | Actualizar `03-monetizacion-por-etapas` |
| Riesgo | ¿Hay avisos, reclamaciones o cambios de política? | Actuar o archivar |

Salida: un informe de una página con 3 aprendizajes, 3 decisiones y 1 cosa que se deja de hacer.

## 5. Árbol de diagnóstico de un vídeo débil

```
¿Impresiones bajas?  → Sí → el problema es de DESCUBRIMIENTO
                          · ¿el tema coincide con una búsqueda real? (título al principio)
                          · ¿está en su lista de reproducción?
                          · ¿se publicaron los Shorts derivados?
                    → No → siguiente pregunta

¿CTR bajo (respecto a tu mediana)? → Sí → el problema es de ENVASE
                          · cambiar la miniatura (≤3 palabras, personaje grande, representativa)
                          · probar el título B o C (13-miniaturas-seo)
                          · no cambiar a la vez título y miniatura
                    → No → siguiente pregunta

¿Retención baja (% visto)? → Sí → el problema es de CONTENIDO
                          · ¿caída en los primeros 15 s? → intro más clara y más corta
                          · ¿caída en un punto concreto? → recortar o animar ese tramo
                          · ¿se va antes del estribillo? → adelantarlo
                    → No → siguiente pregunta

¿Suscriptores bajos pese a buena retención? → mensaje de marca poco visible
                          · mostrar a los personajes y la firma sonora desde el principio
                          · reforzar la lista de reproducción y la serie
```

## 6. Cómo se corrige un vídeo ya publicado

| Cambio | Cuándo | Riesgo |
|---|---|---|
| Miniatura | A los 7 días, si el CTR está por debajo de la mediana | Bajo. Es el cambio más barato |
| Título | A los 14 días y solo si la miniatura no basta | Puede cambiar el posicionamiento. Anotar la fecha |
| Descripción y lista | En cualquier momento | Bajo |
| Recorte del vídeo | Solo si hay una caída clara en un punto | Se pierde el histórico; evitar salvo error grave |
| Nada | Antes de 7 días | **No tocar un vídeo en sus primeras 48 horas** |

## 7. Registro de decisiones (una línea por cambio)

`fecha · ID · qué se cambió · por qué · métrica antes · métrica a 14 días`

Sin este registro no se sabe si un cambio funcionó.

## 8. Alertas (se revisan cada semana)

| Alerta | Acción |
|---|---|
| CTR por debajo de la mediana en 3 vídeos seguidos | Revisar la fórmula de título y de miniatura |
| Retención < 30 % tras 3 iteraciones | Parar y rehacer el formato (criterio de «Abandonar») |
| Un solo vídeo concentra más del 60 % de las visualizaciones | Crear una serie a partir de él |
| Coste por vídeo > 60 € | Simplificar el formato |
| Aviso de YouTube o reclamación | No responder a la ligera: guardar pruebas (`19-politicas-licencias`) |
