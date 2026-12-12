# Estilo visual — El Valle Luminoso

> Fuente: `03-identidad-visual/manual-de-marca.md` y `04-personajes/biblia-de-personajes.md`. Si hay conflicto, manda la biblia de personajes.

## Estilo
Ilustración **3D suave tipo cuento de peluche**: formas redondeadas, texturas de fieltro y felpa, luz de estudio suave. Nunca fotorrealista, nunca agresivo.

## Paleta y luz por pilar

| Pilar | Luz | Paleta dominante | Fondo |
|---|---|---|---|
| 🎵 MUSIC | Cálida, dorada | Naranja y amarillo suaves, turquesa de acento | Plaza, colinas, claros soleados |
| 🌟 ADVENTURES | Luz de día clara | Turquesa y verde, acentos cálidos | Bosques, montañas, lagos |
| 🌙 DREAMS | **Luz de luna, baja y tenue** | Azul noche `#1B2A4A`, lavanda `#B9A3E3`, dorado muy suave para luciérnagas y estrellas | Noche tranquila con estrellas |

**Prohibido en todos:** neón, rojos saturados, fuertes contrastes, destellos, estrobo, fondos negros puros (usar azul noche), sombras duras.

## Ritmo de imagen (low-stimulation)
- **Ningún plano dura menos de 3 s.** En DREAMS, 8 s o más.
- Transiciones: **fundido suave** (≥ 1 s). Sin cortes secos, sin barridos rápidos.
- Cámara: quieta o movimiento muy lento (zoom ≤ 8 % en toda la escena, panorámica lenta).
- Una sola idea por plano. Pocos elementos en pantalla.
- Sin texto generado por IA dentro de la imagen. El texto se añade en el montaje.

## Composición
- Personajes grandes y legibles; expresión clara y serena.
- Escala: Lumi 1,00 · Nuba 0,98 (orejas +0,32) · Bombo 0,96 y el más ancho · Pixel 0,92.
- Manos tipo manopla, sin dedos.
- Dejar espacio libre para subtítulos en el tercio inferior.

## Cómo se arma un prompt de escena
```
[prompt_base de cada personaje que aparece, literal, de bible/characters.json]
+ [descripción de la escena: lugar, acción, expresión, luz, cámara]
+ [estilo_global]
+ Negative: [negativos]
```
Más la imagen de referencia de cada personaje como referencia de imagen. `pipeline/lumi_pipeline.py plan` lo compone automáticamente.

## Aprobación de una imagen
Pasa la **checklist de 8 puntos** de `bible/characters.json` (`consistencia.checklist_8_puntos`). Si falla un punto, se regenera el fotograma antes de animar o montar.
