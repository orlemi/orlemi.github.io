# Prueba de 5 € con Higgsfield (plan Basic)

**Objetivo:** comprobar, gastando lo mínimo, si Higgsfield mantiene a Lumi, Nuba, Bombo y Pixel iguales entre imágenes y clips. Si pasa la prueba, se decide si se contrata el plan Plus (49 €, un mes). Si no, se ahorra ese dinero.

> Precios y créditos de las capturas del 06-12-2026: Basic = 5 €/mes, 70 créditos (≈35 imágenes con Nano Banana Pro, ≈14 clips con Seedance 2.0 Fast). La oferta tenía cuenta atrás: comprueba el precio al contratar. **Cancela el plan al terminar** si no quieres renovarlo.

## 1. Presupuesto (70 créditos)

| Qué | Cantidad | Créditos | Total |
|---|---|---|---|
| Imágenes con referencia (Nano Banana Pro, ≈2 cr) | 5 | 2 | 10 |
| Clips de ≈5 s (Seedance 2.0 Fast, ≈5 cr) | 6 | 5 | 30 |
| Reserva para repetir lo que salga mal | | | 30 |

No generes nada fuera de esta lista hasta terminar la prueba.

## 2. Material de partida (ya existe)

Las 4 imágenes de referencia están en `04-personajes/irm-borradores/` (`LF_CHR_<NOMBRE>_IRM_BORRADOR_v01.jpeg`). **Sube las 4 como imágenes de referencia en cada generación.**

## 3. Las 5 imágenes (16:9, con las imágenes de referencia)

Estilo común, al final de cada prompt:
`high-end 3D animated feature film style, soft rounded shapes, premium plush textures, soft cinematic lighting, no text, no logos, mitten hands without fingers. Keep the exact character designs of the reference images.`

| # | Plano del piloto 1 | Prompt |
|---|---|---|
| I1 | SH002 | LUMI, NUBA, BOMBO and PIXEL in a semicircle around a star-shaped fountain in a round village square, passing a colorful ball, morning golden light, round mushroom-roof houses |
| I2 | SH003 | Medium shot of LUMI alone holding the ball, ears just rising in surprise, same square |
| I3 | SH007 | BOMBO jumping into a giant three-toed footprint on green grass, laughing, fits completely inside |
| I4 | SH014 | PIXEL front view in a sunny clearing, its screen face showing a rounded cyan number 1 |
| I5 | SH018 | LUMI, NUBA, BOMBO and PIXEL smiling together in a green valley clearing with giant ferns, final pose |

## 4. Los 6 clips (≈5 s, 16:9, empezando desde una de las imágenes)

| # | Desde | Movimiento |
|---|---|---|
| C1 | I1 | Slow dolly in; the four friends pass the ball; gentle smooth motion |
| C2 | I2 | LUMI's ears rise slowly in surprise; static camera |
| C3 | I3 | BOMBO hops into the footprint and laughs; static camera |
| C4 | I5 | The four friends wave goodbye with a smile; slow zoom out |
| C5 | I1 | Same as C1 but a different seed (compara variaciones) |
| C6 | I4 | PIXEL's glowing antenna ball pulses softly; screen number stays |

Añade siempre: `gentle slow-in/slow-out motion, keep character designs exactly as the reference, no morphing, no new characters, no text, no flashing, suitable for preschool children.`

## 5. Cómo valorar cada resultado (1 punto si cumple)

| Criterio | Imágenes I1–I5 | Clips C1–C6 |
|---|---|---|
| Los colores y accesorios fijos coinciden: pañuelo turquesa de Lumi a su izquierda, pinza de estrella y mochila de Nuba, botones naranjas de Bombo, corazón dorado de Pixel | ☐ | ☐ |
| Proporciones «chibi» y diseño reconocible | ☐ | ☐ |
| Sin manos con dedos, sin deformaciones, sin personajes nuevos | ☐ | ☐ |
| Sin texto ni logotipos generados | ☐ | ☐ |
| Movimiento suave y sin parpadeos (solo clips) | — | ☐ |
| El personaje no cambia de aspecto a mitad del clip (solo clips) | — | ☐ |

## 6. Regla de decisión

- **Imágenes:** pasan si cumplen los 4 criterios. Se necesitan **4 de 5**.
- **Clips:** pasan si cumplen los 6 criterios. Se necesitan **4 de 6**.
- **4 de 5 imágenes y 4 de 6 clips:** merece la pena contratar **Plus**.
- **Imágenes bien, clips mal:** se puede usar Higgsfield solo para imágenes y hacer los vídeos con imagen fija y movimiento de cámara (`tools/montar_video.py`). No hace falta Plus: sale mucho más barato.
- **Imágenes mal:** no contratar. Probar otra herramienta.

## 7. Antes de empezar y al terminar

- [ ] Captura de la página de precios y del plan contratado (para `licencias.csv`)
- [ ] Términos guardados: `19-politicas-licencias/terminos-guardados/Higgsfield_terminos_vigentes-2026-10-23_consultado-2026-12-06.txt`
- [ ] **Decidir si aceptas la cláusula de entrenamiento** (sección 4.4: Higgsfield puede usar tus prompts y resultados para entrenar sus modelos)
- [ ] Anotar créditos gastados en `produccion/prueba-higgsfield/resultados.md`
- [ ] Cancelar la renovación si no continúas
- [ ] **Revisión humana:** mirar cada resultado con calma antes de puntuarlo. Yo no puedo ver ni oír los clips en movimiento

## 8. Si añades el conector completo

Si instalas el conector completo de Higgsfield en Claude, puedo lanzar esta lista exacta, descargar los resultados y puntuarlos con la tabla de la sección 5 (las imágenes sí las puedo mirar; los clips solo por fotogramas). Para esta prueba no es imprescindible: se puede hacer a mano en la web.
